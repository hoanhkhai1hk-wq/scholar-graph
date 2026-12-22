# 回归测试执行范围

[最终汇总](junit/summary.json)　**1,190 个不同用例全部通过**，0 失败、0 错误、0 跳过。全部测试均在 Windows 本地执行。没有部署操作。

| 执行批次 | 通过 | 说明 |
|---|---:|---|
| [首次快速](junit/fast.xml) | 223/223 | 原快速集 |
| [首次常规](junit/full.xml) | 1,169/1,171 | 命名标量参数的两个用例失败，原始报告保留 |
| [最终快速](junit/fast-final.xml) | 223/223 | 用例与原快速集逐项相符，已包含在常规测试里 |
| [最终常规](junit/full-final.xml) | 1,181/1,181 | 匹配此前 557 项、24 项新增和 600 项其他测试 |
| [真实集成](junit/integration.xml) | 9/9 | 与常规组无重复。2 条 pytest 警告涉及 record_property 与 xunit2 兼容性 |

[集成清单](junit/optional-acceptance.txt)含真实 BGE-M3/Chroma 检索、541 页长书解析和索引、两项 PaddleOCR、五项真实模型用例。集成测试的模型调用不计入 200 题准确率。OCR 使用从已有本机缓存复制到 output 的副本，长书只在本地解析。未修改原 PDF 或模型。

## 执行记录

从项目根目录运行，前两行测试组会重新生成报告。历史原始记录需保留时使用不同 JUnit 文件名。集成测试需要本机依赖与真实模型配置，可能发生 API 费用。

```powershell
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer fast -q -p no:cacheprovider --tb=short --junitxml=test-records/research-200-retest-20261220/junit/fast-final.xml
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -m 'not real_model and not real_vector and not longbook and not ocr' -q -p no:cacheprovider --tb=short --junitxml=test-records/research-200-retest-20261220/junit/full-final.xml

$env:PYTHONDONTWRITEBYTECODE='1'
$env:SCHOLAR_GRAPH_OCR_CACHE_DIR=(Resolve-Path 'output/research-200-retest-20261220/ocr-cache').Path
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -m 'real_model or real_vector or longbook or ocr' --run-vector --run-real-model --run-longbook --run-ocr -q -p no:cacheprovider --tb=short --junitxml=test-records/research-200-retest-20261220/junit/integration.xml

backend/.venv/Scripts/python.exe -B -X utf8 test-records/research-200-retest-20261220/verify_full.py
```

[最终代码与测试摘要](final-code.json) · [验收报告](README.md)
