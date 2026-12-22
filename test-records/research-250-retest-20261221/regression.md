# 全部回归验收

**最终 1,200 个不同用例通过，失败 0，错误 0，跳过 0。** [用例去重与前版比对](junit/summary.json) · [核验脚本](verify_full.py) · [五轮复测结果](README.md)

| 用例集 | 通过 | 计数方式 |
|---|---:|---|
| [快速回归](junit/fast.xml) | 223/223 | 与上版快速用例标识相同，已含于常规集 |
| [常规全量](junit/full.xml) | 1191/1191 | 原 1181 项加 10 项新测试 |
| [真实集成最终完整批次](junit/integration-final.xml) | 9/9 | 与常规用例无重复 |
| [研究专项](junit/targeted.xml) | 228/228 | 单独排查，不重复计入 |
| [选取的检索与校验测试](junit/focused.xml) | 67/67 | 单独排查，不重复计入 |

核验脚本使用 JUnit 的 classname 和 name 核对标识，覆盖上次 1190 个不同用例。所有最终报告均检查失败、错误、跳过和重复项。完整回归在 250 题复测结束后启动。这里的范围为与上轮相同的 pytest 全层，包括真实模型、BGE-M3、两项 OCR 和 541 页长书，不含额外前端浏览器验收或云端部署。

## 先前未通过的运行

最初研究专项在受限环境输出四项后停顿，该进程已停止，没有生成完整 JUnit。随后在本机正常测试环境完成 67 项和 228 项测试。

[首次集成](junit/integration.xml)为 6/9。流式问答未收到 token，翻译至中文与中文转英文的两个用例都在获取中文翻译时收到 502。响应信息不足以判定具体上游原因。[匿名直连探测](integration-probe-2026-12-21T01-05-06.855732+00-00.json)的 TLS 1.3 证书验证通过，未附鉴权的请求返回 401。[完整真实模型子集](junit/real-model-recheck.xml)在明确使用直连的进程中重跑为 5/5，随后整组集成 9/9。两次结果均保留。未改测试断言、业务代码、TLS 验证或任何问答评测记录。复跑成功不能说明外部服务永久稳定。真实向量与长书测试发出 record_property 和 xunit2 兼容性警告。

## 重跑方法

本机需保留现有 PDF、已安装的推理依赖、模型和环境变量。集成测试会调用真实 DeepSeek。下列示例输出到 output，避免覆盖首次记录。OCR 使用从已有本机模型复制的缓存，所有环境选择仅限当前进程。

```powershell
$report = 'output/research-250-retest-20261221'
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:SCHOLAR_GRAPH_OCR_CACHE_DIR = (Resolve-Path "$report/ocr-cache").Path
$env:SCHOLAR_GRAPH_DEEPSEEK_LOCAL_PROXY = '0'
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer fast -q -p no:cacheprovider --tb=short --junitxml="$report/fast.xml"
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -q -p no:cacheprovider --tb=short -m 'not real_model and not real_vector and not longbook and not ocr' --junitxml="$report/full.xml"
backend/.venv/Scripts/python.exe -B -X utf8 -m pytest tests --layer full -q -p no:cacheprovider --tb=short -m 'real_model or real_vector or longbook or ocr' --run-vector --run-real-model --run-longbook --run-ocr --junitxml="$report/integration.xml"
```

