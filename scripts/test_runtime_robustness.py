#!/usr/bin/env python3
from pathlib import Path
import json
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'local_apps/sbc5_control_center'
bootstrap = (APP / 'run.sh').read_text(encoding='utf-8')
legacy = (APP / 'run_legacy.sh').read_text(encoding='utf-8')
docker = (APP / 'Dockerfile').read_text(encoding='utf-8')
yaml_card = (ROOT / 'dashboard/sbc5_control_center_diagnostics_card.yaml').read_text(encoding='utf-8')
card = json.loads((APP / 'dashboard_card.json').read_text(encoding='utf-8'))
builder = (ROOT / 'scripts/build_local_update.py').read_text(encoding='utf-8')
release = (ROOT / 'scripts/release_easy.py').read_text(encoding='utf-8')
workflow = (ROOT / '.github/workflows/validate.yml').read_text(encoding='utf-8')
auto_release = (ROOT / '.github/workflows/auto-release.yml').read_text(encoding='utf-8')

# 3.0.0 splits startup into a minimal Rust bootstrap and the proven compatibility
# control plane. Runtime safety assertions must follow the code that owns them.
assert 'mkdir -p /tmp' in bootstrap
assert 'install -d -m 1777 /tmp' in docker
assert 'sbc5-core' in bootstrap
assert 'self-test' in bootstrap
assert 'SBC5_RUST_CORE_ENABLED=true' in bootstrap
assert 'SBC5_RUST_CORE_ENABLED=false' in bootstrap
assert 'exec /run_legacy.sh' in bootstrap
assert 'COPY run_legacy.sh ' in docker
assert 'chmod a+x /run.sh /run_legacy.sh' in docker

# 3.1.18 Ethernet state persistence regression.
guard = (APP / 'ethernet_guard.py').read_text(encoding='utf-8')
config_ui = (APP / 'config_ui.py').read_text(encoding='utf-8')
assert 'SETTINGS_PATH = Path("/data/ethernet_settings.json")' in guard
assert 'persistent = read_persistent_settings()' in guard
assert 'eee_status = "off_active"' in guard
assert 'eee_status = "auto_pending_restart"' in guard
assert "ETHERNET_STATE = Path('/data/ethernet_settings.json')" in config_ui
assert "persist_ethernet_state(o,source='config_ui',explicit=True)" in config_ui
assert 'tee -a /tmp/sbc5_ethernet_guard.log' in bootstrap

# Host-access warning throttling and Supervisor diagnostics remain authoritative
# in the compatibility control plane during the stable 3.0.0 migration.
assert 'boot_access_warn_throttled' in legacy
assert 'Host Access Guard: Supervisor protected=' in legacy

assert 'ai.qualification_limits.temperature_window_min_points' not in yaml_card
card_raw = json.dumps(card, ensure_ascii=False)
assert 'ai.qualification_limits.temperature_window_min_points' not in card_raw
assert 'limits.temperature_window_min_points' in yaml_card
assert 'limits.temperature_window_min_points' in card_raw
assert 'tempfile.gettempdir()' in builder
assert 'tempfile.gettempdir()' in release

# Normal CI validates repository/runtime consistency but must not rebuild or
# mutate an already-published release artifact after documentation-only commits.
assert 'test_runtime_robustness.py' in workflow
assert 'python scripts/validate_release.py' in workflow
assert '$RUNNER_TEMP/SBC5_UPDATE_CI.zip' not in workflow

# Release publication remains strict and reproducible.
assert 'build_local_update.py' in auto_release
assert '--strict-manifest-hashes' in auto_release
assert 'gh release create' in auto_release
assert 'gh release view' in auto_release
assert 'exists=true' in auto_release
assert '--clobber' not in auto_release

# Replay the real sampling path with a fake hwmon directory and clock.
# Stop immediately before JSON generation. No host files or services are used.
sample = legacy[legacy.index("log_cooling_sample() {"):legacy.index(
    "  jq -n", legacy.index("publish_telemetry_snapshot() {"))]
loop = legacy[legacy.index("telemetry_publisher_loop() {"):legacy.index("show_status() {")]
with tempfile.TemporaryDirectory() as td:
    sample = sample.replace("/sys/", td + "/sys/")
    hwmon = Path(td) / "sys/devices/platform/cooling_fan/hwmon/hwmon0"
    hwmon.mkdir(parents=True)
    script = sample + r'''
  echo "mirror=$rpm/$pwm/$pct"
}
''' + loop.replace('"$SECONDS"', '"$clock"').replace('SECONDS + 120', 'clock + 120') + r'''
log() { echo "$*"; }
read_cpu_temp_millideg() { echo 50600; }
epoch_us() { echo 1; }
collect_runtime_power_info() { SYS_PMIC_SAMPLE_EPOCH="${EPOCHREALTIME%%.*}"; }
collect_extended_system_info_cached() { :; }
FAN_CALIBRATION_STATE_FILE= AI_COOLING_STATUS_FILE= PLATFORM_COMPATIBILITY_FILE=
TELEMETRY_STATE_FILE="$PWD/status.json" TELEMETRY_PUBLISH_INTERVAL_SECONDS=15
SYS_PMIC_AVAILABLE=true SYS_PMIC_POWER_W=5.500 SYS_CORE_POWER_W=1.500 SYS_PMIC_TEMP_C=45
SYS_CPU_CORE_USAGE_JSON='[12.0,13.4,25.0,10.0]'
publish_telemetry_snapshot
publish_telemetry_snapshot cooling_sample
cd sys/devices/platform/cooling_fan/hwmon/hwmon0
echo 0 >fan1_input; echo 0 >pwm1
publish_telemetry_snapshot cooling_sample
echo bad >fan1_input; echo 300 >pwm1
publish_telemetry_snapshot cooling_sample
echo 3900 >fan1_input; echo 153 >pwm1
clock=0
sleep() { if [ "$1" != 7 ]; then clock=$((clock + $1)); fi; }
publish_performance_state() { if [ "$clock" -ge 120 ]; then exit 0; fi; }
(telemetry_publisher_loop)
SYS_PMIC_SAMPLE_EPOCH=100
log_cooling_sample 146 0 0 0 0
log_cooling_sample 99 50600 3900 153 60
SYS_PMIC_AVAILABLE=false
log_cooling_sample 101 50600 3900 153 60
'''
    lines = subprocess.run(["bash", "-u", "-s"], cwd=td, input=script, text=True,
                           capture_output=True, timeout=5, check=True).stdout.splitlines()
    assert lines[0] == "mirror=0/0/0", lines
    assert "rpm=na pwm_pct=na" in lines[1] and lines[2] == "mirror=0/0/0"
    assert "rpm=0 pwm_pct=0" in lines[3] and lines[4] == "mirror=0/0/0"
    assert "rpm=na pwm_pct=na" in lines[5] and lines[6] == "mirror=0/255/100"
    assert lines.count("mirror=3900/153/60") == 9
    assert [i for i, line in enumerate(lines[7:-3]) if line.startswith("Cooling Sample:")] == [0, 9]
    assert "temp_mC=50600 rpm=3900 pwm_pct=60 cores_pct=[12.0,13.4,25.0,10.0]" in lines[7]
    assert "pmic_w=5.500 core_w=1.500 pmic_temp_c=45" in lines[7]
    assert "temp_mC=na" in lines[-3] and "pmic_age_s=46" in lines[-3]
    assert "pmic_age_s=na" in lines[-2]
    assert all("pmic_w=na core_w=na pmic_temp_c=na" in line for line in lines[-3:])

print('Runtime robustness regression PASS')
