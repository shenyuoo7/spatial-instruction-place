# libero_manifest

Run from the repo root.

```bash
python portfolio/libero_manifest.py portfolio/initial_states.json portfolio/initial_states.json --task "pick the black bowl" --trials 2
python -B -m unittest discover -s portfolio -v
```

`run_libero_eval.py` looks up `task_description.replace(" ", "_")`, `demo_N`, `success` and `initial_state` when using a custom `--initial_states_path`. Run this preflight against the files you pass to the two evaluator invocations and give it the exact task descriptions and matching trial count. The included task string and the short state vectors are synthetic. The evaluator and the model are not needed to run the preflight.

Upstream contract reference: [experiments/robot/libero/run_libero_eval.py，load_initial_states 与 run_task](https://github.com/moojink/openvla-oft/tree/e4287e94541f459edc4feabc4e181f537cd569a8).
