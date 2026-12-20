#!/usr/bin/env python3
"""Compatibility entry point. Use the same templates and notes as release.yml."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--summary-en", required=True)
    parser.add_argument("--summary-pl", required=True)
    args = parser.parse_args()
    version = json.loads((ROOT / "local_apps/sbc5_control_center/release.json").read_text())["version"]
    subprocess.run([sys.executable, str(ROOT / "scripts/sync_hacs_repo.py"),
                    "--dest", args.repo, "--version", version,
                    "--summary-en", args.summary_en, "--summary-pl", args.summary_pl], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
