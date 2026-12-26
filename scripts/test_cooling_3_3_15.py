#!/usr/bin/env python3
"""Exercise the image's actual Bash controller and AI without fan writes."""
import subprocess

from test_cooling_3_3_12 import APP, replay, runtime
from ai_cooling_legacy import _medium_plateau


def test_medium_plateau():
    rows, model = replay([50300] * 4)
    assert [row["observations_total"] for row in rows] == [1, 1, 1, 2]
    assert [row["qualified_sample"] for row in rows] == [False, False, False, True]
    first = rows[-1]
    assert first["qualification_window_source"] == "medium_plateau"
    assert "+plateau[medium]" in first["transfer_source"]
    assert first["qualification_tier"] == "quasi_steady" and not first["short_response_learned"]
    assert model["bins"]["49.0|medium"]["last_qualified_weight"] == 0.45
    assert model["bins"]["49.0|medium"]["ema_pwm"] == 66.65
    rows, _ = replay([49000] * 7)
    assert [row["stable_seconds"] for row in rows[3:]] == [30, 40, 50, 60]
    assert [i for i, row in enumerate(rows) if row["qualified_sample"]] == [3, 6]
    assert rows[3]["qualification_tier"] == "quasi_steady"
    assert rows[6]["qualification_tier"] == "gold"
    for changes in (dict(gap=8), dict(safety=True), dict(control="hybrid"),
                    dict(load=14), dict(load=80)):
        rows, _ = replay([50300] * 4, **changes)
        assert not any(row["qualified_sample"] for row in rows), changes
    for temps in ([52350] * 4, [49500, 49700, 49900, 50100], [50300, 49000, 50300, 50300]):
        rows, _ = replay(temps)
        assert not any(row["qualified_sample"] for row in rows), temps

    # Private telemetry can be reused briefly. Missing, stale, future or
    # regressing timestamps and changes of target or load break continuity.
    for disruption in (None, dict(context="50.0|assist"), dict(sample_epoch=None),
                       dict(sample_epoch=990), dict(sample_epoch=1021), dict(sample_epoch=1009),
                       dict(raw_load=47), dict(raw_load=23), dict(error=2.1), dict(pwm=70)):
        model = {}
        for now in range(1000, 1031, 10):
            fields = dict(context="49.0|assist", sample_epoch=now, raw_load=40, error=1.3, pwm=66)
            if now == 1020 and disruption:
                fields.update(disruption)
            duration = _medium_plateau(model, now=now, **fields)
        assert duration == (0 if disruption else 30), disruption


def test_balanced_support():
    text = runtime(APP)
    start = text.index("    # 3.3.4 Steady-State Bias Compensation")
    end = text.index('    desired="$target_state"', start)
    block = text[start:end].replace('steady_now="$SECONDS"', 'steady_now="$test_now"')
    init = "\n".join(line.strip().removeprefix("local ") for line in text.splitlines()
                     if line.strip().startswith(("local shadow_history=", "local steady_bias=",
                                                 "local balanced_since=")))
    shell = init + """
log() { :; }
ADAPTIVE_PWM_INTERVAL_SECONDS=10
adaptive_trim_limit=12; adaptive_trim=12
target_milli=49000; temp_milli=50500; error=1500
thermal_signal_quality=good; thermal_trend_fused_milli=0
COOLING_CONTROL_MODE=automatic; COOLING_AUTO_STYLE=balanced
CUSTOM_CURVE_INDEX=1; CUSTOM_RESPONSE_MODE=precise; CUSTOM_TARGET_PWM_PCT=43
action=hold; reentry_cycle=false; max_state=100; min_run_floor=20; curve_state=53
tick() {
    test_now=$1
""" + block + """
    echo "$balanced_lift $target_state $adaptive_trim $curve_state $shadow_sat_seconds"
}
"""
    def run(commands):
        result = subprocess.check_output(["bash", "-u", "-s"], input=shell + commands,
                                         text=True, timeout=5)
        return [tuple(map(int, row.split())) for row in result.splitlines()]

    warm = "for ((i=0;i<=200;i+=10)); do tick $i; done\n"
    rows = run(warm + "tick 240")
    assert all(r[:4] == (0, 65, 12, 53) for r in rows[:19]), rows
    assert all(r[:4] == (1, 66, 12, 53) for r in rows[19:21]), rows
    assert rows[-1] == (0, 65, 12, 53, 0)
    for change in ("error=0", "error=3000", "thermal_signal_quality=transient",
                   "thermal_trend_fused_milli=-401", "temp_milli=49200", "reentry_cycle=true",
                   "COOLING_CONTROL_MODE=hybrid", "COOLING_AUTO_STYLE=quiet", "max_state=99",
                   "CUSTOM_TARGET_PWM_PCT=42", "CUSTOM_RESPONSE_MODE=normal", "target_milli=48500"):
        assert run(warm + change + "; tick 210")[-1][0] == 0, change
    assert run(warm + "action=safety_max; tick 210")[-1][:2] == (0, 100)
    rows = run(warm + "adaptive_trim=11; for ((i=210;i<=360;i+=10)); do tick $i; done")
    assert rows[-3] == (1, 65, 11, 53, 50)
    assert rows[-2] == (0, 64, 11, 53, 40)
    rows = run("adaptive_trim=10; " + warm + """
adaptive_trim=12
for ((i=210;i<=300;i+=10)); do tick $i; done
""")
    assert rows[-2] == (0, 65, 12, 53, 80)
    assert rows[-1] == (1, 66, 12, 53, 90)


if __name__ == "__main__":
    test_medium_plateau()
    test_balanced_support()
    print("Balanced baseline bounds, medium-load timing and isolation PASS")
