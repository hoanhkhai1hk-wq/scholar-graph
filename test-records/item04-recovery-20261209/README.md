# 1.4 参考文献缺失恢复验收

补验期间：2026-12-09 至 2026-12-10（北京时间）。

## 验收结果

同一篇官方 Attention Is All You Need 的 40 条参考文献，从 **32/40 提升到 40/40**。历史 32 条逐份验证原件 SHA-256 后复用；本轮新增 8 条均有真实公开 HTTP 200 PDF 响应、身份核验、原件及合规解析记录。8 条新增的最新解析状态均为 completed（完成）、100%。

最终 40 条全量任务：`cd19867e74a448e79fb8fea2515011cb`，状态 completed（完成），处理 40/40，成功 40、失败 0。最终一轮已存在 39 条；本轮恢复过程中真实新增 8 条，不把复用说成重新联网下载。隔离库共 41 篇，包含 40 篇参考文献和 1 篇源论文。

这是本机隔离验收库的结果。没有以软件测试替代联网下载或真实解析，也不将这个单篇论文样本的取得率推广到任意文献集合。

## 原始 8 条失败与逐条复查

原记录为 [第4项报告](../第4项报告.md)及 [remaining-references.json](../item04-20261028/remaining-references.json)。原编号为 12、13、14、25、26、29、33、40；原错误均为 PAPER_NOT_FOUND（未找到论文），原文“arXiv 未找到唯一匹配论文；未选取相似标题冒充结果。”这 8 条原输入均无 arXiv ID 和 DOI，不是 ID 字符串解析格式错误的证据。

|编号|文献|逐条诊断与处理|结果|
|---:|---|---|---|
|12|Gradient flow in recurrent nets: the difficulty of learning long-term dependencies|旧引用没有 arXiv ID/DOI，旧通道未取得唯一匹配。作者目录中的题名、四位作者及 2001 年一致；公开作者版的字体编码不可直接读取，已用真实 OCR 完成 15 页。机构目录另记 2000 年，差异保留，未擅改原引用。 [公开全文](https://sferics.idsia.ch/pub/juergen/gradientflow.pdf)|已取得；15 页，解析 100%|
|13|Long short-term memory|旧引用没有 arXiv ID/DOI，旧通道未取得唯一匹配。作者目录明确列出 1997 年论文和公开 PDF；其文字层字体编码异常，已完成 32 页真实 OCR。中断前的 15 页从检查点恢复。 [公开全文](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf)|已取得；32 页，解析 100%|
|14|Self-training PCFG grammars with latent annotations across languages|旧通道未覆盖此 EMNLP 论文。按官方 2009 年目录精确题名查找，并核对两位作者和年份，取得 D09-1087 全文。 [公开全文](https://aclanthology.org/D09-1087.pdf)|已取得；10 页，解析 100%|
|25|Building a large annotated corpus of english: The penn treebank|原引用作者字段存在拼接；出版方三位作者的姓氏、人数及 1993 年均核对一致。PDF 含隐藏文字层，但原生解析返回图像块；已补逐页 OCR，并修正切换阶段的进度倒退，完成 18 页。 [公开全文](https://aclanthology.org/J93-2004.pdf)|已取得；18 页，解析 100%|
|26|Effective self-training for parsing|旧通道未取得唯一 arXiv 匹配。相近题名或不同年份结果未采用；按 NAACL 2006 官方目录核验题名、三位作者和年份，取得 N06-1020。 [公开全文](https://aclanthology.org/N06-1020.pdf)|已取得；8 页，解析 100%|
|29|Learning accurate, compact, and interpretable tree annotation|旧通道未取得唯一 arXiv 匹配。按 ACL 2006 官方目录核验完整题名、四位作者及年份，取得 P06-1055；API 候选或元数据链接本身未按全文成功计数。 [公开全文](https://aclanthology.org/P06-1055.pdf)|已取得；8 页，解析 100%|
|33|Dropout: a simple way to prevent neural networks from overfitting|旧通道未覆盖该 JMLR 原文。JMLR 2014 目录与文章页身份一致；页面给出的旧 HTTP 下载链接已仅对已核准来源升级 HTTPS，实际取得 30 页 PDF。 [公开全文](https://jmlr.org/papers/volume15/srivastava14a/srivastava14a.pdf)|已取得；30 页，解析 100%|
|40|Fast and accurate shift-reduce constituent parsing|旧通道未取得唯一 arXiv 匹配。本轮出版方姓名带中文括注，曾被误当作姓氏；现仅规范化匹配用的括注，保留原姓名，并核对五位作者及 2013 年，取得 P13-1043。 [公开全文](https://aclanthology.org/P13-1043.pdf)|已取得；10 页，解析 100%|

未取得全文：**0 条**。这里未将旧版 arXiv 查找失败推断成论文不存在，也未把 HTTP 403/429 或连接失败一概推断成付费墙。

## 代码改动与边界

- 已验证原件和引用身份绑定可复用；原始引用记录保留。
- 新查询依次使用 arXiv ID → Semantic Scholar API → Crossref → 标题查找。标题兜底覆盖已接入的 ACL、JMLR 和作者公开目录；原有严格 arXiv 标题及缩写查询仍可用。
- 公开候选要求精确归一化题名、完整作者姓氏集合、作者人数和年份一致。出版方姓名的中文括注仅参与匹配规范化，原姓名保留。
- HTTP 元数据、候选 URL、HTML 登录页或无效 PDF 均不计全文取得。PDF 签名、可读结构、前两页中的题名、真实解析及原件哈希分别核验；字体编码异常用本地 PaddleOCR 取证。
- 仅接入代码中核准的公开 HTTPS 来源；每次重定向重新检查，响应有大小和时间限制。Semantic Scholar 的 429 限流、Crossref 相近候选、连接失败等均保存在逐条请求证据中，并继续下一通道。未接入或无法核验的来源仍会返回真实失败。
- 额外修复批量任务错误详情的契约类型、无效 PDF 的异常处理、图像块的 OCR 兜底、切换 OCR 后进度单调性。原失败日志保留。

## 回归

|检查|结果|证据|
|---|---|---|
|修改前快速基线|223 通过|baseline-fast.log|
|修改后规定回归|223 通过，失败 0，错误 0，跳过 0|final-fast.xml、final-fast.log|
|新增来源、身份、解析及相关回归|103 通过，失败 0，错误 0，跳过 0|related-release.xml、related-release.log|

两个测试集合有交集，不相加。协议测试的 HTTP 替身只作为回归；8 条全文下载和真实解析的证据单列。

## 证据与复现

- [40 条逐项审计](recovery-audit.json)：实际论文 ID、原件哈希、字节、页数、分块数。
- [8 条逐项原始诊断](eight-reference-diagnosis.json)：旧错误、来源请求状态、身份依据、PDF URL、原始响应与 OCR 记录指针。
- 原始来源响应、PDF、任务和解析记录：`data/item04-recovery-20261209-run/`。
- 并行补查的原始完整记录：`data/item04-recovery-20261209-subset/`，已核验并合入同一最终库。
- 中断前的任务、初次失败、格式修复及相关测试失败保留；最终判定以 `batch-40-final.json`、本审计和两个最终 JUnit 为准。
- 一次补测因新的临时目录父目录不存在产生 setup 错误；改用既有工作区目录后全部通过，原日志及 JUnit 保存在 `related-basetemp-failure-20261210.*`。

```powershell
& backend/.venv/Scripts/python.exe tests/item04/recover_missing_references.py
& backend/.venv/Scripts/python.exe tests/item04/recover_public_subset.py
& backend/.venv/Scripts/python.exe tests/item04/finalize_reference_recovery.py
& backend/.venv/Scripts/python.exe tests/run_regression.py fast --junit test-records/item04-recovery-20261209/final-fast.xml
```

实际补验经过中断恢复及并行补查；完整过程见 `final-batch-live.log` 与各任务 JSON。模型缓存沿用已有本地缓存。证据目录包含指向忽略数据目录的链接，原文全文和模型权重不作为公开报告的一部分提交。

## GitHub 提交前复核（2026-12-10）

- 将本次暂存的源码与测试完整导出到项目外的临时目录，运行相同的 `tests/run_regression.py fast --no-key`：**223 通过，失败 0、错误 0、跳过 0**，638 项不属于快速层而未选中，耗时 22.86 秒。证据：[publish-fast.log](publish-fast.log)、[publish-fast.xml](publish-fast.xml)。本次导出仅包含实际提交的文件，不依赖原工作区的无关未跟踪测试。
- 原项目的 `.env`、`pdf/` 和 `data/` 未作为测试输出目录，也不纳入提交。既有提交钩子保留，并在外部临时检出目录执行相同回归。
- `manifest.json` 的 `head` 是修改前的基线提交；`source_sha256` 记录原工作文件字节，`git_source_sha256` 记录暂存区源码字节。两者在换行符转换时可能不同；证据目录使用 `.gitattributes` 禁用文本换行转换，公开证据的字节哈希保持一致。
