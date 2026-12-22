#!/usr/bin/env python3
"""Exercise the built controller and the actual v5.2 evaluator without hardware."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps/sbc5_control_center"
sys.path.insert(0, str(APP))
import ai_cooling_v5_2 as ai


def runtime(app):
    text = (app / "run_legacy.sh").read_text()
    with tempfile.TemporaryDirectory() as work:
        script = Path(work) / "run_legacy.sh"
        script.write_text(text)
        patches = re.findall(r"python3 /(patch_\w+\.py) /run_legacy.sh", (app / "Dockerfile").read_text())
        assert len(patches) == 5
        for filename in patches:
            subprocess.run([sys.executable, str(app / filename), str(script)], check=True,
                           stdout=subprocess.DEVNULL)
        subprocess.run(["bash", "-n", str(script)], check=True)
        return script.read_text()


def curve_shell(text):
    def function(name):
        start = text.index("\n" + name + "() {") + 1
        return text[start:text.index("\n}", start) + 2]
    return "\n".join([function("generate_custom_arrays"), function("adaptive_pwm_curve_state_for_temp"), """
set -eu
CUSTOM_CURVE_INDEX=1
CUSTOM_RESPONSE_MODE=precise
CUSTOM_MIN_PWM_PCT=20
CUSTOM_TARGET_PWM_PCT=43
CUSTOM_MAX_PWM_PCT=100
CUSTOM_HYST_DENSE_C=0.75
CUSTOM_HYST_OUTER_C=1
CUSTOM_TARGET_C=49
COOLING_CONTROL_MODE=automatic
COOLING_AUTO_STYLE=balanced
AI_GRID_PROFILE_FILE=""
apply_ai_grid_profile_arrays() { return 1; }
generate_custom_arrays
"""])


def test_curve():
    text = runtime(APP)
    # Use the generated 15-point curve and the same interpolation as the image.
    shell = curve_shell(text) + """
for scenario in stock balanced manual hybrid quiet performance grid sparse; do
  COOLING_CONTROL_MODE=automatic
  COOLING_AUTO_STYLE=balanced
  AI_GRID_PROFILE_FILE=""
  max=100
  case $scenario in
    stock) COOLING_AUTO_STYLE=reference ;;
    manual|hybrid) COOLING_CONTROL_MODE=$scenario ;;
    quiet|performance) COOLING_AUTO_STYLE=$scenario ;;
    grid) AI_GRID_PROFILE_FILE=./Dockerfile ;;
    sparse) max=99 ;;
  esac
  for ((t=48000; t<=53000; t+=50)); do
    adaptive_pwm_curve_state_for_temp "$t" "$max"
  done
done
"""
    raw = subprocess.check_output(["bash", "-c", shell], cwd=APP, text=True, timeout=30)
    values = list(map(int, raw.split()))
    curves = [values[i:i+101] for i in range(0, len(values), 101)]
    assert len(curves) == 8
    stock, balanced = curves[:2]
    assert all(c == stock for c in curves[2:])
    assert balanced == sorted(balanced)
    for t, before, after in zip(range(48000, 53001, 50), stock, balanced):
        assert 0 <= after - before <= 2, (t, before, after)
        if t <= 49000 or t >= 52000:
            assert after == before
        if 49500 <= t <= 51000:
            assert after == before + 2
    assert 'action="safety_max"' in text and 'emergency_temperature_handoff' in text


def replay(temps, *, control="automatic", gap=0, load=40, pwm_jump=False, safety=False):
    results = []
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        model, status, telemetry = (folder / f"{name}.json" for name in ("model", "status", "telemetry"))
        for i, temp in enumerate(temps):
            now = 1780000000 + 10 * i + (gap if i >= 3 else 0)
            telemetry.write_text(json.dumps({"schema": 1, "sample_epoch": now,
                "cpu_core_usage_percent": [load] * 4, "load_1m": 0.6, "cpu_core_count": 4}))
            telemetry.chmod(0o600)
            action = "safety_max" if safety and i == 2 else "hold"
            args = ["ai_cooling_v5_2.py", "step", "--model", str(model), "--status", str(status),
                    "--telemetry", str(telemetry), "--require-private-telemetry", "--mode", "learning",
                    "--control-mode", control, "--controller-action", action, "--target", "49.0",
                    "--temp-milli", str(temp), "--pwm", "80" if pwm_jump and i == 4 else "66",
                    "--baseline", "66", "--min-safe", "20", "--maximum", "100", "--assist-limit", "5",
                    "--deadband", "0.75", "--min-samples", "30", "--grid-profile", str(folder / "grid.json")]
            out = io.StringIO()
            with patch.object(sys, "argv", args), patch("time.time", return_value=now), redirect_stdout(out):
                assert ai.main() == 0
            info = json.loads(status.read_text())
            fields = out.getvalue().strip().split("\t")
            assert len(fields) == 44 and fields[20] == info["transfer_source"]
            assert fields[0] == "66"
            results.append(info)
        return results, json.loads(model.read_text())


def test_medium():
    plateau = [53900] + [50300] * 6
    rows, model = replay(plateau)
    assert [i for i, row in enumerate(rows) if row["qualified_sample"]] == [6]
    assert rows[-1]["qualification_window_source"] == "settled_medium"
    assert "+settled[medium]" in rows[-1]["transfer_source"]
    assert rows[-1]["temperature_window_points"] == 7
    assert rows[-1]["qualification_window_mean_c"] == 50.3
    assert rows[-1]["observations_total"] == 3
    assert model["bins"]["49.0|medium"]["last_qualified_weight"] == 0.45
    assert model["bins"]["49.0|medium"]["ema_pwm"] == 66.65
    interrupted, _ = replay(plateau, pwm_jump=True)
    assert interrupted[3]["qualification_window_source"] == "settled_medium"
    assert interrupted[4]["stable_seconds"] == 0
    assert not any(r["qualified_sample"] for r in interrupted)
    assert all(r["qualification_window_source"] == "full" for r in interrupted[4:])
    for changes in (dict(gap=8), dict(control="hybrid"), dict(load=14), dict(load=78),
                    dict(safety=True)):
        rows, _ = replay(plateau, **changes)
        assert not any("+settled[medium]" in r["transfer_source"] for r in rows), changes
    for trace in ([53900, 50200], [53900] * 7, [53900, 50300, 53600] + [50300] * 4,
                  [53900, 49500, 49800, 50100, 50400, 50700, 51000]):
        rows, _ = replay(trace)
        assert not any(r["qualified_sample"] for r in rows)
    normal, _ = replay([50100] * 7)
    assert normal[-1]["qualified_sample"] and normal[-1]["qualification_window_source"] == "full"


if __name__ == "__main__":
    test_curve()
    test_medium()
    print("Balanced response, thermal protections and settled medium training PASS")
