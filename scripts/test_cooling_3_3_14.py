#!/usr/bin/env python3
"""Replay a rendered AI grid and short bursts through the shipping controller."""
import json
from pathlib import Path
import subprocess
import tempfile

from test_cooling_3_3_12 import APP, ai, curve_shell, replay, runtime
from ai_cooling_legacy import _build_applied_grid


def grid_response(text, target, points):
    # Use the real renderer and both sets of cached arrays. Measure the same
    # grid with and without Balanced, and force a reload for a different target.
    start = text.index("\napply_ai_grid_profile_arrays() {") + 1
    render = text[start:text.index("\n}", start) + 2]
    shell = curve_shell(text).replace("apply_ai_grid_profile_arrays() { return 1; }", render)
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        profile = root / "grid.json"
        original = json.dumps({"active": True, "target_temp_c": target, "points_c": points})
        profile.write_text(original)
        script = root / "ai_cooling_legacy.py"
        script.write_bytes((APP / script.name).read_bytes())
        script.chmod(0o700)
        shell += """
AI_GRID_PROFILE_FILE=./grid.json
AI_COOLING_SCRIPT=./ai_cooling_legacy.py
CUSTOM_TARGET_C=$1
generate_custom_arrays
test "$CUSTOM_AI_GRID_TARGET_MILLI" = "$2"
echo "${CUSTOM_T[*]}"
saved="$(declare -p CUSTOM_T CUSTOM_PWM CUSTOM_H)"
for style in quiet balanced; do
  COOLING_AUTO_STYLE=$style
  for ((t=$2-500; t<=$2+3500; t+=25)); do
    adaptive_pwm_curve_state_for_temp "$t" 100
  done
done
test "$(declare -p CUSTOM_T CUSTOM_PWM CUSTOM_H)" = "$saved"
for mode in manual hybrid; do
  COOLING_CONTROL_MODE=$mode
  adaptive_pwm_curve_state_for_temp "$(($2 + 1000))" 100
done
COOLING_CONTROL_MODE=automatic
CUSTOM_TARGET_C=55
generate_custom_arrays
test "$CUSTOM_AI_GRID_TARGET_MILLI" = 0
"""
        lines = subprocess.check_output(
            ["bash", "-c", shell, "test", str(target), str(round(target * 1000))],
            text=True, cwd=root, timeout=30
        ).splitlines()
        assert profile.read_text() == original
    assert list(map(int, lines[0].split())) == [round(t * 1000) for t in points]
    values = list(map(int, lines[1:]))
    offsets = range(-500, 3501, 25)
    n = len(offsets)
    assert len(values) == 2 * n + 2
    before, after = values[:n], values[n:2*n]
    assert values[-2:] == [before[offsets.index(1000)]] * 2
    assert after == sorted(after)
    for offset, old, new in zip(offsets, before, after):
        assert 0 <= new - old <= 2
        if offset <= 0 or offset >= 3000:
            assert new == old
        if 500 <= offset <= 2000:
            assert new == old + 2
    return dict(zip(offsets, after))


def test_grids():
    text = runtime(APP)
    # The target can appear anywhere in a redistributed grid, or between nodes.
    points = [44, 46, 47, 47.5, 48.75, 49, 49.25, 49.5, 49.75, 50, 51, 52, 53, 55, 59]
    curve = grid_response(text, 49, points)
    assert [curve[d] for d in (0, 500, 1000, 1500, 2000, 3000)] == [43, 48, 51, 53, 55, 58]
    for target, step, low in ((50, 0.25, 49), (50.5, 0.5, 49), (48.2, 0.75, 46.5)):
        grid, _ = _build_applied_grid(target, {"suggested_points_c": [low + step*i for i in range(9)]})
        grid_response(text, target, grid)


def test_short_response():
    burst = [52000, 52300, 52500, 52800, 52400, 52000, 51800]
    for load, bucket in ((40, "medium"), (80, "high")):
        rows, model = replay(burst, load=load)
        assert [i for i, r in enumerate(rows) if r["short_response_learned"]] == [2]
        assert f"+burst[{bucket}]" in rows[2]["transfer_source"]
        assert rows[2]["transient_samples"] == rows[3]["transient_samples"] == 1
        assert rows[6]["transient_samples"] == 2
        assert [r["observations_total"] for r in rows] == [1, 1, 1, 2, 2, 2, 3]
        assert model["bins"]["49.0|" + bucket]["qualified_n"] == 0
        assert all(r["direct_confidence_percent"] == 0 for r in rows)
    for changes in (dict(load=14), dict(control="hybrid"), dict(safety=True)):
        rows, _ = replay(burst[:3], **changes)
        assert not any(r["short_response_learned"] for r in rows)
    for trace in ([52000] * 3, [52000, 53600, 55000], [52000, 53800, 52400],
                  [52000, 52100], [52000, 57000, 52300]):
        rows, _ = replay(trace)
        assert not any(r["short_response_learned"] for r in rows)
    rows, _ = replay(burst[:3])
    def accepted(interrupt=None, end=None, times=(0, 10, 20)):
        state = {}
        for sec, row, patch in zip(times, rows, ({}, interrupt or {}, end or {})):
            result = ai.layer._short_response(state, {**row, **patch}, 1780000000 + sec)
        return result
    assert accepted()
    for change in (dict(target_temp_c=48), dict(control_mode="manual"), dict(mode="assist"),
                   dict(controller_action="safety_max"), dict(workload_bucket="low"),
                   dict(pwm_in_operating_range=False), dict(current_pwm_percent=90),
                   dict(cpu_load_smoothed_percent=65), dict(private_sample_epoch=None)):
        assert not accepted(change), change
    assert not accepted(times=(0, 1, 20))
    assert not accepted(end=dict(private_sample_epoch=1780000000))
    assert not accepted(end=dict(training_sample_due=True))
    assert not accepted(end=dict(qualified_sample=True))


if __name__ == "__main__":
    test_grids()
    test_short_response()
    print("SBC5 3.3.14 AI grid, burst learning and isolation PASS")
