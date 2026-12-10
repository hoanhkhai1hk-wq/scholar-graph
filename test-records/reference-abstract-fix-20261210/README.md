# 参考文献标题与摘要脚注修复验收

日期：2026-12-10。基线提交：`2109ce41c9e639e2ccf53c553e58b20f9f8c64bb`。

本次修复了两类问题，覆盖四处参考文献显示。以下为本机实际记录及隔离接口的验证结果；本报告随“P1-4 标题与摘要修复”提交发布，云端部署未更新。

## 参考文献标题

旧记录的 `title`（题名）为空，但原文参考文献段落仍保留了题名。现在在工作台读取时，按同一论文中唯一的参考文献编号重提取，只补缺失字段。已有题名及非空字段保留；编号重复、来源缺失、已有标识/年份/作者与来源冲突时，不强行补题名。问号结尾题名后的明确会议名称单独保留在期刊/会议字段。

仍未提取到题名时，显示依次使用 arXiv 标识、DOI、作者/年份/期刊；后者明确标注“题名待核对”。全部字段都缺少时显示“参考文献信息待核对”。这些显示标签不会写入题名字段，也不会冒充可用于下载匹配的真实题名。

四处显示共用同一规则：结构化阅读、原版式阅读、批量获取参考文献、生成写作的参考文献列表。

| 本机样本范围 | 修复前缺少题名 | 修复后缺少题名 |
| --- | ---: | ---: |
| `workbench-review` 中 Attention 的参考文献 | 40 | 0 |
| `workbench-runtime` 中三个旧原生/扫描版本 | 112 | 0 |

两个范围含相同文献的不同记录，不能相加当作152篇不同论文。数值表示成功补出非空题名，并非独立人工标注集的准确率。

实际例子：

- 第1条：“（标题未提取）” → `Layer normalization`。
- 第2条：“（标题未提取）” → `Neural machine translation by jointly learning to align and translate`。
- 第16条：“（标题未提取）” → `Can active memory replace attention?`，会议名称保留在独立字段。

逐条字段、编号及来源文件摘要见 [before-after.json](before-after.json)；真实前端函数输出见 [frontend-labels.log](frontend-labels.log)。

## 摘要脚注

原有脚注清理函数只用于 GROBID 新提取，未覆盖本机保存的摘要更正记录。现在工作台有效摘要和首页摘要恢复也使用同一过滤规则，清除带明确作者注释提示的脚注尾段及显式 Markdown 脚注语法。

| 真实摘要 | 修复前字符数 | 修复后字符数 | 清理内容 |
| --- | ---: | ---: | --- |
| Attention Is All You Need | 2083 | 1138 | `* Equal contribution…`、作者分工、`† Work performed…` |
| LoRA | 1670 | 1394 | `* Equal contribution…` 及后续页脚注释 |

Attention 的 `28.4`、`41.8` 等原文数值保留；LoRA 的真实代码链接保留。完整摘要前后文本见 [before-after.json](before-after.json)，摘要尾部对比见 [before-after.log](before-after.log)。

边界：不会按星号、上标或普通数字一律删除。普通 `[1]` 引用、`x*y`、`x²`、`cm²`、`H†`、统计数值和代码链接均有保留用例。无明确语法或作者脚注提示的模糊文本保留，不猜测删去；不修改原文块、坐标、证据引用或冻结的原始记录。

## 223项回归

使用原有快速回归入口和选择规则，未改测试名单：**223通过，0失败，0跳过**。新专项测试不加入这223项，以免改变原验收口径。

- [fast-223.xml](fast-223.xml)：JUnit原始结果。
- [fast-223.log](fast-223.log)：控制台输出。

## 专项与前端检查

- 新专项测试及原有工作台、布局测试：**40通过**，见 [targeted.xml](targeted.xml)、[targeted.log](targeted.log)。覆盖字段冲突、重复来源、原始记录不变、有效摘要、缓存、阅读接口及获取计划接口。
- 前端真实标签函数：40条真实文献显示、5种缺字段兜底均通过，见 [frontend-labels.json](frontend-labels.json)。
- TypeScript检查通过，退出码0；编译器无输出，日志记录命令及退出状态，见 [verification.json](verification.json)、[typecheck.log](typecheck.log)。

## 运行与文件保护

回归在仓库外临时导出的源码副本运行，虚拟环境和前端依赖通过目录联接复用。避免回归入口在本仓库 `data/` 中生成测试记录。临时副本包含当前改动；各文件摘要及实际测试统计见 [verification.json](verification.json)。

原始 `data/` 与上一次发布结束时的本机快照对比：376803个常规文件，无新增、删除或大小/修改时间变化，排除依赖目录联接；所用原始JSON及SQLite另作SHA-256逐文件核对。`.env`、`pdf/`、既有UploadForm/tsconfig修改及其他已跟踪代码保持不变，见 [protected-files.json](protected-files.json)。

复现真实数据对比（只读本机来源，将运行数据写入系统临时目录）：

```powershell
backend/.venv/Scripts/python.exe test-records/reference-abstract-fix-20261210/verify_before_after.py --source-root 'D:\AI_Workspace\Tasks\scholar-graph' --output 'D:\AI_Workspace\Tasks\scholar-graph\test-records\reference-abstract-fix-20261210'
node test-records/reference-abstract-fix-20261210/verify_frontend.cjs
```

边界：两个脚本需要本机保留上述历史样本和前端依赖；在其他机器可运行 `tests/test_reference_abstract_display.py` 中的自建样本测试。原始JSON、SQLite及PDF未复制进本证据目录。

## 当前代码复核

再次核对10个改动文件与已验收副本完全一致，重跑结果为223通过、0失败、0跳过。真实样本前后对比及前端标签验证也重新执行通过。见 [fast-223-recheck.xml](fast-223-recheck.xml)、[fast-223-recheck.log](fast-223-recheck.log)、[recheck.json](recheck.json)。本次未重复修改业务代码。

## P1-4发布前检查

提交范围为标题提取兜底、摘要脚注过滤、四处参考文献显示、专项测试及本证据目录。`.env`、`pdf/`、`data/`、已有UploadForm/tsconfig修改均不纳入提交。

在仓库外导出拟提交版本后，重新执行原有223项回归、40项专项及前端类型检查。新结果见 [prepush-fast-223.xml](prepush-fast-223.xml)、[prepush-fast-223.log](prepush-fast-223.log)、[prepush-targeted-40.xml](prepush-targeted-40.xml)、[prepush-targeted-40.log](prepush-targeted-40.log)、[prepush-typecheck.log](prepush-typecheck.log) 和 [publication-checks.json](publication-checks.json)。

提交时仅对本次命令指定临时提交钩子：先核对暂存树未变，再在隔离副本运行原有快速回归入口，避免默认钩子向本仓库 `data/regression/` 写入。仓库的钩子文件和配置均保持原样。
