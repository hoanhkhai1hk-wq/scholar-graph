# 研枢研究工作台复验

本地工作区基线为 `1c320c62`，保留[上轮六项优化](../research-improvements-20261220/README.md)。本轮未推送或部署。验收在五篇公开论文的独立副本上完成，浏览器环境关闭外部模型，单独的联网评测记录见下文。

## 研究问答

| 检查 | 上轮 | 本轮 |
| --- | ---: | ---: |
| 同一批 14 道开发题中，指定页和原文进入前五条候选 | 11/14 | 13/14 |
| 固定本轮候选及空作者档案时，旧、新两种请求正文的 UTF-8 字节数 | 421,442 | 227,754 |

- 检索优先考虑语料定义和作者对模型规模的直接陈述。语料问题在本地先取至多 96 条，再排到 48 条以内。训练数据题的指定片段从未入选升到第 2，参数规模从第 7 升到第 2，预训练语料从第 4 升到第 1。上下文窗口题指定的第 6 页仍排第 6。第 8 和第 10 页也有正确数值，计分仍按事先指定的页面执行。[上轮对照](rank-changes.json)和[原始结果](recall.json)中对照不同，后者的 before 为未经扩展的基础检索。
- [请求体对照](payload.json)使用同一批 439 个候选，逐条比对论文编号、证据编号、页码和引文，四个字段均相同。写作模型不再接收候选中的定位框、内部文件哈希和文档源路径。引用校验和高亮仍从服务端原始候选恢复。正文缩小 46.0%，不含系统指令和请求头，未测 token、费用或端到端时延。
- [本轮在线尝试](answers.json)计划 8 道开发题，首题调用 deepseek-chat 返回 UPSTREAM_ERROR，无 HTTP 状态码和最终答案，随后停止，另 7 题未调用。匿名直连及系统默认路径均出现 TLS 握手失败，curl 退出码 35，HTTP 000。无法由此判断密钥或账户余额。没有本轮在线准确率。
- [历史回答回放](replay.json)读取 item02 历史 14 个 SSE 终态，逐条将归档引文作为独立片段，重新检查原文、页码、数值和计算。13 条通过并保留段落，包含应当拒答的样本。M4 把上下文长度写成带下标的等式，被当前未核对公式保护拦截。现在提示模型用普通文字描述参数值与单位，未放宽校验。回放没有重新生成答案，无法验证提示词的线上效果。

## 观点冲突与实验条件

矩阵优先展示指标附近有实测值的引文。规则识别中英文的明确升降表述、多词干预项、对照基线、数据划分与翻译方向。遇到否定、条件不充分、指标混杂或不显著表述时保守处理。方向提示只供复核，不自动断言论文结论冲突。比较依据局限于每篇被选出的摘录，并未覆盖全文所有实验。

[五篇真实论文的 10 组比较](comparison.json)中，8 组摘录指标不同，2 组待核对，未发现满足条件的反向表述。方向相反的正例来自[构造测试](../../tests/test_research_validation.py)。例如 [Attention 与 GPT-2](browser/pairs.png) 均报告 WMT14 BLEU，但摘录中的翻译方向和测试集信息不足以直接比较，系统保留待核对。

## 界面与交互

- 生产构建通过。在独立目录使用本地依赖，上传表单及 tsconfig 使用 HEAD 版本，原工作区两个文件保持原样。
- [浏览器记录](browser/report.json)覆盖论文库、阅读器、详情、研究问答、图谱、分组、检索、写作、上传、设置和登录。1440 × 900 与 390 × 844 共 22 个首屏均返回 200，无整页横向溢出、脚本异常或 4xx/5xx 响应。检查范围为首屏与下列交互，不等于全功能端到端通过。
- [交互日志](browser/actions.json)记录 320、390、768、1440 像素下的展开菜单，均位于屏幕内。[选文后填入示例](browser/qa-selection.png)验证发送按钮可用，未发送。隔离库创建五篇论文的研究分组，实测生成矩阵，打开结果引文并[跳到 PDF 第 1 页](browser/jump.png)，从 1440 调到 980 像素后高亮仍有可见区域。这次使用原生 PDF，未重测扫描件，也未做像素级配准。
- [桌面问答](browser/qa-1440.png) · [手机问答](browser/qa-390.png) · [手机阅读器](browser/read-390.png) · [论文详情](browser/papers-390.png) · [桌面图谱](browser/graph-1440.png)

## 自动测试与复现

断网运行本机已有的 00174825 后端镜像，相关源码以只读形式挂载。对比旧 JUnit 的类名与测试名，原 442 项均存在，各组无重叠。新加 27 项，合计 469 项通过，失败、错误、跳过均为 0。JUnit 已去除主机名。

[快速回归 223](junit/fast.xml) · [工作台 112](junit/special.xml) · [问答 26](junit/coverage.xml) · [已有优化与公式 81](junit/improvements.xml) · [本轮专项 27](junit/validation.xml)

在具有历史 item02 验收库的本机可执行以下命令。最后一条需要已有 DeepSeek 配置，会将公开样本片段发往模型服务，最多 12 次请求，每次最多输出 1200 token，可能产生费用。

```powershell
backend/.venv/Scripts/python.exe -B -X utf8 tests/evaluate_research_sources.py data/item02-20261028/records output/recall-current.json
backend/.venv/Scripts/python.exe -B -X utf8 tests/replay_research_validation.py data/item02-20261028 output/replay-current.json
backend/.venv/Scripts/python.exe -B -X utf8 tests/evaluate_research_answers.py --live data/item02-20261028/records output/live-current.json
```
