#!/usr/bin/env python3
"""Exercise the actual release scripts in a disposable copy without network access."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile

import release_notes as notes
import yaml

root = notes.ROOT
assert list(root.glob("RELEASE_NOTES*.md")) == [root / notes.NAME]
history = notes.entries((root / notes.NAME).read_text(encoding="utf-8"))
current = json.loads((root / "local_apps/sbc5_control_center/release.json").read_bytes())["version"]
assert next(iter(history)) == current
config = Path("local_apps/sbc5_control_center/config.yaml")
current_config = yaml.safe_load((root / config).read_text(encoding="utf-8"))
description = current_config["description"]
assert current_config["stage"] in {"stable", "experimental"}
assert description and current not in description
assert "3.1.35" in history and "2.8.33" in history and "2.8.34" in history
assert len(history) >= 75
workflow = yaml.safe_load((root / ".github/workflows/release.yml").read_text())
steps = {s["name"]: s for s in workflow["jobs"]["release"]["steps"]}
for name in ("Publish main GitHub Release", "Publish HACS integration Release"):
    assert "--notes-file dist/RELEASE_NOTES.md" in steps[name]["run"]
assert "cmp RELEASE_NOTES.md /tmp/sbc5-hacs/RELEASE_NOTES.md" in steps["Clone and synchronize HACS repository"]["run"]

with tempfile.TemporaryDirectory() as work:
    app, hacs = Path(work) / "app", Path(work) / "hacs"
    shutil.copytree(root, app, ignore=shutil.ignore_patterns(".git", "__pycache__", "dist", ".venv", "target"))
    subprocess.run(["git", "init", "-q", str(hacs)], check=True)
    shutil.copyfile(root / notes.NAME, hacs / notes.NAME)

    def run(script, *args):
        subprocess.run([sys.executable, f"scripts/{script}.py", *args], cwd=app, check=True)

    major, minor, patch = map(int, current.split("."))
    for offset, channel in enumerate(("field_test", "stable"), start=1):
        version = f"{major}.{minor}.{patch+offset}"
        summaries = ["--summary-en", "Fan RPM.", "--summary-pl", "Obroty wentylatora."]
        run("release_prepare", "--version", version, "--release-channel", channel, *summaries,
            "--changed-en", "Fan RPM.", "--changed-pl", "Obroty wentylatora.")
        updated_config = yaml.safe_load((app / config).read_text(encoding="utf-8"))
        assert updated_config["version"] == version
        assert updated_config["stage"] == ("experimental" if channel == "field_test" else "stable")
        assert updated_config["description"] == description
        run("release_notes", version, "--output", str(Path(work) / notes.NAME))
        body = (Path(work) / notes.NAME).read_text(encoding="utf-8")
        assert list(notes.entries(body)) == [version]
        assert notes.channel(body) == notes.CHANNELS[channel]
        if channel == "field_test":
            assert f"integrację HACS do {version}." in body
            assert f"HACS integration to {version}." in body
            changelog = (app / config.parent / "CHANGELOG.md").read_text(encoding="utf-8")
            assert " · Field-test" in changelog.splitlines()[2]
            assert f"integrację HACS do {version}." in changelog
        assert body.count("Fan RPM.") == body.count("Obroty wentylatora.") == 1
        updated = notes.entries((app / notes.NAME).read_text(encoding="utf-8"))
        assert updated == {version: body, **history}
        history = updated
        run("sync_hacs_repo", "--dest", str(hacs), "--version", version, *summaries)
        run("render_hacs_release", "--repo", str(hacs), *summaries)
        assert (hacs / notes.NAME).read_bytes() == (app / notes.NAME).read_bytes()
        for repo in (app, hacs):
            assert list(repo.glob("RELEASE_NOTES*.md")) == [repo / notes.NAME]
            readme = (repo / "README.md").read_text(encoding="utf-8")
            assert notes.CHANNELS[channel] in readme
            assert f"/releases/tag/{version}" in readme
        assert f"/releases/tag/{version}" in (hacs / "info.md").read_text(encoding="utf-8")

    archive = Path(work) / "inspection.zip"
    run("build_local_update", "--output", str(archive))
    with zipfile.ZipFile(archive) as z:
        assert [p for p in z.namelist() if Path(p).name.startswith("RELEASE_NOTES")] == [notes.NAME]
        assert z.read(notes.NAME) == (app / notes.NAME).read_bytes()
print("Shared release notes, two consecutive versions and both publication paths: PASS")
