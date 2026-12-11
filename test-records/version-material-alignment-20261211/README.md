# 任务A：研枢版本与材料对齐验收

日期：2026-12-11。代码基线：`0db94a0082d8b52994b86cf87f1a4975274194b4`。本轮仅修改文档、静态版本登记与本目录证据，不改业务逻辑、不部署、不提交或推送Git。

## 本次对齐

1. README、技术文档Markdown/PDF和数字登记的参考文献当前口径为**40/40**，明确累计验收提交**a39c2c8、223/223**。40/40源于同一官方Attention样本，历史32条核验复用、新增8条真实下载/解析。原实现提交135e024，不把后续a39c2c8误写成P1-1首次实现提交。
2. README、技术文档架构与后端README明确：实际已验证的混合排序为**贡献加权RRF**，`bge-reranker-large`仅做本机Top-N轻量重排容量评估，未上线。P1-3的本机限额、延迟、内存与云端未实测边界均保留。
3. 新增[五版能力表](../../docs/version-capabilities.md)和[机器可读版本标识](../../docs/version-capabilities.json)，分开cc774b5、a39c2c8、146af6f6、bfb882bd、0db94a00；每版代码实现、本机验证、云端验证三栏独立。所有云端功能均为“未验证”。
4. 技术PDF重新生成，仍为**14页**；原20项数字中只升级M16来源，其余19项保留历史批次。历史200项回归不冒充当前223项。旧提交总检查正文显式标历史，旧记录不重写成当前结论。

## 真实云端版本核验

先读取后端`workspace_routes.py`的`APIRouter(prefix='/api/v2')`与`@router.get('/system')`，再读取前端`app/api/workspace/[...path]/route.ts`转发规则及`lib/workspace.ts`的URL选择，确认公网请求应为：

```text
GET http://134.175.43.28:3000/api/workspace/system
    → 后端 GET /api/v2/system
```

2026-12-11 **13:53:55，北京时间**实发只读GET，HTTP **200**。自报：

|字段|实际返回|含义|
|---|---|---|
|revision|cc774b52845f2bb5d648b5785f23ddfc2922e7d7|部署环境自报提交；不是服务端自动检查镜像源码的证明|
|workspace_release|20261027-workbench-r2|前端门禁使用的兼容标识，不是功能更新提交号|
|api_version|2.0|工作台API版本|
|qa_mode|deepseek|服务端自报配置，不等于本轮调用模型验收|
|research_retrieval|lexical|配置为词法检索，不把云端说成已启用混合召回|

见[原始响应](cloud-system-response.json)与[请求核验记录](cloud-version-check.json)。没有从首页HTML读版本，没有猜路径。接口能力布尔值不能替代功能验收；本轮没有实际云端问答、文献下载、重排或三批新功能验收。未上传部署包、未更新服务器/容器，不能声称云端已更新。

## 回归与文档校验

|检查|结果|证据|
|---|---|---|
|最终规定快速回归|**223/223通过，0失败、0错误、0跳过**；784项未选中，23.26秒|[JUnit](fast-223.xml)、[日志](fast-223.log)|
|首次本轮快速回归|223通过，0失败/错误/跳过，25.13秒；后续只补材料批次标签并重新跑最终回归|fast-before-final-labels.xml、fast-before-final-labels.log|
|测试集合一致性|223个测试标识及顺序与第三批发布前JUnit一致；未改快速清单|[材料检查](material-check.json)|
|历史五版证据|逐提交解析对应JUnit，均为223通过；前三批浏览器13/12/10项分别核验，未重跑历史五个版本|[版本证据索引](version-evidence.json)|
|数字与PDF|20/20源证据→JSON登记→Markdown→PDF一致；14页≤30页；物理页面文字无越界|[材料检查](material-check.json)、[构建记录](document-build.json)|
|视觉检查|全14页联系表及第5/11/14页放大复核通过，文字/表格无重叠、裁切或孤行|[联系表](technical-contact-sheet.png)、technical-page-05.png、technical-page-11.png、technical-page-14.png|
|改动范围|1964份原有保护文件哈希一致；业务源码、兼容门禁、原文坐标/融合算法均未变；原有UploadForm/tsconfig改动保留|[范围核验](scope-check.json)|

回归使用仓库外完整导出的`0db94a00`源码与最终9份材料，复用已有虚拟环境/前端依赖；原工作区无关UploadForm/tsconfig修改不并入受测导出。本机`.env`未带入导出，`--no-key`剥离凭据，未启动模型、云部署或服务。运行产物写仓库外隔离目录，JUnit/日志写本证据目录；原项目`data/`不作测试输出，原始`pdf/`不修改。保护哈希没有覆盖整个被忽略的data目录，不把它表述成原始data全量前后快照。

## 改动文件

|文件|修改目的|
|---|---|
|README.md|40/40、累计验收提交、RRF与reranker边界、真实云端版本观察|
|backend/README.md|纠正可选重排实验被读成上线事实的架构口径|
|docs/technical-document.md|逐项能力、架构、参考下载、当前/历史回归、云端与边界对齐|
|docs/technical-document.pdf|从当前Markdown离线重建的14页PDF|
|docs/submission-metrics.json|M16切换到真实40条恢复审计，其余19项历史数字保留|
|docs/version-capabilities.md|五版实现/本机/云端三栏能力表|
|docs/version-capabilities.json|静态材料版本、完整提交标识、验证范围与云端观察|
|docs/technical-document-build.md|当前PDF构建与证据校验说明，避免旧脚本写回32/40|
|docs/提交总检查报告.md|在原历史报告前增加当前口径与历史范围说明|

除此仅新增本目录的报告、JSON、JUnit、日志、预览与文档校验脚本；后端/前端业务代码、测试业务断言和原契约不变。文件字节哈希见`manifest.json`。

## 复现与过程记录

```powershell
# 文档准备：只读原证据并生成静态版本与数字登记
backend/.venv/Scripts/python.exe test-records/version-material-alignment-20261211/verify_materials.py --prepare
# PDF构建：输出临时目录须在原data/之外
$env:SG_DOC_BUILD_DIR = Join-Path $env:TEMP 'scholar-materials-build'
node scripts/build_technical_document.cjs
backend/.venv/Scripts/python.exe test-records/version-material-alignment-20261211/verify_materials.py --build-dir $env:SG_DOC_BUILD_DIR
```

版本表的cc774b5历史容器JUnit位于本机被忽略的`data/baseline-cc774b5-20261209/`，未公开分发原数据；索引保留读取摘要和SHA-256。其他四版JUnit已直接从对应提交的Git对象读取核对。没有相应本机历史数据时，复现应明确报告缺失，不能自行补数。

`verify_materials.py`只用于材料核对，不改业务。初次执行遇到Windows默认GBK解码UTF-8源码失败，已显式指定UTF-8并重跑通过；不涉及业务模块修复。最终标签补正后再次重建PDF、重跑223项并核对，初次JUnit仍留存。旧2026-10-30数字生成/校验脚本及旧业务证据均未修改。


## GitHub提交前复核（2026-12-11）

本报告上半部及 `manifest.json`、`scope-check.json` 是任务A实现阶段的快照，其中“未提交/推送”的字段描述生成时状态。本节记录后续明确授权的GitHub发布准备，原实现证据保持可追溯。

- 目标：公开仓库 `hoanhkhai1hk-wq/scholar-graph` 的 `main`；提交信息：**任务 A：版本与材料对齐**。准备时本地与远端基线均为 `0db94a0082d8b52994b86cf87f1a4975274194b4`。
- 本次只纳入原9份已验收材料及本目录证据。9份材料与原交付清单字节一致；业务源码、运行兼容标识、原契约及教师两点实现均未修改。原有UploadForm/tsconfig和其他无关工作区修改不提交。
- 将实际暂存内容完整导出到仓库外独立检出，再运行规定快速层：**223/223通过，0失败、0错误、0跳过**；784项未选中，JUnit耗时25.262秒。见[publish-fast-223.xml](publish-fast-223.xml)、[日志](publish-fast-223.log)。223个测试标识及顺序与任务A最终验收一致。
- 保留并启用既有 `services/git-hooks/pre-commit`；提交从隔离检出执行，使钩子产生的临时数据也写在仓库外。原项目 `.env`、`pdf/`、`data/` 不修改、不纳入提交；没有部署或更新云端。
- 原验收PDF、14页视觉复核、20项数字和五版能力表均保持原交付内容；没有把本次223项回归冒充重新做了云端功能验收。云端13:53:55的版本响应仍按原观察时刻报告。
- 材料及原证据配置凭证值检查未匹配，核验范围见[publish-preflight.json](publish-preflight.json)；暂存/受测文件哈希见[publish-manifest.json](publish-manifest.json)。不输出配置凭证值。
