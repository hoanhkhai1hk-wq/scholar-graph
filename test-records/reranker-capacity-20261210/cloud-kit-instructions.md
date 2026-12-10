# 临时云端评估包（尚未在云端执行）
先执行 cloud-readonly-probe.sh，确认资源、Python 和模型缓存；不下载、不安装、不改服务或文档。
此包不含模型权重。已确认现有 /opt/vector-venv/bin/python 与模型目录后，临时目录内执行：

    bash run-cloud-evaluation.sh /app/data/module-four-models/bge-reranker-large

模型路径以实际探针为准。脚本借用现有镜像，创建离线、只读挂载原卷的临时评估容器，无端口和重启策略。
最多2CPU，内存预算=min(3072MiB, MemAvailable-768MiB)，禁用交换；原前后端容器不停止、不重建。
输出保存在 /tmp/sg-reranker-evaluation.*，结束仅移除本次临时容器。
退出非零需区分运行时/权重/权限错误和OOM；只把OOMKilled或cgroup OOM计数作为内存预算失败证据。
该预算下失败不等于任何独占4G实现都不可能。本次业务代码没有采用新的Top-N或token配置。
