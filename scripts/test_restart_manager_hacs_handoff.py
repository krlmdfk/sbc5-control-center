#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "local_apps/sbc5_control_center/run_legacy.sh").read_text(encoding="utf-8")

required = [
    "package_version_on_disk()",
    "bridge_version_on_disk()",
    "restart_prompt_owned_by_hacs()",
    "HACS/Marketplace ma już bridge",
    "jest już zsynchronizowany na dysku",
    "fast-up +8pp @ +5°C; critical-up +12pp @ +7°C; fast-down -5pp",
]
for token in required:
    assert token in text, token

assert "Podmień packages/sbc5_control_center.yaml" not in text
assert '[ -f "$BRIDGE_EXTERNAL_MARKER" ] || return 1' in text
assert '[ "$(package_version_on_disk)" = "$REQUIRED_PACKAGE_VERSION" ] || return 1' in text
assert '[ "$(bridge_version_on_disk)" = "$APP_VERSION" ] || return 1' in text

# A HACS-owned/current bridge suppresses only the duplicate native Repair; the
# canonical RESTART_REQUIRED_TYPE remains home_assistant until Core reloads the
# package, so dashboard/health tracking is preserved.
assert 'RESTART_REQUIRED_TYPE="home_assistant"' in text

# 3.3.7: execute the actual startup dashboard worker with fake HA readiness.
import subprocess
start = text.index("schedule_unified_dashboard_sync() {")
end = text.index("\n\nensure_native_bridge_installed()", start)
worker = text[start:end]
setup = """
APP_VERSION=3.3.7
REQUIRED_PACKAGE_VERSION=3.3.7
SUPERVISOR_TOKEN=test
ticks=0
attempts=0
sleep() { ticks=$((ticks+1)); }
core_api_available() { [ "$ticks" -ge 5 ]; }
ha_get_state() {
    if [ "$ticks" -ge 8 ]; then echo 3.3.7; else echo 3.3.6; fi
}
ha_service_exists() { [ "$ticks" -ge 9 ]; }
log() { printf '%s\n' "$*"; }
python3() {
    printf 'attempt_tick=%s\n' "$ticks" >&2
    printf '%s\n' '{"ok": true}'
}
"""
# Commands run in a subshell; assertions in the mocked writer enforce readiness.
setup = setup.replace("printf 'attempt_tick=%s\\n' \"$ticks\" >&2",
                      '[ "$ticks" -ge 9 ] || { echo premature_write; return 1; }')
def replay(stubs=""):
    result = subprocess.run(["bash", "-u", "-s"],
        input=setup + "\n" + stubs + "\n" + worker +
              "\nschedule_unified_dashboard_sync\nwait\n",
        text=True, capture_output=True, check=True, timeout=10)
    return result.stdout
assert "dashboard zsynchronizowany automatycznie" in replay()
assert "sprawdzenia=60" in replay("core_api_available() { return 1; }")
assert "próby synchronizacji=0" in replay("core_api_available() { return 1; }")
assert "po 6 próbach" in replay("python3() { echo transient_error; return 1; }")
assert "synchronizacja pominięta" in replay(
    "python3() { echo 'Znaleziono 2 kart projektu'; return 1; }")
assert "synchronizacja pominięta" in replay(
    "python3() { echo 'Nie znaleziono karty'; return 1; }")
assert replay("SUPERVISOR_TOKEN=") == ""


# 3.3.7: exercise the actual HTTP probe and restart detector.
probe_start = text.index("restart_package_version_probe() {")
probe_end = text.index("\n\npackage_version_on_disk()", probe_start)
detector = text[probe_start:probe_end]
setup_probe = r"""
SUPERVISOR_TOKEN=test
REQUIRED_PACKAGE_VERSION=3.3.7
RESTART_STATE_FILE=/nonexistent-sbc5-test
POST_UPDATE_STATE_FILE=/nonexistent-sbc5-test
clear_completed_host_restart() { :; }
clear_completed_post_update_host_restart() { :; }
package_version_on_disk() { echo 3.3.7; }
core_api_available() { [ "$core_up" = yes ]; }
curl() { [ "$transport" = yes ] || return 28; printf '%s\n%s' "$body" "$code"; }
"""
def detect(code, body, core_up="yes", transport="yes"):
    import shlex
    values = " ".join(f"{key}={shlex.quote(value)}" for key, value in
                      dict(code=code, body=body, core_up=core_up, transport=transport).items())
    result = subprocess.run(["bash", "-u", "-s"],
        input=setup_probe + "\n" + values + "\n" + detector +
        '\ndetect_restart_requirement\nprintf "%s:%s:%s" "$RESTART_CHECK_DEFERRED" "$RESTART_REQUIRED_TYPE" "$LOADED_PACKAGE_VERSION"\n',
        text=True, capture_output=True, check=True, timeout=10)
    return result.stdout
assert detect("200", '{"state":"3.3.7"}') == "false:none:3.3.7"
assert detect("200", '{"state":"3.3.6"}') == "false:home_assistant:3.3.6"
assert detect("404", '{}') == "false:home_assistant:missing"
assert detect("404", '{}', core_up="no") == "true:none:unknown"
for code in ("401", "403", "500", "502", "503"):
    assert detect(code, '{}') == "true:none:unknown"
for body in ('{"state":"unavailable"}', '{"state":"unknown"}', '{}', 'invalid'):
    assert detect("200", body) == "true:none:unknown"
assert detect("200", '{"state":"3.3.7"}', transport="no") == "true:none:unknown"

print("restart-manager HACS handoff hotfix: PASS")
