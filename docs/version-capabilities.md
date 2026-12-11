# 研枢版本能力与验证范围

材料日期：2026-12-11。当前代码基线：`0db94a0082d8b52994b86cf87f1a4975274194b4`。本表按版本追加记录；实现、验证与部署分开判断，后续验收不能倒填给旧版。

“代码已实现”表示该提交包含实现；“本机已验证”只覆盖链接中的实际样本；“云端已验证”必须有同版本部署后的功能验收。GitHub提交/推送不等于部署。后续版本继承前版实现，专项数字只归实际执行的批次，不将测试集合相加。

|版本与提交哈希|代码已实现|本机已验证|云端已验证|
|---|---|---|---|
|基线 `cc774b5`<br>`cc774b52845f2bb5d648b5785f23ddfc2922e7d7`|六大模块既有实现、教师要求的统一段落坐标定位与贡献加权RRF、显示开关和搜索焦点修复。本版参考文献历史结果32/40，不倒填后续40/40。|223/223容器快速回归；历史记录 `data/baseline-cc774b5-20261209/container-fast.xml` 不随公开仓库分发，本次[证据索引](../test-records/version-material-alignment-20261211/version-evidence.json)登记摘要和哈希。|**未验证**。仅2026-12-11系统接口自报此提交，未执行本版云端功能验收。|
|P1累计验收 `a39c2c8`<br>`a39c2c84219e05751efae8a8a3fb1b76cf21d01a`|arXiv ID→Semantic Scholar→Crossref→标题兜底；公式专项校验、低置信度“未识别”和问答拦截；题名兜底与摘要脚注过滤。P1-3只提交容量评估，未上线reranker。|**参考文献40/40、223/223**；40份原件/解析均核验，原32条复用、新增8条。原补齐实现`135e024`，本行是P1-1至P1-4累计验收基线；见[P1-4发布前JUnit](../test-records/reference-abstract-fix-20261210/prepush-fast-223.xml)与[40条恢复报告](../test-records/item04-recovery-20261209/README.md)。|**未验证**|
|升级第一批 `146af6f6`<br>`146af6f6c29a181670b8423a6999db471ccae0c8`|论文库紧凑/舒适列表、工具栏与摘要预览；阅读器拖动分栏、目录/参考页签、专注阅读、返回位置、手机切换。笔记面板当时占位，不倒填第二批功能。|**223/223**、偏好专项5/5、最终浏览器13/13，含长标题、原生/扫描回源、缩放和手机布局。见[第一批报告](../test-records/library-reader-refinement-20261211/README.md)。|**未验证**|
|升级第二批 `bfb882bd`<br>`bfb882bd09398852e8c217032d0181004e0b1df7`|收藏回答原文依据、服务端核对来源、独立个人批注、按论文/时间查看及编辑；Markdown/BibTeX/RIS导出、已做笔记筛选；无依据不创建笔记。|**223/223**、笔记专项33/33、最终浏览器12/12；实际导出样本及独立格式解析通过，不冒充Zotero桌面导入验收。见[第二批报告](../test-records/evidence-notes-export-20261211/README.md)。|**未验证**|
|升级第三批 `0db94a00`<br>`0db94a0082d8b52994b86cf87f1a4975274194b4`|按课题保存材料/问题/笔记并隔离会话；方法/数据集/结果/局限矩阵，非空单元格有回源依据，无依据留空或待核对。矩阵是原文摘录候选，不是已人工核对的综述。|**223/223**、分组/笔记专项57/57、最终浏览器10/10；Attention与BERT补验8个可回源单元格。浏览器问答用摘录模式，不是生成模型质量评测。见[第三批报告](../test-records/research-groups-matrix-20261211/README.md)。|**未验证**|

## 真实版本接口与本次云端观察

- 后端[`workspace_routes.py`](../backend/scholar_graph/workspace_routes.py)声明`APIRouter(prefix='/api/v2')`及`@router.get('/system')`，调用[`Workspace.system()`](../backend/scholar_graph/workspace.py)。真实后端接口为`GET /api/v2/system`。
- 前端[`工作区代理`](../frontend/app/api/workspace/[...path]/route.ts)转发至`${API_BASE_URL}/api/v2/...`；[`workspaceUrl()`](../frontend/lib/workspace.ts)使用同一代理。公网核验地址为[GET /api/workspace/system](http://134.175.43.28:3000/api/workspace/system)。没有依据首页HTML或猜测路径。
- 2026-12-11 13:53:55（北京时间）只读GET返回HTTP 200：`revision=cc774b52845f2bb5d648b5785f23ddfc2922e7d7`、`workspace_release=20261027-workbench-r2`、`api_version=2.0`、`qa_mode=deepseek`、`research_retrieval=lexical`。见[原始响应](../test-records/version-material-alignment-20261211/cloud-system-response.json)和[请求核验记录](../test-records/version-material-alignment-20261211/cloud-version-check.json)。观察只代表该时刻。
- `revision`来自环境变量`SCHOLAR_GRAPH_REVISION`，不是服务端自动校验镜像源码所得；`workspace_release`是兼容门禁使用的协议标识，不是最新功能提交号。本次不改兼容标识及门禁。材料版本和完整Git哈希见[版本标识JSON](version-capabilities.json)，不能把它写成云端版本。
- `capabilities`布尔值及`model_configured=true`分别是能力声明和配置状态，不替代实际功能、模型调用或公网安全验收。
- 本次未上传部署包、未更新服务器/容器、未验收新版本，不声称云端已更新。部署包真正上云且对应功能验收通过后，才能更新“云端已验证”并补证据。

## 排序方案的当前口径

实际已验证的混合检索采用**贡献加权RRF**，无向量环境时明确词法回落。本次云端自报`lexical`，未执行实际查询，不写成云端混合检索已启用。

`bge-reranker-large` **未上线**。P1-3仅在本机限2个逻辑CPU、4 GiB进程树提交内存后评估，结论“只能对Top-N轻量重排”：峰值RSS 2917.219 MiB，Top-3/256 token温态中位数2.3434秒，Top-10/512 token为16.6468秒。限额不等于Linux整机2核4G，未验证云端或与BGE-M3共驻留；Top-3是评估档位，未改生产参数，也没有排名质量评测。见[P1-3原报告](../test-records/reranker-capacity-20261210/README.md)。

## 后续如何更新

每个新版本追加完整提交哈希、独立证据及环境；本机与云端分别登记。旧版本的历史失败和未验证状态保留。只有版本号或接口可达时记录“接口核验”，功能栏仍写“未验证”。本次223项回归及PDF检查见[材料对齐验收报告](../test-records/version-material-alignment-20261211/README.md)。
