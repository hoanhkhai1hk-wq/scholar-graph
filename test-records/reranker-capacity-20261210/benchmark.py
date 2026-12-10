"""Evaluation only: unchanged FP32 production worker, no API or service changes.

Windows: two-logical-CPU affinity + 4 GiB Job committed-memory limit + RSS guard.
Linux: use an isolated cgroup/container for a real physical-memory limit.
"""
import argparse
import ctypes
from ctypes import wintypes
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import threading
import time

import psutil


def cgroup_snapshot():
    result = {}
    for name in ("cpu.max", "memory.max", "memory.current", "memory.peak", "memory.events", "memory.swap.max"):
        path = Path("/sys/fs/cgroup") / name
        result[name] = path.read_text().strip() if path.is_file() else None
    return result


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def emit(value):
    print(json.dumps(value, ensure_ascii=False), flush=True)


def child(args):
    started = time.perf_counter()
    process = psutil.Process()
    if args.affinity:
        process.cpu_affinity([int(x) for x in args.affinity.split(",")])
    emit({"event": "phase", "phase": "cold_load", "pid": process.pid})
    spec = importlib.util.spec_from_file_location("capacity_production_worker", args.worker)
    worker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(worker)
    import torch
    torch.set_num_interop_threads(1)
    loaded = worker.load_reranker(args.model)
    tokenizer, model, loading = loaded
    pool = json.loads(Path(args.pool).read_text(encoding="utf-8"))
    items = pool["items"][:10]
    assert len(items) == 10
    result = {
        "model": "BAAI/bge-reranker-large", "dtype": sorted({str(p.dtype) for p in model.parameters()}),
        "parameters": sum(p.numel() for p in model.parameters()),
        "parameter_bytes": sum(p.numel() * p.element_size() for p in model.parameters()),
        "threads": torch.get_num_threads(), "affinity": process.cpu_affinity(),
        "cold_process_to_ready_seconds": time.perf_counter() - started,
        "model_load_seconds": loading, "profiles": [],
        "versions": {"torch": torch.__version__},
        "timing_scope": "warm worker tokenizer + sequential batch-one forward; no HTTP/vector/queue latency",
    }
    emit({"event": "ready", **{k: result[k] for k in [
        "dtype", "parameters", "parameter_bytes", "threads", "affinity", "cold_process_to_ready_seconds",
        "model_load_seconds"]}})
    question = pool["question"]
    # Production's existing real RRF top-ten, followed by explicitly synthetic
    # token-length stress cases. No relevance-quality claim comes from this run.
    profiles = [("real_rrf", None), ("stress128", 128), ("stress256", 256), ("stress512", 512)]
    profiles = [p for p in profiles if p[0] in args.workloads.split(",")]
    for name, token_limit in profiles:
        if token_limit is None:
            prepared = [{"id": r["id"], "text": r["text"][:2000]} for r in items]
        else:
            prepared = []
            for i, item in enumerate(items):
                # Fixed synthetic stress, not a relevance/quality benchmark.
                # Compact, explicitly synthetic: reaches 512 tokens while
                # respecting the production caller's 2,000-character cap.
                text = "a b c d e f g h i j " * 80
                prepared.append({"id": item["id"], "text": text})
        def bounded_tokenizer(*values, **options):
            if token_limit is not None:
                options["max_length"] = token_limit
            return tokenizer(*values, **options)
        lengths = [len(bounded_tokenizer(question, r["text"], max_length=512, truncation=True)["input_ids"])
                   for r in prepared]
        if token_limit is not None:
            assert all(length == token_limit for length in lengths)
        assert all(len(r["text"]) <= 2000 for r in prepared)
        for top_n in [int(n) for n in args.tops.split(",")]:
            phase = name + "_top" + str(top_n)
            emit({"event": "phase", "phase": phase})
            samples = []
            for iteration in range(args.repeats):
                before = time.perf_counter()
                answer = worker.rerank({"question": question, "items": prepared[:top_n]},
                                      (bounded_tokenizer, model, loading))
                elapsed = time.perf_counter() - before
                assert len(answer["scores"]) == top_n and all(math.isfinite(v) for v in answer["scores"].values())
                samples.append(elapsed)
            row = {
                "phase": phase, "workload": name, "synthetic_stress": token_limit is not None,
                "top_n": top_n, "pair_token_lengths": lengths[:top_n],
                "seconds": samples, "median_seconds": statistics.median(samples),
                "max_seconds": max(samples), "all_samples_fit_5s": all(s <= 5 for s in samples),
                "rss_after_mib": process.memory_info().rss / 2**20,
                "scores_finite_and_complete": True,
            }
            result["profiles"].append(row)
            save(Path(args.out) / "inference.json", result)
            emit({"event": "profile", **row})
    result["elapsed_seconds"] = time.perf_counter() - started
    memory = process.memory_info()
    result["inference_process_memory"] = {
        "pid": process.pid, "rss_mib": memory.rss / 2**20,
        "kernel_peak_working_set_mib": memory.peak_wset / 2**20 if hasattr(memory, "peak_wset") else None,
        "private_mib": memory.private / 2**20 if hasattr(memory, "private") else None}
    save(Path(args.out) / "inference.json", result)
    emit({"event": "completed", "elapsed_seconds": result["elapsed_seconds"],
          "inference_process_memory": result["inference_process_memory"]})


def windows_job(process, affinity, memory_bytes):
    class BASIC(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                    ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                    ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD),
                    ("SchedulingClass", wintypes.DWORD)]
    class IO(ctypes.Structure):
        _fields_ = [(name, ctypes.c_uint64) for name in [
            "ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
            "ReadTransferCount", "WriteTransferCount", "OtherTransferCount"]]
    class EXTENDED(ctypes.Structure):
        _fields_ = [("BasicLimitInformation", BASIC), ("IoInfo", IO),
                    ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                    ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
    kernel.CreateJobObjectW.restype = wintypes.HANDLE
    kernel.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
    kernel.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
    kernel.QueryInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.c_void_p]
    kernel.CloseHandle.argtypes = [wintypes.HANDLE]
    handle = kernel.CreateJobObjectW(None, None)
    if not handle:
        raise ctypes.WinError(ctypes.get_last_error())
    info = EXTENDED()
    info.BasicLimitInformation.LimitFlags = 0x2000 | 0x200 | 0x10  # kill-on-close, committed-memory, affinity
    info.BasicLimitInformation.Affinity = sum(1 << cpu for cpu in affinity)
    info.JobMemoryLimit = memory_bytes
    if not kernel.SetInformationJobObject(handle, 9, ctypes.byref(info), ctypes.sizeof(info)):
        raise ctypes.WinError(ctypes.get_last_error())
    if not kernel.AssignProcessToJobObject(handle, wintypes.HANDLE(int(process._handle))):
        raise ctypes.WinError(ctypes.get_last_error())
    ntdll = ctypes.WinDLL("ntdll")
    ntdll.NtResumeProcess.argtypes = [wintypes.HANDLE]
    if ntdll.NtResumeProcess(wintypes.HANDLE(int(process._handle))) != 0:
        raise RuntimeError("Could not resume suspended benchmark")
    def close():
        final = EXTENDED()
        ok = kernel.QueryInformationJobObject(handle, 9, ctypes.byref(final), ctypes.sizeof(final), None)
        result = {"peak_job_committed_mib": final.PeakJobMemoryUsed / 2**20 if ok else None}
        kernel.CloseHandle(handle)
        return result
    return close


def parent(args):
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    allowed = psutil.Process().cpu_affinity()
    affinity = [allowed[0], allowed[2] if len(allowed) > 2 else allowed[1]]
    env = {k: v for k, v in os.environ.items()
           if not any(s in k.upper() for s in ("API_KEY", "TOKEN", "SECRET", "PASSWORD"))}
    env.update(SCHOLAR_GRAPH_RERANKER_THREADS="2", OMP_NUM_THREADS="2", MKL_NUM_THREADS="2",
               OPENBLAS_NUM_THREADS="2", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8",
               HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", TOKENIZERS_PARALLELISM="false",
               HF_HOME=str(out / "cache"), TORCH_HOME=str(out / "cache"), HF_HUB_DISABLE_PROGRESS_BARS="1",
               CUDA_VISIBLE_DEVICES="")
    command = [args.python, str(Path(__file__).resolve()), "--child", "--worker", args.worker,
               "--model", args.model, "--pool", args.pool, "--out", str(out), "--repeats", str(args.repeats),
               "--workloads", args.workloads, "--tops", args.tops,
               "--scope-label", args.scope_label,
               "--affinity", ",".join(map(str, affinity))]
    report = {
        "host": {"platform": platform.platform(), "processor": platform.processor(),
                 "logical_cpus": os.cpu_count(), "memory_total_mib": psutil.virtual_memory().total / 2**20,
                 "available_before_mib": psutil.virtual_memory().available / 2**20},
        "limit": {"affinity": affinity, "logical_cpu_count": 2, "memory_mib": args.memory_mib,
                  "kind": "Windows Job committed-memory + sampled RSS guard" if os.name == "nt" else "RSS guard; use Linux cgroup separately",
                  "linux_cgroup_equivalent": False},
        "source_worker_sha256": hashlib.sha256(Path(args.worker).read_bytes()).hexdigest(),
        "benchmark_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_sha256": hashlib.sha256(Path(args.pool).read_bytes()).hexdigest(),
        "phase_peaks": {}, "scope": args.scope_label,
        "cgroup_before": cgroup_snapshot(),
    }
    cg = report["cgroup_before"]
    if os.name != "nt" and str(cg.get("memory.max", "")).isdigit():
        report["limit"]["linux_cgroup_equivalent"] = int(cg["memory.max"]) <= args.memory_mib * 2**20
        report["limit"]["kind"] = "Linux cgroup memory limit plus sampled RSS guard"
    stderr = (out / "worker-stderr.log").open("wb")
    process = subprocess.Popen(command, cwd=out, env=env, stdout=subprocess.PIPE, stderr=stderr,
                               creationflags=0x4 if os.name == "nt" else 0)
    closer = None
    try:
        if os.name == "nt":
            closer = windows_job(process, affinity, args.memory_mib * 2**20)
        state = {"phase": "process_start"}
        def read():
            with (out / "worker-events.jsonl").open("wb") as stream:
                for line in process.stdout:
                    stream.write(line); stream.flush()
                    try:
                        value = json.loads(line)
                        if value.get("pid"):
                            state["model_pid"] = value["pid"]
                        if value.get("event") == "phase":
                            state["phase"] = value["phase"]
                        if value.get("event") in ("ready", "profile", "completed"):
                            emit(value)
                    except (ValueError, UnicodeError):
                        pass
        reader = threading.Thread(target=read, daemon=True)
        reader.start()
        observer = psutil.Process(process.pid)
        started, peak_rss, peak_private, kernel_peak = time.perf_counter(), 0, 0, 0
        with (out / "memory-samples.jsonl").open("w", encoding="utf-8") as samples:
            while process.poll() is None:
                try:
                    # Windows venv python.exe is a small launcher process.
                    # Observe the actual interpreter reported by the child.
                    model_pid = state.get("model_pid")
                    measured = psutil.Process(model_pid) if model_pid else observer
                    memory = measured.memory_info()
                    rss, private = memory.rss / 2**20, getattr(memory, "private", 0) / 2**20
                    peak_rss, peak_private = max(peak_rss, rss), max(peak_private, private)
                    kernel_peak = max(kernel_peak, getattr(memory, "peak_wset", memory.rss) / 2**20)
                    phase = state["phase"]
                    current = report["phase_peaks"].setdefault(phase, {"rss_mib": 0, "private_mib": 0})
                    current["rss_mib"], current["private_mib"] = max(current["rss_mib"], rss), max(current["private_mib"], private)
                    available = psutil.virtual_memory().available / 2**20
                    samples.write(json.dumps({"t": round(time.perf_counter()-started,3), "phase": phase,
                                              "rss_mib": rss, "private_mib": private if os.name == "nt" else None,
                                              "host_available_mib": available}) + "\n")
                    if rss > args.memory_mib or available < 384 or time.perf_counter()-started > 600:
                        report["guard_termination"] = "RSS_LIMIT" if rss > args.memory_mib else "HOST_AVAILABLE_GUARD" if available < 384 else "TIMEOUT"
                        process.kill()
                        break
                except psutil.NoSuchProcess:
                    break
                time.sleep(.02)
        process.wait(timeout=20)
        reader.join(timeout=5)
        report.update(exit_code=process.returncode, peak_rss_mib=peak_rss,
                      kernel_peak_working_set_mib=kernel_peak if os.name == "nt" else None,
                      peak_private_mib=peak_private if os.name == "nt" else None,
                      elapsed_seconds=time.perf_counter()-started,
                      launcher_pid=process.pid, model_pid=state.get("model_pid"))
        report["cgroup_after"] = cgroup_snapshot()
        if os.name != "nt":
            for phase in report["phase_peaks"].values():
                phase["private_mib"] = None
            report["memory_counter_note"] = "RSS is sampled; use cgroup memory.peak for kernel group peak. Windows PrivateUsage/peak-working-set counters are unavailable and are null, not VMS substitutes."
        if closer:
            report.update(closer()); closer = None
        save(out / "resource-summary.json", report)
        emit({"event": "resource_summary", **report})
        if process.returncode:
            raise RuntimeError("Bounded model run failed; retained stderr and memory evidence")
    finally:
        if process.poll() is None:
            process.kill()
        if closer:
            closer()
        stderr.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--child", action="store_true")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--model", required=True)
    parser.add_argument("--worker", required=True)
    parser.add_argument("--pool", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--memory-mib", type=int, default=4096)
    parser.add_argument("--affinity", default="")
    parser.add_argument("--workloads", default="real_rrf,stress128,stress256,stress512")
    parser.add_argument("--tops", default="1,3,5,10")
    parser.add_argument("--scope-label", default="local constrained evaluation, NOT Tencent cloud measurement")
    args = parser.parse_args()
    return child(args) if args.child else parent(args)


if __name__ == "__main__":
    main()
