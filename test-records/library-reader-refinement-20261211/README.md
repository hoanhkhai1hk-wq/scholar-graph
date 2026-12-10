# 论文库与阅读器布局、交互精修验收

日期：2026-12-11。修改前基线：`a39c2c84219e05751efae8a8a3fb1b76cf21d01a`。

第一轮精修验收的交付范围为本机源码、测试及证据，当时尚未提交或推送。本次按用户后续指令将该批改动提交至公开仓库 main，推送前复核见文末。没有更新云端部署。保留青瓷色系、原有字体与六大模块入口，未修改后端、契约、模型或混合检索算法。

## 改动文件

|文件|改动|
|---|---|
|`frontend/components/PaperLibrary.tsx`|压缩标题区；统一搜索、筛选、密度和上传工具栏；紧凑列表默认；管理入口收进“更多”；宽摘要预览及收起状态保存；基于本机真实阅读记录筛选|
|`frontend/components/SiteNav.tsx`|仅论文库首页隐藏重复搜索与上传入口，集中到该页工具栏；其他页面保持原入口|
|`frontend/components/ReadingWorkbench.tsx`|助手分栏宽度保存；问答/笔记预留页签；专注阅读；手机原文/助手切换；隐藏助手时保留未发送输入|
|`frontend/components/LayoutViewer.tsx`|目录/参考文献页签；左侧分栏宽度保存；引用后返回原位置；定位状态置于固定工具条，区分原文可定位与人工核对|
|`frontend/components/PanelResizeHandle.tsx`（新增）|拖动、键盘方向键及边界处理共用组件|
|`frontend/lib/reading-preferences.ts`（新增）|浏览器阅读状态与宽度偏好，兼容旧键名及无效/不可用存储|
|`frontend/app/celadon.css`|上述两个页面的局部布局、密度、分栏、摘要、移动端与专注模式样式|
|`tests/test_reading_preferences.py`（新增）|5 项本机状态与宽度边界校验|

本目录另含验收脚本、日志、JUnit、截图和浏览器轨迹。原工作区已有的 `UploadForm.tsx`、`tsconfig.json` 修改没有纳入本次改动；其字节哈希与开始时一致。`.env` 同样保持一致，未公开密钥内容。

## 223 项回归

|检查|结果|证据|
|---|---|---|
|规定快速回归|**223 通过；失败 0、错误 0、跳过 0**；727 项未选中，20.98 秒|[JUnit](fast-223.xml)、[日志](fast-223.log)|
|偏好专项|**5 通过**|[JUnit](preferences.xml)、[日志](preferences.log)|
|前端生产构建|**通过**；包含类型与构建检查|[日志](frontend-build.log)|
|真实浏览器布局/交互验收|**13 通过；失败 0**；无页面脚本异常|[逐项结果](browser-sticky-review/acceptance.json)、[操作轨迹](browser-sticky-review/trace.zip)|

快速回归与专项分别报告，不把未选中的测试计为通过；本次没有运行完整 OCR/向量/真实模型层。最终测试检出目录中的这 8 个源码/测试文件与当前工作区逐字节一致，见 [manifest.json](manifest.json)。

## 逐项浏览器验收

测试使用本机已有 22 篇真实保存记录及其原始 PDF，其中扫描件 1 篇。源数据只读复制到仓库外的隔离运行库，没有上传扫描件到云端。问答面板使用真实原文片段及其坐标回放已有界面状态，**未调用模型生成新回答**；随后实际点击引用、请求原文证据、渲染真实 PDF、检查坐标。这里证明界面与定位交互，不代表新增问答正确率或 OCR 准确率评估。

|用户验收项|结果和实测|
|---|---|
|1440px 紧凑首屏|1440×900 完整显示 **7 条**；摘要预览 **400px**；无页面横向溢出|
|舒适模式|紧凑行高 88.75px，舒适行高约 122.64px；刷新后保留选择|
|长英文标题、摘要|真实标题 92 字符、摘要 1296 字符；完整预览内容可访问；无挤压成窄列或页面横向溢出|
|摘要收起|收起、恢复、跨刷新保存通过|
|最近阅读、待读|依据本机既有阅读记录；受控测试 22 篇中最近阅读 2、待读 20，涵盖默认第一页外的论文|
|管理操作|“更多”内原有编辑对话框打开/取消通过，未提交修改|
|原生 PDF 引用高亮|实际点击引用定位第 3 页保存坐标区域；原文位置与高亮吻合|
|扫描件引用高亮|实际点击引用定位第 2 页已保存 OCR 坐标区域；没有用新 OCR 或模拟原图替代|
|三栏拖动、窗口缩放|两处分栏拖动并刷新保存；1440→1280→1440；原生与扫描件覆盖层相对保存坐标最大偏差均 **<2 CSS 像素**|
|返回刚才位置|引用跳转后恢复此前页码及滚动位置，URL 页码也恢复|
|专注阅读、助手面板|收起目录和助手；退出后恢复助手；切换/隐藏时未发送问答输入保留|
|手机布局|390×844，原文可用宽度≥350px，无横向溢出；原文/助手切换、菜单、扫描件引用自动切回原文且 PDF 实际渲染通过|
|模块和异常|六大模块入口保持；浏览器 `pageerror` 为 0|

### 截图

- [紧凑论文库（1440px）](browser-sticky-review/library-1440-compact.png)
- [舒适模式](browser-sticky-review/library-comfortable.png)
- [长英文标题与宽摘要](browser-sticky-review/library-long-title.png)
- [原生 PDF 高亮](browser-sticky-review/native-highlight.png) / [1280px 缩放后](browser-sticky-review/native-1280-highlight.png)
- [扫描件高亮](browser-sticky-review/scan-highlight.png) / [1280px 缩放后](browser-sticky-review/scan-1280-highlight.png)
- [手机原文](browser-sticky-review/reader-mobile-source.png) / [手机助手](browser-sticky-review/reader-mobile-assistant.png) / [手机论文库](browser-sticky-review/library-mobile.png)

## 状态与功能边界

- “已做笔记”筛选标注“第二批开放”并禁用；右侧“证据笔记”只有预留面板，不创建笔记、不生成笔记数。当前没有笔记数据，不能提供真实可用的笔记筛选。
- “最近阅读 / 待读”属于本浏览器状态，兼容旧 `sg.reading.<论文ID>` 记录；记录不会同步到其他浏览器。没有历史时间戳的旧记录可识别为已读，无法还原真实阅读先后。
- “原文可定位·段落”只在定位获得实际坐标/文字结果时显示，不表示人工核对。人工核对单独显示“未记录”，本批没有新增或伪造人工审核记录。
- 保留现有处理中、部分成功、未识别等真实解析反馈；没有把低置信度、页级回退或未识别标为成功。两个页面的定位反馈使用同一位置层级，失败说明可展开。
- 保留扫描件/原生 PDF 共用的已有坐标换算与证据接口；保留原有融合权重计算、解释及诊断。`ResearchChat.tsx`、`RetrievalWorkspace.tsx`、后端和契约无修改；快速回归包含既有融合与证据相关测试。本轮没有重新实测云端 OCR 或真实 BGE 检索效果。
- 使用真实保存数据的只读隔离副本。`manifest.json` 验证 22 篇的 88 份 JSON 语义一致及 22 份 PDF 哈希一致；这是验收样本范围核验，**不是整个原 `data/` 目录的全量前后快照**。

## 环境与未通过过程保留

- Windows、已有 Python 虚拟环境、Next.js 15.5.28、已有 Playwright Chrome，未安装新依赖。
- Python 回归在仓库外隔离源码检出执行；临时 `data/regression` 在隔离检出内，不在原项目 `data/` 内。
- 初次前端导出放在 C 盘而依赖位于 D 盘，Next.js 开发入口解析失败；改为 D 盘隔离检出后正常，业务配置未修改。
- `browser-initial/`：初次验收对禁用 `<option>` 使用了不适合该场景的 `isDisabled()`，产生误判；确认 DOM 的 `disabled` 属性和值后，改为实际 DOM 断言。原失败证据保留，没有改动产品禁用逻辑来迎合测试。
- `browser-second/`：首次 13 项通过。之后将定位反馈移入固定工具条、加强手机实际渲染检查；**最终当前源码以 `browser-sticky-review/` 的 13 项通过为准**。
- `browser-final/`：尝试生产预览时 `npm run start` 被自动审批以 `blocked by policy` 拒绝，没有具体理由。随后浏览器连接被拒，结果为空；**该目录不是通过证据**。生产构建通过，但生产预览没有验证，未绕过拦截。本次全部页面验收来自已经完成的本机开发环境。

## 可复现入口

请在隔离源码检出内运行，避免把回归临时产物写进原项目 `data/`。这就是本次使用的方式；证据所用源文件哈希见 `manifest.json`。

```powershell
$evidence = 'D:\AI_Workspace\Tasks\scholar-graph\test-records\library-reader-refinement-20261211'
Set-Location 'C:\Users\1234\AppData\Local\Temp\scholar-graph-ui-refine-20261211-6wbfhzk8\checkout'
& backend/.venv/Scripts/python.exe tests/run_regression.py fast --no-key --junit "$evidence/fast-223.xml"
& backend/.venv/Scripts/python.exe -m pytest tests/test_reading_preferences.py -q --junitxml "$evidence/preferences.xml"
```

浏览器脚本：`verify_browser.cjs`，需要设置 `SG_UI_URL`（前端地址）、`SG_UI_RUNTIME_DIR`（隔离库）和 `SG_UI_RUN`（输出子目录）。`prepare_runtime.py` 接受 `--source` 与 `--runtime`，只读源目录并写独立运行库。`verify_delivery.py` 记录本次临时检出路径，复跑前需要对应当前检出与运行库调整常量；原始数据与运行库不随证据公开打包。

## GitHub 提交前复核（2026-12-11）

目标为公开仓库 `hoanhkhai1hk-wq/scholar-graph` 的 `main`，提交信息：**升级第一批：论文库与阅读器精修**。准备时本地和远端基线均为 `a39c2c84219e05751efae8a8a3fb1b76cf21d01a`。

- 仅暂存上表 8 个源码/测试文件及本证据目录；排除已有无关修改。未暂存 `.env`、`pdf/`、`data/`、后端、契约、问答和检索业务实现。
- 将本次暂存内容完整导出到仓库外独立目录后，重新运行规定回归：**223 通过、0 失败、0 错误、0 跳过**；727 项未选中，22.90 秒。证据：[JUnit](publish-fast-223.xml)、[完整日志](publish-fast-223.log)。新旧 JUnit 的 223 个测试标识逐项一致。
- 同一导出检出重新运行偏好专项：**5 通过、0 失败、0 错误、0 跳过**，1.23 秒。证据：[JUnit](publish-preferences.xml)、[日志](publish-preferences.log)。
- 8 个源文件与此前验收版本内容一致；暂存区与回归检出按 Git 文本换行规范核对。证据使用本目录 `.gitattributes` 保持日志、截图及轨迹原始字节，清单见 [publish-manifest.json](publish-manifest.json)。
- 4 份浏览器轨迹 ZIP 的 CRC 检查通过，展开后的 741 个条目也参与现有配置凭证值排查，没有匹配；完整检查口径见 [publish-preflight.json](publish-preflight.json)。这项检查不是网络渗透测试。
- 保留既有 `services/git-hooks/pre-commit`；提交从隔离导出检出运行，因此钩子的回归临时数据也写入隔离目录，没有写入原项目 `data/`。没有修改或跳过钩子。
- 原生/扫描件 UI 验收与生产预览边界保持原样：仍以 `browser-sticky-review/` 的 13 项通过为准，不把此前被策略拦截的生产预览写成已通过。
