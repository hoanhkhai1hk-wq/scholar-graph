# 技术文档构建与核对

源码为technical-document.md；唯一允许入库的PDF为technical-document.pdf。2026-12-11材料版本以[版本能力表](version-capabilities.md)为准。技术文档构建不是重新运行全部业务验收。

先安装后端及前端锁定依赖（README），文档额外依赖：

```powershell
backend/.venv/Scripts/python.exe -m pip install -r docs/requirements.txt
$env:SG_DOC_BUILD_DIR = Join-Path $env:TEMP 'scholar-materials-build'
node scripts/build_technical_document.cjs
backend/.venv/Scripts/python.exe test-records/version-material-alignment-20261211/verify_materials.py --build-dir $env:SG_DOC_BUILD_DIR
```

Chromium使用本机Chrome；非默认安装可设置SG_CHROME_PATH。Python可用SG_DOC_PYTHON指定；默认使用项目backend/.venv。Linux需安装可用的中文字体及Chrome，再设置相同变量。构建只读本地图片，不加载境外字体或网络脚本。

原 `sync_submission_metrics.py` 和 `check_technical_document.py` 固定于2026-10-30历史批次，包含32/40及“待实际部署填写”等旧断言，本轮不修改它们，也不再用它们覆盖当前材料。新验证脚本复用旧20项证据提取逻辑，但将M16来源显式升级为 `item04-recovery-20261209/recovery-audit.json`，核对当前登记、Markdown和PDF；其余19项数字及历史批次保持原值。历史200项快速层不冒充当前223项。

检查包括：PDF页数≤30、20项实测值与JSON登记和正文/PDF一致、五版提交与对应证据、40/40审计、P1-3边界、版本接口源码链及原始响应。全部页渲染到仓库外 `SG_DOC_BUILD_DIR/technical-pages` 并生成联系表；必须查看渲染图检查孤行、断表、截图和文字。坐标检查不能代替视觉检查。223项回归在仓库外隔离检出执行，本机结果单独保存，不写原项目data/。

发布前运行scripts/audit_submission.py扫描当前跟踪文件及全部可达Git历史的Key格式与本地真实Key；只输出命中数量和位置，不输出候选值。本地被忽略的.env、data/和pdf/不作为公开内容；只读配置值用于查泄露，不能把它们打包进证据。
