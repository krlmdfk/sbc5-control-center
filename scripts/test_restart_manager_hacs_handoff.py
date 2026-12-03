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
bridge_disk_versions_match() { [ "$ticks" -ge 10 ]; }
log() { printf '%s\n' "$*"; }
python3() {
    printf 'attempt_tick=%s\n' "$ticks" >&2
    printf '%s\n' '{"ok": true}'
}
"""
# Commands run in a subshell; assertions in the mocked writer enforce readiness.
setup = setup.replace("printf 'attempt_tick=%s\\n' \"$ticks\" >&2",
                      '[ "$ticks" -ge 10 ] || { echo premature_write; return 1; }')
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
assert "próby synchronizacji=0" in replay("bridge_disk_versions_match() { return 1; }")


# 3.3.7: exercise the actual HTTP probe and restart detector.
probe_start = text.index("restart_package_version_probe() {")
probe_end = text.index("\n\npackage_version_on_disk()", probe_start)
detector = text[probe_start:probe_end]
setup_probe = r"""
SUPERVISOR_TOKEN=test
REQUIRED_PACKAGE_VERSION=3.3.7
APP_VERSION=3.3.7
BRIDGE_EXTERNAL_MARKER=/nonexistent-sbc5-test
bridge_disk_versions_match() { return 0; }
RESTART_STATE_FILE=/nonexistent-sbc5-test
POST_UPDATE_STATE_FILE=/nonexistent-sbc5-test
clear_completed_host_restart() { :; }
clear_completed_post_update_host_restart() { :; }
package_version_on_disk() { echo 3.3.7; }
core_api_available() { [ "$core_up" = yes ]; }
curl() { [ "$mock_transport" = yes ] || return 28; printf '%s\n%s' "$mock_body" "$mock_code"; }
"""
def detect(code, body, core_up="yes", transport="yes"):
    import shlex
    values = " ".join(f"{key}={shlex.quote(value)}" for key, value in
                      dict(mock_code=code, mock_body=body, core_up=core_up, mock_transport=transport).items())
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

# Preserve genuine restart markers through an outage and clear HA markers
# only when the expected package AND service are verified.
import tempfile
import json
import shlex
with tempfile.TemporaryDirectory() as td:
    host = Path(td) / "restart.json"
    post = Path(td) / "post.json"
    def pending_probe(code, body, service="yes"):
        settings = " ".join(f"{key}={shlex.quote(value)}" for key, value in {
            "mock_code": code, "mock_body": body, "mock_transport": "yes",
            "core_up": "yes", "mock_service": service,
            "RESTART_STATE_FILE": str(host), "POST_UPDATE_STATE_FILE": str(post),
            "CURRENT_BOOT_ID": "test-boot",
        }.items())
        result = subprocess.run(["bash", "-u", "-s"],
            input=setup_probe + "\n" + settings + "\n" +
            'ha_get_state() { return 1; }\nha_service_exists() { [ "$mock_service" = yes ]; }\nlog() { :; }\n' +
            detector + '\ndetect_restart_requirement\nprintf "%s:%s:%s" "$RESTART_CHECK_DEFERRED" "$RESTART_REQUIRED_TYPE" "$LOADED_PACKAGE_VERSION"\n',
            text=True, capture_output=True, check=True, timeout=10)
        return result.stdout
    host.write_text(json.dumps({"type":"host","reason":"pending","boot_id":"test-boot"}))
    assert pending_probe("503", "{}") == "false:host:unknown"
    assert host.exists()
    host.unlink()
    post.write_text(json.dumps({"restart_required":"host","reason":"pending"}))
    assert pending_probe("503", "{}") == "false:host:unknown"
    assert post.exists()
    post.write_text(json.dumps({"restart_required":"home_assistant","reason":"pending"}))
    assert pending_probe("503", "{}") == "true:home_assistant:unknown"
    assert post.exists()
    assert pending_probe("200", '{"state":"3.3.6"}') == "false:home_assistant:3.3.6"
    assert post.exists()
    assert pending_probe("200", '{"state":"3.3.7"}', service="no") == "false:home_assistant:3.3.7"
    assert post.exists()
    assert pending_probe("200", '{"state":"3.3.7"}') == "false:none:3.3.7"
    assert not post.exists()


# 3.3.8: test actual on-disk version parsing and audit de-duplication.
audit_start = text.index("bridge_version_on_disk() {")
audit_end = text.index("restart_prompt_owned_by_hacs() {", audit_start)
audit = text[audit_start:audit_end]
with tempfile.TemporaryDirectory() as td:
    root = Path(td)
    manifest = root / "manifest.json"
    code = root / "const.py"
    marker_file = root / ".hacs_managed"
    marker_file.touch()
    def audit_case(manifest_version, code_version, runtime, expected):
        manifest.write_text(json.dumps({"version": manifest_version}))
        code.write_text(f'APP_VERSION = "{code_version}"\n')
        result = subprocess.run(["bash", "-u", "-s"], input=
            f"BRIDGE_DEST_DIR={shlex.quote(td)}\nBRIDGE_EXTERNAL_MARKER={shlex.quote(str(marker_file))}\n"
            'APP_VERSION=3.3.8\nREQUIRED_PACKAGE_VERSION=3.3.8\nlog() { echo "$*"; }\n'
            + audit + f"\nbridge_version_audit {shlex.quote(runtime)}\nbridge_version_audit {shlex.quote(runtime)}\n",
            text=True, capture_output=True, check=True, timeout=10)
        assert result.stdout.count("Bridge Version Audit:") == 1, result.stdout
        assert f"status={expected};" in result.stdout, result.stdout
        assert json.loads(manifest.read_text())["version"] == manifest_version
        assert code.read_text() == f'APP_VERSION = "{code_version}"\n'
    audit_case("3.3.8", "3.3.8", "3.3.8", "versions_match")
    audit_case("3.3.7", "3.3.8", "3.3.8", "disk_mixed")
    audit_case("3.3.7", "3.3.7", "3.3.8", "disk_version_mismatch")
    audit_case("3.3.8", "3.3.8", "3.3.7", "runtime_version_mismatch")
    audit_case("3.3.8", "3.3.8", "unknown", "runtime_unknown")
    audit_case("3.3.8", "", "3.3.8", "disk_unknown")

print("restart-manager HACS handoff hotfix: PASS")
