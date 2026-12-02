# LIBERO 机器人操作策略评测起点校验系统

为两版操作策略准备可直接对照的评测回合，按任务和专家示教编号核对初始状态。输出可用回合、跳过回合及状态摘要，使后续评测可追溯到相同起点。

**[查看核心源码 · `libero_manifest.py`](libero_manifest.py)**

[test_portfolio.py](test_portfolio.py) · [initial_states.json](initial_states.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python libero_manifest.py initial_states.json initial_states.json --task "pick the black bowl" --trials 2
python -B -m unittest discover -s . -v
```

## 验证范围

用“拿起黑碗”的两个合成回合核对，第一回合可用，第二回合因专家示教失败被跳过。把第一回合向量中的 2 改为 3 后，报告定位到第一回合的起点差异。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 openvla-oft。[来源与对应版本](UPSTREAM.md)
