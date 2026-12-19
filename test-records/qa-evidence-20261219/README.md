# 研究问答与跨篇引用核查

2026-12-19 在本机以 `00174825` 为基线验收，未部署云端。将 Git 暂存区导出的 4 个源码文件和 1 个新增测试文件只读挂载到原发布镜像，关闭容器网络，逐组复测。Windows 直接运行 pytest 曾停在首个接口用例，下表采用 Docker 结果。

| 用例组 | 初次验收 | 发布前复测 |
| --- | --- | --- |
| 快速回归 | [223/223](results/fast.xml) | [223/223](publish/fast.xml) |
| 工作台专项 | [112/112](results/special.xml) | [112/112](publish/special.xml) |
| 问答易用性与引用覆盖 | [26/26](results/coverage.xml) | [26/26](publish/coverage.xml) |

按测试类和用例名逐项比对，两轮的 361 个不同用例一致，失败、错误和跳过均为 0。问答组含 13 项新增测试。公开的 JUnit 仅移除容器主机名。TypeScript 5.9.3 使用暂存版配置对 94 个受版本管理的前端 TypeScript 文件检查，未发现类型错误。

## 问答证据

- [同一输入的前后对照](before-after.json)中，论文 A 报告 18 分，论文 B 报告 25 分。旧版为只引 A 却声称 25 分的段落自动追加 B 的引文。新版拒绝该段，要求在本段明确提供数值来源。预设提问“这几篇论文各自研究什么？”现能触发摘要检索。
- [新增测试](../../tests/test_research_coverage.py)用固定模型输出检查按篇补检、补检超时保留已有证据、数值核对及整组比较保护。对明确要求比较全部选文的问题，若引用不足则保留可查原文，撤下不完整的综合结论。
- 引用覆盖只统计来源。整体比较范围通过问句规则识别，无法覆盖所有表达。未评估真实模型独立准确率。

## 前端核查

使用本地 React 组件与合成数据。Chrome 在 [1440 像素桌面](browser/desktop.png) 和 [390 像素手机](browser/mobile.png) 上的文档宽度均与视口一致。[初始状态](browser/start.yml)、[展开覆盖](browser/coverage.yml)、[展开引用](browser/expanded.yml) 记录了实际界面。链接保留了论文、页码和段落编号，目标为 `/read/paper-a?page=2&chunk=p2-c4`。此次未打开真实 PDF 验证高亮。独立预览缺少站点图标，产生一次 favicon 404。

在已安装前端依赖的仓库根目录运行 `node test-records/qa-evidence-20261219/browser/render.cjs` 可生成预览，并校验旧回答兼容性和增长率公式。生成的 HTML 为本地预览产物，不随本次提交分发。
