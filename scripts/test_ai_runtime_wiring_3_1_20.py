#!/usr/bin/env python3
"""Regression guard for the SBC5 AI runtime layer chain."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps" / "sbc5_control_center"

docker = (APP / "Dockerfile").read_text(encoding="utf-8")
v5 = (APP / "ai_cooling_v5.py").read_text(encoding="utf-8")
v51 = (APP / "ai_cooling_v5_1.py").read_text(encoding="utf-8")
v52 = (APP / "ai_cooling_v5_2.py").read_text(encoding="utf-8")
wrapper = (APP / "ai_cooling.py").read_text(encoding="utf-8")

assert "COPY ai_cooling_legacy.py /ai_cooling_legacy.py" in docker
assert "COPY ai_cooling.py /ai_cooling_v4.py" in docker
assert "COPY thermal_predictor_v3.py /thermal_predictor_v3.py" in docker
assert "COPY thermal_active_policy.py /thermal_active_policy.py" in docker
assert "COPY ai_cooling_v5.py /ai_cooling_v5.py" in docker
assert "COPY ai_cooling_v5_1.py /ai_cooling_v5_1.py" in docker
assert "COPY ai_cooling_v5_2.py /ai_cooling.py" in docker
assert 'Path("/ai_cooling_v4.py")' in v5
assert 'Path("/ai_cooling_v5.py")' in v51
assert 'Path("/ai_cooling_v5_1.py")' in v52
assert 'Path("/ai_cooling_legacy.py")' not in v5.split("def _legacy_path", 1)[1].split("def _load_legacy", 1)[0]
assert "import thermal_predictor_v3 as _tpv3" in wrapper
assert "_legacy._thermal_predictor = _thermal_predictor" in wrapper
# 3.3.9: exercise the actual runtime logging block, not a duplicate policy.
import subprocess

runtime = (APP / "run_legacy.sh").read_text(encoding="utf-8")
start = runtime.index('          if [ "$ai_qualified_flag" = "1" ] &&')
end = runtime.index("          # 3.1.21 Thermal Predictor observability", start)
block = runtime[start:end]
setup = """
AI_COOLING_MIN_SAMPLES=30
AI_COOLING_LOG_KEEPALIVE_CYCLES=30
ai_last_log=''
ai_state=assist
ai_reason=model_agrees
ai_bucket=low
ai_conf=92
ai_prediction=59
ai_qualified_samples=4372
ai_qualified_flag=0
ai_observations_total=132026
ai_bin_observations=131088
ai_qualified_total=4372
ai_direct_conf=92
ai_global_conf=82
ai_effective_conf=92
ai_direct_prediction=59
ai_global_prediction=62
ai_effective_prediction=60
ai_transfer_source=legacy
ai_effective_coverage=25
ai_qualification_reason=temperature
log() { printf '%s\n' "$*"; }
"""
script = setup + "\n"
for tick in range(1, 62):
    script += f"\nai_log_tick={tick}\nai_transfer_source=transient_{tick}\nai_observations_total=$((ai_observations_total + 1))\n"
    if tick == 10:
        script += "ai_bucket=medium\nai_state=learning\nai_reason=insufficient_qualified_samples\n"
    if tick == 11:
        script += "ai_bucket=low\nai_state=assist\nai_reason=model_agrees\n"
    if tick == 40:
        script += "ai_qualified_samples=4375\nai_qualified_flag=1\n"
    if tick == 41:
        script += "ai_qualified_flag=0\n"
    script += block + "\n"
result = subprocess.run(["bash", "-u", "-s"], input=script, text=True,
                        capture_output=True, check=True, timeout=5)
logs = result.stdout.splitlines()
assert len(logs) == 7, logs
assert sum("qualified sample;" in line for line in logs) == 1
assert sum("bucket=medium" in line for line in logs) == 1
assert any("transfer=transient_30;" in line for line in logs)
assert any("transfer=transient_60;" in line for line in logs)
print("AI runtime wiring through Thermal Predictor guided v5.2: PASS")
