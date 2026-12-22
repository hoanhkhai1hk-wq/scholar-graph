# 六轮复测后的全量回归

**1,214 个不同 pytest 用例通过，失败 0，错误 0，跳过 0。** [按编号核验](verify_full.py) · [汇总](junit/summary.json)

| 集合 | 通过 | 计数 |
|---|---:|---|
| [常规全量](junit/regular-final.xml) | 1205 | 包含新增 14 项 |
| [本地集成](junit/offline.xml) | 4 | BGE-M3、OCR 和 541 页长书 |
| [真实模型集成](junit/model.xml) | 5 | 真实 DeepSeek |
| [快速层](junit/fast.xml) | 223 | 常规子集，不重复计数 |
| [研究与模型专项](junit/targeted-final.xml) | 266 | 常规子集，不重复计数 |

以 JUnit 中的 classname 和 name 组合去重。前三组均在最后一道真实评测完成后启动，并覆盖上轮全部 1200 个不同编号。快速层与专项在续跑期间已通过，之后全量再次覆盖。范围为现有 pytest 全层，不含额外浏览器验收或云端测试。

第一次专项在受限环境停滞，终止后未生成报告。其后[首次完整专项](junit/targeted.xml)有 1 项失败，默认研究请求的读取时限错误地从 90 秒变成 120 秒。恢复 90 秒读超时、独立设置流式总时限并增加持续传输的测试，原有断言不变。另保留较早启动的[常规运行](junit/full.xml)，最终统计取后一次。向量和长书用例有两条 record_property 与 xunit2 的兼容性警告，不影响断言。

## 重跑命令

需本地推理依赖、模型缓存和 PDF。最后一组会调用真实模型，以下输出到 output 以保护验收记录。

```powershell
$dest = 'output/research-300-retest-20261221'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY = '0'
$env:SCHOLAR_GRAPH_OCR_CACHE_DIR = (Resolve-Path "$dest/ocr-cache").Path
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -q -p no:cacheprovider --tb=short -m 'not real_model and not real_vector and not longbook and not ocr' --junitxml="$dest/regular.xml"
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -q -p no:cacheprovider --tb=short -m 'real_vector or longbook or ocr' --run-vector --run-ocr --run-longbook --junitxml="$dest/offline.xml"
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -q -p no:cacheprovider --tb=short -m real_model --run-real-model --junitxml="$dest/model.xml"
```
