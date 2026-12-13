# 工作台架构升级验收

2026-12-13 在 Windows 本机对从 Git 暂存区导出的代码进行隔离验证，基线为 `555b690f`。导出内容包含本次升级的 9 个源码与测试文件。未加载项目私有配置、论文库或历史运行数据。

| 检查 | 结果 | 证据 |
| --- | --- | --- |
| 快速回归 | 223 项通过，0 失败、错误或跳过 | [JUnit](fast-223.xml) · [日志](fast-223.log) |
| 工作台及架构专项 | 112 项通过，0 失败、错误或跳过 | [JUnit](special-112.xml) · [日志](special-112.log) |
| 前端类型检查 | TypeScript 5.9.3 退出码 0 | [日志](typecheck.log) |
| 两个独立进程共用临时目录 | 活动任务未被误判，进程退出后识别中断，重试执行一次 | [观测记录](multi-worker.json) |

两份 JUnit 按测试类和用例名核对，共 335 个不同用例。快速回归日志中的 788 项由测试层筛选排除。公开版 JUnit 移除了本机名称。

## 覆盖范围

新增的 4 项并发测试覆盖会话并发追加与重复请求、双执行器竞争与取消重试、上传输入按文件名和内容摘要合并，以及进程异常退出后的任务恢复。其余专项覆盖工作台任务、会话、研究问答、公式、版式、研究分组与矩阵、证据笔记和导出。

双进程记录来自同日交接验证，已核对 9 个升级文件与本次提交内容一致。两个进程共享本机临时数据目录，第二个进程启动后观察到任务仍在运行。首个进程以退出码 77 模拟异常终止，第二个进程随后识别中断，显式重试后完成。该结果限于同机文件锁与 SQLite 环境。

前端新增问答选文搜索、分页和已选范围恢复。本次验证包含类型检查，未做浏览器交互验收、真实模型调用或云端部署。请求编号去重的验证范围为会话记录写入。

## 复核命令

在装有项目依赖的独立源码副本中执行。回归脚本会在副本内生成临时运行数据。

```sh
python tests/run_regression.py fast --no-key --junit ../fast-223.xml
python -m pytest -q -p no:cacheprovider tests/test_upgrade_coordination.py tests/test_workspace_tasks.py tests/test_workspace.py tests/test_workspace_research.py tests/test_workspace_formulas.py tests/test_workspace_layout.py tests/test_research_groups.py tests/test_evidence_notes.py --basetemp ../special-temp --junitxml=../special-112.xml
node frontend/node_modules/typescript/bin/tsc -p frontend/tsconfig.json --noEmit --incremental false --pretty false
```
