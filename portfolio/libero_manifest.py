"""Check that two OpenVLA-OFT LIBERO evaluations use identical initial states."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def _read_demo(manifest, task_key, episode):
    context = f"{task_key}/{episode}"
    try:
        demo = manifest[task_key][episode]
        success = demo["success"]
    except (KeyError, TypeError) as error:
        raise ValueError(f"missing expert status for {context}") from error
    if type(success) is not bool:
        raise ValueError(f"invalid expert status for {context}")
    if not success:
        return None
    state = demo.get("initial_state")
    if not isinstance(state, list) or not state:
        raise ValueError(f"missing initial state for {context}")
    try:
        valid = all(type(value) in (int, float) and math.isfinite(value) for value in state)
    except OverflowError:
        valid = False
    if not valid:
        raise ValueError(f"invalid initial state values for {context}")
    return [float(value) if value else 0.0 for value in state]


def compare_initial_states(baseline, candidate, task_descriptions, trials):
    if type(trials) is not int or trials < 1 or not task_descriptions:
        raise ValueError("at least one task and trial are required")
    report = []
    seen = set()
    for task in task_descriptions:
        key = task.replace(" ", "_")
        if key in seen:
            raise ValueError(f"duplicate task key {key}")
        seen.add(key)
        matched, skipped, hashes = [], [], {}
        for index in range(trials):
            episode = f"demo_{index}"
            before = _read_demo(baseline, key, episode)
            after = _read_demo(candidate, key, episode)
            if before != after:
                raise ValueError(f"initial state or expert status differs for {key}/{episode}")
            if before is None:
                skipped.append(episode)
            else:
                matched.append(episode)
                encoded = json.dumps(before, separators=(",", ":"), allow_nan=False).encode()
                hashes[episode] = hashlib.sha256(encoded).hexdigest()
        if not matched:
            raise ValueError(f"no eligible expert demonstrations for {key}")
        report.append({"task": task, "eligible": matched, "skipped": skipped,
                       "initial_state_sha256": hashes})
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--task", action="append", required=True)
    parser.add_argument("--trials", type=int, required=True)
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    candidate = json.loads(args.candidate.read_text(encoding="utf-8"))
    print(json.dumps(compare_initial_states(baseline, candidate, args.task, args.trials), indent=2))


if __name__ == "__main__":
    main()
