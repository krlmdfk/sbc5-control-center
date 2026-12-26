#!/usr/bin/env python3
"""3.3.2 field-test publication requires explicit authorization and validated artifacts."""
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
workflow = yaml.safe_load((root / ".github/workflows/release.yml").read_text(encoding="utf-8"))
inputs = workflow.get("on", workflow.get(True))["workflow_dispatch"]["inputs"]
steps = {s["name"]: s for s in workflow["jobs"]["release"]["steps"] if "name" in s}
gate = steps["Block unverified publication"]
run = gate["run"]
assert '3.3.2) ;;' in run
assert gate["if"] == "${{ !inputs.dry_run }}"
assert inputs["dry_run"]["default"] is True
assert inputs["release_channel"]["default"] == "field_test"
assert inputs["field_test_acknowledged"]["default"] is False
assert inputs["hardware_verified"]["default"] is False
assert 'test "$FIELD_TEST_ACKNOWLEDGED" = "true"' in run
assert 'test "$HARDWARE_VERIFIED" = "true"' in run
assert "--strict-manifest-hashes" in steps["Validate prepared release strictly"]["run"]
assert "zip_security_preflight.py" in steps["Build and verify install/update package"]["run"]
assert "Wait for HACS/Hassfest/Syntax validation" in steps
assert "--prerelease" in steps["Publish main GitHub Release"]["run"]
assert "--prerelease" in steps["Publish HACS integration Release"]["run"]
assert "SBC5_Control_Center_Integration.zip" in steps["Publish HACS integration Release"]["run"]
assert "can_guide_output" in (root / "local_apps/sbc5_control_center/ai_cooling_v5_2.py").read_text(encoding="utf-8")
# 3.3.6: execute the real gate without any publication side effects.
import os
import subprocess
for version, channel, acknowledged, hardware, expected in (
    ("3.3.6", "field_test", "true", "false", 0),
    ("3.3.6", "field_test", "false", "false", 1),
    ("3.3.6", "stable", "true", "true", 1),
    ("3.3.7", "field_test", "true", "false", 0),
    ("3.3.7", "field_test", "false", "false", 1),
    ("3.3.7", "stable", "true", "true", 1),
    ("3.3.8", "field_test", "true", "false", 1),
    ("3.3.8", "stable", "false", "false", 1),
    ("3.3.8", "stable", "true", "false", 1),
    ("3.3.8", "stable", "false", "true", 0),
    ("3.3.8", "field_test", "true", "true", 1),
    ("3.3.9", "field_test", "true", "false", 0),
    ("3.3.9", "field_test", "false", "false", 1),
    ("3.3.9", "stable", "true", "true", 1),
    ("3.3.10", "field_test", "true", "false", 0),
    ("3.3.10", "field_test", "false", "false", 1),
    ("3.3.10", "field_test", "false", "true", 1),
    ("3.3.10", "stable", "true", "true", 1),
    ("3.3.11", "field_test", "true", "false", 0),
    ("3.3.11", "field_test", "false", "false", 1),
    ("3.3.11", "field_test", "false", "true", 1),
    ("3.3.11", "stable", "true", "true", 1),
    ("3.3.12", "field_test", "true", "false", 0),
    ("3.3.12", "field_test", "false", "false", 1),
    ("3.3.12", "field_test", "false", "true", 1),
    ("3.3.12", "stable", "true", "true", 1),
    ("3.3.13", "field_test", "true", "true", 1),
    ("3.3.13", "stable", "true", "false", 1),
    ("3.3.13", "stable", "false", "true", 0),
    ("3.3.14", "stable", "false", "true", 1),
    ("3.3.14", "field_test", "true", "false", 0),
    ("3.3.14", "field_test", "false", "false", 1),
    ("3.3.14", "field_test", "false", "true", 1),
    ("3.3.14", "stable", "true", "true", 1),
    ("3.3.15", "stable", "false", "true", 1),
    ("3.3.15", "field_test", "true", "false", 0),
    ("3.3.15", "field_test", "false", "false", 1),
    ("3.3.15", "field_test", "false", "true", 1),
    ("3.3.15", "stable", "true", "true", 1),
    ("3.3.16", "field_test", "true", "true", 1),
    ("3.3.16", "field_test", "true", "false", 1),
    ("3.3.16", "stable", "true", "false", 1),
    ("3.3.16", "stable", "false", "false", 1),
    ("3.3.16", "stable", "false", "true", 0),
    ("3.3.17", "field_test", "true", "true", 1),
    ("3.3.17", "stable", "false", "true", 1),
):
    result = subprocess.run(["bash", "-c", run], capture_output=True, text=True,
        env=dict(os.environ, VERSION=version, RELEASE_CHANNEL=channel,
                 FIELD_TEST_ACKNOWLEDGED=acknowledged, HARDWARE_VERIFIED=hardware),
        timeout=5)
    assert result.returncode == expected, (version, channel, result.stdout, result.stderr)

import tempfile
selector = steps["Select publication branch"]["run"]
assert "HEAD:main" not in str(steps)
for step in ("Clone and synchronize HACS repository", "Commit and push main release metadata"):
    assert 'git push origin "HEAD:refs/heads/$RELEASE_BRANCH"' in steps[step]["run"]
for channel, branch, expected in (
    ("field_test", "field-test/3.3.15", True),
    ("field_test", "field-test/3.3.14", False),
    ("field_test", "main", False),
    ("stable", "field-test/3.3.15", False),
    ("stable", "main", True),
):
    with tempfile.TemporaryDirectory() as work:
        output = Path(work) / "env"
        result = subprocess.run(["bash", "-c", selector],
            env=dict(os.environ, VERSION="3.3.15", CHANNEL=channel,
                     GITHUB_REF=f"refs/heads/{branch}", GITHUB_ENV=str(output)), timeout=5)
        assert (result.returncode == 0) == expected
        if expected:
            assert output.read_text().strip() == f"RELEASE_BRANCH={branch}"
        else:
            assert not output.exists()

print("SBC5 3.3.2 guarded pre-release publication: PASS")
