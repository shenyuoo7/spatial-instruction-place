# LIBERO 机器人操作策略评测起点校验系统

为两版操作策略准备可直接对照的评测回合，按任务和专家示教编号核对初始状态。输出可用回合、跳过回合及状态摘要，使后续评测可追溯到相同起点。

## 核对两次评测的起始状态

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/spatial-instruction-place
python libero_manifest.py initial_states.json initial_states.json --task "pick the black bowl" --trials 2
python -B -m unittest discover -s . -v
```

用“拿起黑碗”的两个合成回合核对，第一回合可用，第二回合因专家示教失败被跳过。把第一回合向量中的 2 改为 3 后，报告定位到第一回合的起点差异。

## 实现与文档

- [查看核心源码 · libero_manifest.py](project-extensions/spatial-instruction-place/libero_manifest.py)
- [模型实现](prismatic) · [微调入口](vla-scripts) · [机器人任务评测](experiments)
- [接口、输入格式与示例](project-extensions/spatial-instruction-place/IMPLEMENTATION.md)

## 开源组件与许可

OpenVLA-OFT 提供操作策略与 LIBERO 评测代码。 [OpenVLA-OFT 固定版本](https://github.com/moojink/openvla-oft/tree/e4287e94541f459edc4feabc4e181f537cd569a8) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
