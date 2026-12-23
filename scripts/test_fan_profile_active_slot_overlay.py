#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
run = (ROOT / "local_apps/sbc5_control_center/run_legacy.sh").read_text(encoding="utf-8")

assert "fan_profile_active_boot_slot()" in run
assert "rauc\\.slot=" in run
assert 'active_overlay="$BOOT_MP/slot-${active_slot}/overlays/rpi5-custom1.dtbo"' in run

# The regression: presence in any inactive slot must no longer satisfy overlay_ok.
block = re.search(
    r"fan_profile_custom1_boot_artifacts_state\(\) \{(.*?)\n\}\n\nfan_profile_reconcile_startup",
    run,
    re.S,
)
assert block, "artifact-state function missing"
body = block.group(1)
assert 'for d in "$BOOT_MP/overlays" "$BOOT_MP/slot-A/overlays" "$BOOT_MP/slot-B/overlays"' not in body
assert 'slot-${active_slot}/overlays/rpi5-custom1.dtbo' in body
assert 'fallback=overlays/rpi5-custom1.dtbo' in body

# copy_active_overlay_to_possible_locations intentionally still mirrors the DTBO
# to both A/B slots. The fix is validation of the active slot, not removal of the
# defensive mirror.
assert '"$BOOT_MP/slot-A/overlays"' in run
assert '"$BOOT_MP/slot-B/overlays"' in run

# 3.1.18: userspace-managed custom1 on an active 1% grid is already effective.
# runtime=custom is the kernel's generic label and must not create a fake reboot request.
assert 'activation_state="active_runtime_managed"; activation_reason="adaptive_runtime_grid_active"' in run
assert '[ "$requested_code" = "custom1" ] && [ "$code" = "custom" ] && [ "$max_state" = "100" ]' in run
print("Fan profile active-slot overlay validation: PASS")

# Run the real reconciliation and writer against isolated boot trees. Keep the
# normal timestamped logger, including noise from simulated mount helpers.
import subprocess
import tempfile


def function(name):
    start = run.index("\n" + name + "() {") + 1
    return run[start:run.index("\n}", start) + 2]


functions = "\n".join(function(name) for name in (
    "log", "fan_profile_reconcile_write_state", "fan_profile_active_boot_slot",
    "fan_profile_custom1_boot_artifacts_state", "fan_profile_reconcile_startup",
    "write_overlay_profile", "copy_active_overlay_to_possible_locations",
    "clean_fan_config", "make_backup", "report_active_profile", "version_gt", "version_ge",
))
with tempfile.TemporaryDirectory() as work:
    subprocess.run(["bash", "-eu", "-c", functions + r"""
version_ge 19.0.rc1 18.3
BOOT_MP=$PWD
BOOT_CFG=$PWD/config.txt
BOOT_PART=fixture
FAN_PROFILE_RECONCILE_FILE=$PWD/result
FAN_CONTROL_OWNER_FILE=$PWD/owner
FACTORY_RESTORE_PENDING_FILE=$PWD/factory
LAST_FAN_PROFILE_FILE=$PWD/profile
ACTIVE_OVERLAY_NAME=rpi5-custom1
ACTIVE_OVERLAY_DTBO=$PWD/sample
OVERLAY_10_NAME=old10 OVERLAY_15_NAME=old15
MARK_BEGIN='# begin' MARK_END='# end'
CURRENT_BOOT_ID=first
mkdir -p slot-{A,B}/overlays overlays device
echo test > sample
echo 4 > device/max_state
echo 0 > device/cur_state
cat() {
  if [ "${1:-}" = /proc/cmdline ]; then echo "$mock_cmdline"; else command cat "$@"; fi
}
find_boot_config() { log probe; [ "$access" = ok ]; }
cleanup_mount() { log cleanup; }
load_options() { :; }
sync() { :; }
mark_host_restart_required() { echo requested >> restarts; }
compile_overlay() { echo compiled >> writes; [ "$build" = ok ]; }
commit_custom_curve_config_signature() { :; }
ha_requested_profile_code() { echo custom1; }
adaptive_pwm_find_device() { echo "$PWD/device"; }
check_status() {
  fan_profile_reconcile_startup || true
  jq -e --arg expected "$1" '.status == $expected' result >/dev/null
}
access=ok build=ok
for slot in A B; do
  rm -f result profile writes restarts slot-*/overlays/*.dtbo
  CURRENT_BOOT_ID=first
  other=A; if [ "$slot" = A ]; then other=B; fi
  mock_cmdline="rauc.slot=$slot quiet"
  printf 'os_prefix=slot-%s/\ndtparam=cooling_fan=on\ndtoverlay=rpi5-custom1\n' "$other" > config.txt
  cp sample "slot-$other/overlays/rpi5-custom1.dtbo"
  cp sample overlays/rpi5-custom1.dtbo
  file="slot-$slot/overlays/rpi5-custom1.dtbo"
  touch "$file"
  [ "$(fan_profile_custom1_boot_artifacts_state)" = $'true\tfalse' ]
  cp sample "$file"
  [ "$(fan_profile_custom1_boot_artifacts_state)" = $'true\ttrue' ]
  check_status overlay_written_not_loaded
  [ ! -e writes ]
  rm -f "$file" restarts
  check_status repaired_waiting_host_reboot
  [ -s "$file" ]
  check_status repaired_waiting_host_reboot
  CURRENT_BOOT_ID=second
  check_status overlay_not_loaded_after_reboot
  check_status overlay_not_loaded_after_reboot
  [ "$(wc -l < writes)" = 1 ]
  [ "$(wc -l < restarts)" = 1 ]
done
mock_cmdline="quiet"
printf 'os_prefix=slot-B/\n' > config.txt
[ "$(fan_profile_active_boot_slot)" = B ]
[ "$(fan_profile_custom1_boot_artifacts_state)" = $'false\ttrue' ]
access=blocked
rm -f restarts writes
check_status boot_check_failed
[ "$FAN_BOOT_WRITE_DEFERRED" = true ]
[ ! -e writes ] && [ ! -e restarts ] || exit 1
access=ok build=fail
check_status repair_failed
check_status repair_failed
[ "$(wc -l < writes)" = 1 ]
[ ! -e restarts ]
echo 100 > device/max_state
check_status active
[ "$FAN_BOOT_WRITE_DEFERRED" = false ]
[ "$(wc -l < writes)" = 1 ]
SUPERVISOR_TOKEN=fixture
read_kernel_trip_points() { echo 12345; }
refresh_all_custom_curve_metadata() { CUSTOM_CURVE_TRIPS=("" 1 2 3 4 5); }
ha_set_active_profile() { :; }
ha_requested_profile_label() { echo custom1; }
COOLING_CONTROL_MODE=automatic ADAPTIVE_PWM_ENABLED=true
curl() { while [ "$1" != -d ]; do shift; done; echo "$2" > payload; }
rm -f profile
report_active_profile
jq -e '.attributes | .one_percent_grid and .cur_state_writable and .control_owner=="kernel"' payload
echo '{"boot_id":"first","owner":"adaptive"}' > owner
report_active_profile
jq -e '.attributes.control_owner=="unknown"' payload
echo '{"boot_id":"second","owner":"adaptive"}' > owner
report_active_profile
jq -e '.attributes.control_owner=="adaptive"' payload
"""], cwd=work, check=True, stdout=subprocess.DEVNULL, timeout=20)
print("A/B boot recovery, retry protection and cooling diagnostics: PASS")
