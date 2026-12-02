# LIBERO 机器人操作策略评测起点校验系统

为两版操作策略准备可直接对照的评测回合，按任务和专家示教编号核对初始状态。输出可用回合、跳过回合及状态摘要，使后续评测可追溯到相同起点。

## 系统源码

系统采用 [openvla-oft](https://github.com/moojink/openvla-oft/tree/e4287e94541f459edc4feabc4e181f537cd569a8) 的源码快照，点击下列目录或文件即可查看实现。

- [模型实现](prismatic)
- [微调入口](vla-scripts)
- [机器人任务评测](experiments)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `libero_manifest.py`](project-extensions/spatial-instruction-place/libero_manifest.py)**

[扩展说明、输入样例及运行步骤](project-extensions/spatial-instruction-place/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/spatial-instruction-place`。

