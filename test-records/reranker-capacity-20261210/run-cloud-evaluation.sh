#!/usr/bin/env bash
# Disposable offline benchmark container only. No service restart/config edit.
# Usage: bash run-cloud-evaluation.sh /app/data/.../bge-reranker-large
set -eu
if [ "$#" -ne 1 ]; then
  printf 'Usage: bash run-cloud-evaluation.sh ABSOLUTE_MODEL_DIRECTORY\n'
  exit 2
fi
model="$1"
case "$model" in
  /app/data/*bge-reranker-large) ;;
  *) printf 'Model path must be an existing bge-reranker-large directory under /app/data.\n'; exit 2 ;;
esac
case "$model" in *..*) printf 'Traversal path rejected.\n'; exit 2 ;; esac
bundle="$(cd -- "$(dirname -- "$0")" && pwd)"
for file in benchmark.py vector_worker.py payload.json; do
  test -f "$bundle/$file" || { printf 'Missing bundle file: %s\n' "$file"; exit 2; }
done
backend="$(sudo docker ps -q --filter label=com.docker.compose.service=backend | head -n 1)"
test -n "$backend" || { printf 'No running backend found; no containers changed.\n'; exit 2; }
sudo docker exec "$backend" test -x /opt/vector-venv/bin/python
sudo docker exec "$backend" test -f "$model/model.safetensors"
available="$(awk '/^MemAvailable:/ {print int($2/1024)}' /proc/meminfo)"
budget=$((available - 768))
if [ "$budget" -gt 3072 ]; then budget=3072; fi
if [ "$budget" -lt 512 ]; then
  printf 'Insufficient available memory for a guarded experiment; available=%s MiB.\n' "$available"
  exit 3
fi
output="$(mktemp -d /tmp/sg-reranker-evaluation.XXXXXX)"
free -m > "$output/host-memory-before.txt"
getconf _NPROCESSORS_ONLN > "$output/host-cpus.txt"
printf 'Host MemAvailable=%s MiB; benchmark memory.max=%s MiB; swap disabled.\n' "$available" "$budget" |
  tee "$output/budget.txt"
sudo docker stats --no-stream --format '{{.Name}} CPU={{.CPUPerc}} MEM={{.MemUsage}}' > "$output/application-baseline.txt"
image="$(sudo docker inspect --format '{{.Image}}' "$backend")"
name="sg-reranker-evaluation-$(date +%s)-$$"
created=0
stats_pid=0
cleanup() {
  if [ "$stats_pid" -gt 0 ]; then kill "$stats_pid" 2>/dev/null || true; fi
  if [ "$created" -eq 1 ]; then sudo docker rm -f "$name" >/dev/null 2>&1 || true; fi
}
trap cleanup EXIT
sudo docker create --name "$name" --pull never --network none --cpus 2 \
  --memory "$budget"m --memory-swap "$budget"m --pids-limit 128 \
  --user 0:0 --cap-drop ALL --security-opt no-new-privileges \
  --read-only --tmpfs /tmp:rw,size=128m --volumes-from "$backend":ro \
  --mount "type=bind,source=$bundle,target=/evaluation,readonly" \
  --mount "type=bind,source=$output,target=/evaluation-output" \
  -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONIOENCODING=utf-8 \
  -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 -e TOKENIZERS_PARALLELISM=false \
  -e HF_HUB_DISABLE_PROGRESS_BARS=1 -e SCHOLAR_GRAPH_RERANKER_THREADS=2 \
  -e OMP_NUM_THREADS=2 -e MKL_NUM_THREADS=2 -e OPENBLAS_NUM_THREADS=2 \
  -e HF_HOME=/evaluation-output/cache -e TORCH_HOME=/evaluation-output/cache \
  --entrypoint /opt/vector-venv/bin/python "$image" \
  /evaluation/benchmark.py --python /opt/vector-venv/bin/python \
  --worker /evaluation/vector_worker.py --pool /evaluation/payload.json \
  --model "$model" --out /evaluation-output --memory-mib "$budget" \
  --scope-label tencent-cloud-isolated-resource-benchmark > "$output/container-id.txt"
created=1
sudo docker start "$name" > /dev/null
sudo docker stats --format '{{json .}}' "$name" > "$output/container-stats.jsonl" 2>&1 &
stats_pid=$!
sudo docker logs -f "$name" > "$output/container.log" 2>&1 || true
sudo docker wait "$name" > "$output/exit-code.txt"
sudo docker inspect --format '{{json .State}}' "$name" > "$output/container-state.json"
free -m > "$output/host-memory-after.txt"
printf 'Benchmark only; original backend/frontend unchanged. Evidence: %s\n' "$output"
cat "$output/exit-code.txt"
cat "$output/container-state.json"
