#!/usr/bin/env bash
# Read-only cloud inventory; no downloads, restarts, installs or model inference.
set -eu
printf '\n== UTC ==\n'
date -u
printf '\n== CPU ==\n'
getconf _NPROCESSORS_ONLN
lscpu | sed -n '/Model name/p;/CPU MHz/p;/Architecture/p'
printf '\n== Memory ==\n'
free -m
printf '\n== Existing containers ==\n'
sudo docker stats --no-stream --format '{{.Name}} CPU={{.CPUPerc}} MEM={{.MemUsage}}'
cid="$(sudo docker ps -q --filter label=com.docker.compose.service=backend | head -n 1)"
if [ -z "$cid" ]; then
  printf 'No running Compose backend found.\n'
  exit 0
fi
printf '\n== Vector runtime and cached reranker (no imports/inference) ==\n'
sudo docker exec -i "$cid" sh -c '
if [ -x /opt/vector-venv/bin/python ]; then
  exec /opt/vector-venv/bin/python -
elif command -v python >/dev/null 2>&1; then
  exec python -
else
  printf "No Python runtime found.\n"
  exit 1
fi' <<'PY'
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import platform
import sys

paths = [os.getenv("SCHOLAR_GRAPH_RERANKER_PATH"),
         "/app/data/module-four-models/bge-reranker-large",
         "/app/data/models/bge-reranker-large"]
models = []
for value in dict.fromkeys(v for v in paths if v):
    p = Path(value)
    models.append({"path": value, "exists": p.is_dir(),
                   "weights_bytes": sum(f.stat().st_size for f in p.glob("*.safetensors")) if p.is_dir() else 0})
versions = {}
for name in ("torch", "transformers"):
    try:
        versions[name] = importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        versions[name] = None
limits = {}
for name in ("cpu.max", "memory.max", "memory.current", "memory.swap.max", "memory.events"):
    p = Path("/sys/fs/cgroup") / name
    limits[name] = p.read_text().strip() if p.is_file() else None
print(json.dumps({
    "python": sys.executable, "platform": platform.platform(),
    "logical_cpus": os.cpu_count(), "affinity": sorted(os.sched_getaffinity(0)),
    "versions": versions, "model_cache": models, "cgroup": limits,
    "retrieval": {k: os.getenv(k) for k in (
        "SCHOLAR_GRAPH_QA_RETRIEVAL_MODE", "SCHOLAR_GRAPH_WORKSPACE_RETRIEVAL",
        "SCHOLAR_GRAPH_VECTOR_RESIDENT", "SCHOLAR_GRAPH_RERANKER_THREADS",
        "SCHOLAR_GRAPH_QA_RERANKER")},
    "scope": "read-only; no model import/inference or credentials included"
}, ensure_ascii=False, indent=2))
PY
