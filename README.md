# LIBERO 机器人操作策略评测起点校验系统

用同一句「拿起黑碗」比较两版策略时，碗的位置、机械臂初始姿态以及被跳过的示教都可能影响实验结果。OpenVLA-OFT 的 LIBERO 评测器会按语言任务和示教号恢复环境，再把指令、场景图像、腕部图像和机器人状态交给策略，按生成的动作序列推进仿真。这里的离线校验安排在加载模型之前，读取两份自定义初始状态 JSON，列出双方实际可以从同一起点执行的回合。

## 拿起黑碗的两个合成回合

给出任务 `pick the black bowl` 和回合数 2 后，程序在两份清单中查找键 `pick_the_black_bowl`，依次读取 `demo_0`、`demo_1`。样例中 `demo_0` 的专家示教成功，初始向量为 `[1, 2]`，输出 `eligible = ["demo_0"]`。双方的 `demo_1` 都标为示教失败，可以省略向量，输出 `skipped = ["demo_1"]`。两维向量仅供演示清单核对，策略在仿真中的成功率另由评测器产生。

对于成功示教，程序将有限数值归一为浮点数，逐项比较后计算 SHA-256 摘要，便于随评测记录保存。若候选侧把第二个数改成 3，比较会报出 `pick_the_black_bowl/demo_0`。缺少回合、两侧专家成功标记不同，或一个任务没有任何可用示教，都会终止校验，以免悄悄改变对照的回合范围。

## 在仓库根目录核对清单

以下命令使用 Python 3.11 或以上版本。第一次把同一份清单作为两侧输入，便于核对输出，后续三个测试包含向量被改动的情形。

```sh
cd project-extensions/spatial-instruction-place
python libero_manifest.py initial_states.json initial_states.json --task "pick the black bowl" --trials 2
python -B -m unittest discover -s . -v
```

结果仅为可用的 `demo_0` 生成摘要，其前八位是 `44c32c0b`。
