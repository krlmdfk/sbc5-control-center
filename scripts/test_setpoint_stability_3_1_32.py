#!/usr/bin/env python3
"""Regression tests for SBC5 3.1.32 Setpoint Stability."""
from __future__ import annotations

import importlib.util
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps" / "sbc5_control_center"


def load_patch(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


p29 = load_patch(APP / "patch_thermal_stability_3_1_29.py", "p29")
p31 = load_patch(APP / "patch_adaptive_trim_3_1_31.py", "p31")
p32 = load_patch(APP / "patch_setpoint_stability_3_1_32.py", "p32")

raw = (APP / "run_legacy.sh").read_text(encoding="utf-8")
patched = p32.patch(p31.patch(p29.patch(raw)))

assert '[ "$error" -le 300 ]' in patched
assert 'action="deadband_trim_recovery_soft"' in patched
assert 'adaptive_trim=$((adaptive_trim - 1))' in patched
assert 'reversal_guard_cycles=2' in patched
assert 'reversal_guard_step=1' in patched
assert 'action="${action}_reversal_guard"' in patched
assert '[ "$error" -gt -2000 ]' in patched
assert '[ "$error" -lt 2000 ]' in patched
assert 'requested_before_actuator="$desired"' in patched
assert 'physical=${current}->${actual_after}/${max_state}' in patched
assert 'request=${requested_before_actuator}% applied=${desired}%' in patched
assert 'hot_forecast_confirmation_rejected' in patched
assert 'cool_forecast_confirmation_rejected' in patched
assert 'controller ${current}->${desired}/${max_state}' not in patched
assert 'ACTIVE_MAX_DELTA_PP = 2' in (APP / "thermal_active_policy.py").read_text(encoding="utf-8")
assert 'PROBATION_MAX_DELTA_PP = 1' in (APP / "thermal_active_policy.py").read_text(encoding="utf-8")

# 3.3.3: execute the actual patched deadband decision in isolation.
start = patched.index('      # 3.1.32 Setpoint Stability:')
end = patched.index('    # Final invariant:', start)
block = patched[start:end]
def deadband_case(error, raw_error, trend, quality, trim=6):
    setup = f"""
target_milli=49000
temp_milli={49000 + raw_error}
error={error}
thermal_trend_fused_milli={trend}
thermal_direction=neutral
thermal_signal_quality={quality}
adaptive_trim={trim}
trim_sign_threshold=300
trim_sign_decay_step=1
trim_decay_interval_cycles=1
deadband_count=1
"""
    script = setup + "\nif true; then\n" + block + '\nprintf "%s:%s" "$action" "$adaptive_trim"'
    return subprocess.check_output(["bash", "-c", script], text=True)

assert deadband_case(600, 600, 0, "good") == "deadband_trim_hold_warm:6"
assert deadband_case(600, 600, -350, "good") == "deadband_trim_recovery_soft:5"
assert deadband_case(200, 200, 0, "good") == "deadband_trim_recovery_fast:4"
assert deadband_case(600, 100, 0, "good") == "deadband_trim_leak_down:5"
assert deadband_case(600, 600, 0, "transient") == "deadband_trim_leak_down:5"

# 3.3.4: exercise the actual built bias block with a deterministic clock.
bias_start = patched.index("    # 3.3.4 Steady-State Bias Compensation")
bias_end = patched.index('    if [ "$action" = "safety_max" ]; then', bias_start)
bias_block = patched[bias_start:bias_end].replace('steady_now="$SECONDS"', 'steady_now="$test_now"')
shadow_init = next(line.strip().removeprefix("local ") for line in patched.splitlines()
                   if line.strip().startswith('local shadow_history='))
setup = shadow_init + "\n" + """
steady_bias=0; steady_since=-1; steady_last_step=-1; steady_last_tick=-1
steady_log_tick=-1
log() { printf '%s\n' "$*" >&2; }
ADAPTIVE_PWM_INTERVAL_SECONDS=10
target_milli=49000
adaptive_trim_limit=12
"""
cases = []
def bias_tick(now, error=900, raw_error=900, trend=0, quality="good",
              trim=0, mode="automatic", reentry="false", action="curve_hold"):
    cases.append(
        f'test_now={now}; error={error}; temp_milli={49000+raw_error}; '
        f'thermal_trend_fused_milli={trend}; thermal_signal_quality={quality}; '
        f'adaptive_trim={trim}; COOLING_CONTROL_MODE={mode}; '
        f'reentry_cycle={reentry}; action={action}\n'
        + bias_block + '\nprintf "%s:%s\\n" "$steady_bias" "$effective_trim"\n'
    )

for now in range(0, 301, 10):
    bias_tick(now)
bias_tick(310, trim=12)  # floor cannot add to saturated normal trim
bias_tick(320, trim=2)   # floor may preserve useful warm-side correction
bias_tick(330, error=500, raw_error=500, trend=-400)
bias_tick(340, error=500, raw_error=500, trend=-400)
bias_tick(350, error=500, raw_error=500, trend=-400)
bias_tick(360, error=0, raw_error=0)
bias_tick(400)  # clock gap must invalidate prior evidence
bias_tick(410, mode="hybrid")
bias_tick(420, quality="transient")
bias_tick(430, action="safety_max", trim=12)
bias_tick(440, reentry="true")
bias_run = subprocess.run(
    ["bash", "-u", "-s"], input=setup + "\n".join(cases), text=True,
    capture_output=True, check=True, timeout=10
)
bias_results = bias_run.stdout.splitlines()
diagnostics = bias_run.stderr.splitlines()
assert len(diagnostics) == 8, diagnostics
assert "floor=0pp base=0pp effective=0pp qualified=0s reason=qualifying" in diagnostics[0]
assert "floor=1pp base=0pp effective=1pp qualified=120s reason=qualified" in diagnostics[2]
assert "floor=4pp base=0pp effective=4pp qualified=300s reason=ceiling" in diagnostics[5]
assert "reason=at_or_below_target" in diagnostics[6]
assert "reason=quality" in diagnostics[7]
assert "v2_blocker=window" in diagnostics[0]
assert "v2_blocker=ready" in diagnostics[5]
assert "v2_blocker=context" in diagnostics[7] or "v2_blocker=window" in diagnostics[7]
assert bias_results[:12] == ["0:0"] * 12
assert bias_results[12] == "1:1"
assert bias_results[18] == "2:2"
assert bias_results[24] == "3:3"
assert bias_results[30] == "4:4"
assert bias_results[31:] == [
    "4:12", "4:4", "3:0", "3:0", "3:0", "0:0",
    "0:0", "0:0", "0:0", "0:12", "0:0",
], bias_results[31:]
assert 'target_state=$((curve_state + effective_trim))' in patched
assert 'steady_bias=0; steady_since=-1; steady_last_step=-1; steady_last_tick=-1' in patched

# 3.3.6: shadow qualification uses elapsed time, not the number of records.
shadow_start_idx = patched.index("    # 3.3.6: shadow-only")
shadow_end_idx = patched.index("    # 3.3.5: observe qualification", shadow_start_idx)
shadow_block = patched[shadow_start_idx:shadow_end_idx]
def shadow_replay(samples, *, saturation=False, candidate=False):
    script = [shadow_init, "ADAPTIVE_PWM_INTERVAL_SECONDS=10",
              "adaptive_trim_limit=12", "desired=57", "adaptive_trim=2"]
    for now, good, target, trim, mode, action, reentry in samples:
        script.extend([
            f"steady_now={now}; target_milli={target}; temp_milli={target+900}; error=900",
            f'thermal_signal_quality={"good" if good else "transient"}; thermal_trend_fused_milli=350',
            f'effective_trim={trim}; COOLING_CONTROL_MODE={mode}; action={action}; reentry_cycle={reentry}',
            f"adaptive_trim={trim}" if saturation else "adaptive_trim=2",
            shadow_block,
            'printf "%s:%s:%s:%s:%s:%s:%s:%s\n" "$shadow_window" "$shadow_good" "$shadow_ready" "$shadow_masked" "$effective_trim" "$desired" "$adaptive_trim" "$action"'
        ])
    if candidate:
        script = [line.replace('"$shadow_ready"', '"$shadow_candidate_ready"') if line.startswith("printf") else line for line in script]
    if saturation:
        script = [line.replace('"$shadow_window" "$shadow_good"', '"$shadow_sat" "$shadow_sat_seconds"') if line.startswith("printf") else line for line in script]
    result = subprocess.run(["bash", "-u", "-s"], input="\n".join(script),
                            text=True, capture_output=True, check=True, timeout=10)
    return result.stdout.splitlines()

def point(t, good=True, target=49000, trim=2, mode="automatic",
          action="normal", reentry="false"):
    return (t, good, target, trim, mode, action, reentry)

# 130/180 seconds meet requirements, including the current observation.
samples = [point(t, good=not (50 <= t < 100)) for t in range(0,181,10)]
out = shadow_replay(samples + [point(190, trim=12), point(200, good=False),
                              point(240), point(250, target=50000),
                              point(260, mode="manual"), point(270),
                              point(280, action="safety_max"), point(290),
                              point(300, reentry="true")])
assert out[17].startswith("170:120:false:"), out[17]
assert out[18] == "180:130:true:false:2:57:2:normal", out[18]
assert out[19] == "180:130:true:true:12:57:2:normal", out[19]
assert out[20].startswith("180:130:false:"), out[20]
assert all(row.startswith("0:0:false:") for row in out[21:]), out[21:]
# 120/180 seconds must not qualify even if current quality is good.
out = shadow_replay([point(t, good=not (50 <= t < 110)) for t in range(0,181,10)])
assert out[-1] == "180:120:false:false:2:57:2:normal", out[-1]
# 3.3.10 candidate: 90 seconds qualifies only the parallel shadow diagnostic.
for good_seconds, expected in ((80, "false"), (90, "true"), (120, "true")):
    samples_candidate = [point(t, good=not (0 <= t < 180-good_seconds))
                         for t in range(0,181,10)]
    legacy = shadow_replay(samples_candidate)
    candidate = shadow_replay(samples_candidate, candidate=True)
    assert legacy[-1].startswith(f"180:{good_seconds}:false:"), legacy[-1]
    assert candidate[-1].startswith(f"180:{good_seconds}:{expected}:"), candidate[-1]
    assert candidate[-1].split(":")[3:] == legacy[-1].split(":")[3:]
assert shadow_replay([point(t) for t in range(0,181,10)] +
                     [point(190, good=False), point(200, mode="manual")],
                     candidate=True)[-1].startswith("0:0:false:")
# Irregular sampling is time-weighted; no credit for the first observation.
out = shadow_replay([point(t) for t in (0, 20, 40, 60, 80, 100, 120, 140, 160, 180)])
assert out[0].startswith("0:0:false:")
assert out[-1].startswith("180:180:true:"), out[-1]

# Saturation is measured independently of ordinary qualification and masking.
sat = shadow_replay([point(t, trim=12 if t < 100 else 4) for t in range(0,181,10)]
                    + [point(190, trim=12, good=False), point(200, trim=12),
                       point(240, trim=12), point(250, trim=12, target=50000),
                       point(260, trim=12, mode="manual")], saturation=True)
assert sat[0].startswith("1:0:"), sat[0]
assert sat[10].startswith("0:100:"), sat[10]
assert sat[18].startswith("0:100:"), sat[18]
assert sat[19].startswith("0:90:"), sat[19]
assert sat[20].startswith("1:80:"), sat[20]
assert sat[21].startswith("1:0:"), sat[21]
assert sat[22].startswith("1:0:"), sat[22]
assert sat[23].startswith("0:0:"), sat[23]

# 3.3.7: test the actual observation block, without changing actuator authority.
curve_start = patched.index("    # 3.3.7: advisory-only curve review")
curve_end = patched.index("    # 3.3.5: observe qualification", curve_start)
curve_block = patched[curve_start:curve_end]

def curve_point(t, sat=1, error=900, raw_error=900, trend=0, target=49000,
                mode="automatic", action="curve_hold", reentry="false"):
    return (t, sat, error, raw_error, trend, target, mode, action, reentry)

def curve_replay(samples, trim_at=lambda t: 12, limit=12):
    script = [shadow_init, "ADAPTIVE_PWM_INTERVAL_SECONDS=10",
              f"desired=63; adaptive_trim_limit={limit}; effective_trim=12; curve_state=51",
              "log() { printf '%s\\n' \"$*\" >&2; }"]
    for now, sat, error, raw_error, trend, target, mode, action, reentry in samples:
        script.extend([
            f"adaptive_trim={trim_at(now)}",
            f"steady_now={now}; shadow_sat={sat}; error={error}; target_milli={target}",
            f"temp_milli={target+raw_error}; thermal_trend_fused_milli={trend}",
            f"COOLING_CONTROL_MODE={mode}; action={action}; reentry_cycle={reentry}",
            curve_block,
            'printf "%s:%s:%s:%s:%s:%s:%s:%s\\n" "$curve_obs_elapsed" "$curve_obs_sat" "$curve_obs_review" "$desired" "$adaptive_trim" "$effective_trim" "$curve_state" "$action"'
        ])
    result = subprocess.run(["bash", "-u", "-s"], input="\n".join(script),
                            text=True, capture_output=True, check=True, timeout=10)
    outputs = result.stdout.splitlines()
    assert len(outputs) == len(samples), outputs[-5:]
    for row, sample in zip(outputs, samples):
        assert row.split(":")[3:] == ["63", str(trim_at(sample[0])), "12", "51", sample[7]], row
    return outputs, result.stderr.splitlines()

# Exactly half the measured window is qualifying. No first-sample credit.
rows, logs = curve_replay([curve_point(t, sat=int(t < 900))
                           for t in range(0, 1801, 10)])
assert rows[0].startswith("0:0:false:")
assert rows[-2].startswith("1790:900:false:")
assert rows[-1].startswith("0:0:true:")
assert len(logs) == 1 and "window=1800s warm_saturated=900s review=true" in logs[0], logs
assert "no_curve_write=true" in logs[0]
assert "trim_at_limit=1800s trim_limit_pp=12" in logs[0]

# Count elapsed time at the configured cap even when the review gates fail.
# Unequal intervals: 7 s at the cap, then 13 s below. The final tick is not
# credited until the following window. The negative limit is not a warm cap.
ticks = [t for start in range(0, 3600, 20) for t in (start, start + 7)] + [3600]
_, logs = curve_replay([curve_point(t, sat=0) for t in ticks],
                       trim_at=lambda t: 8 if t < 1800 and t % 20 == 0 else -8, limit=8)
assert "trim_at_limit=630s trim_limit_pp=8" in logs[0] and "review=false" in logs[0]
assert "trim_at_limit=0s" in logs[1]
_, logs = curve_replay([curve_point(t, sat=0) for t in range(0, 1801, 10)],
                       trim_at=lambda t: 0, limit=0)
assert "trim_at_limit=0s" in logs[0]

# 890 seconds is below the 50% threshold. Non-overlapping windows
# must not carry the first window's positive review into a cold second window.
rows, logs = curve_replay([curve_point(t, sat=int(t < 890))
                           for t in range(0, 1801, 10)])
assert rows[-1].startswith("0:0:false:")
assert len(logs) == 1 and "warm_saturated=890s review=false" in logs[0], logs
rows, logs = curve_replay([curve_point(t, sat=int(t < 1800))
                           for t in range(0, 3601, 10)])
assert len(logs) == 2, logs
assert "warm_saturated=1800s review=true" in logs[0]
assert "warm_saturated=0s review=false" in logs[1]

# 3.3.10: three consecutive 25% windows raise an independent advisory.
rows, logs = curve_replay([curve_point(t, sat=int(t % 1800 < 450 and t < 5400))
                           for t in range(0, 7201, 10)])
assert len(logs) == 4, logs
for idx, log_line in enumerate(logs):
    assert "review=false" in log_line and "no_curve_write=true" in log_line
    assert f"persistent_windows={(idx + 1) if idx < 3 else 0}/3" in log_line
    assert f"persistent_review={'true' if idx == 2 else 'false'}" in log_line
# An ownership/target reset must discard the two-window streak.
before = [curve_point(t, sat=int(t % 1800 < 450)) for t in range(0,3601,10)]
after = [curve_point(t, sat=int((t-3610) % 1800 < 450), target=50000)
         for t in range(3610,5411,10)]
_, logs = curve_replay(before + after)
assert len(logs) == 3 and "persistent_windows=1/3" in logs[-1], logs
# Ineligible temperature, trend, or saturation cannot accrue evidence.
for point_kwargs in ({"sat":0}, {"error":2000}, {"raw_error":2000},
                     {"trend":401}, {"trend":-401}):
    rows, logs = curve_replay([curve_point(t, **point_kwargs)
                               for t in range(0, 1801, 10)])
    assert len(logs) == 1 and "warm_saturated=0s review=false" in logs[0], logs

# Reset across a clock gap, backwards time, target change, manual mode,
# safety path and reentry; old evidence cannot leak into a new window.
for reset in (curve_point(140), curve_point(50), curve_point(110, target=50000),
              curve_point(110, mode="manual"), curve_point(110, action="safety_max"),
              curve_point(110, reentry="true")):
    rows, logs = curve_replay([curve_point(t) for t in range(0, 101, 10)] + [reset])
    assert rows[-1].startswith("0:0:false:"), rows[-1]
    assert not logs
    start = reset[0] + 10
    _, logs = curve_replay([curve_point(t) for t in range(0, 101, 10)] + [reset] +
                           [curve_point(t, sat=0, target=reset[5])
                            for t in range(start, start + 1801, 10)],
                           trim_at=lambda t: 12 if t < reset[0] else 4)
    assert len(logs) == 1 and "trim_at_limit=0s" in logs[0], logs
# Hot reload sets controller_state=-1; the actual ownership-entry reset
# follows that condition even if the configured target has not changed.
entry = patched.index('    if [ "$controller_state" -lt 0 ] 2>/dev/null; then\n      local kernel_profile_match=true')
assert "curve_obs_last=-1; curve_obs_target=-1; curve_obs_prev=0; curve_obs_elapsed=0; curve_obs_sat=0; curve_obs_review=false" in patched[entry:entry+1400]
assert 'controller_state=-1; base_state=-1; adaptive_trim=0' in patched

with tempfile.NamedTemporaryFile("w", suffix=".sh", encoding="utf-8", delete=False) as fh:
    fh.write(patched)
    tmp = Path(fh.name)
try:
    subprocess.run(["bash", "-n", str(tmp)], check=True)
finally:
    tmp.unlink(missing_ok=True)

print("SBC5 3.1.32 Setpoint Stability regression PASS")
