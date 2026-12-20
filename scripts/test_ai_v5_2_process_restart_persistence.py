#!/usr/bin/env python3
"""Subprocess-restart regression for the complete SBC5 v5.2 AI learning stack.

Each evaluator invocation is a new Python process, corresponding to distinct
App control-loop executions; a preserved /data model must not reset counters.
This is not a substitute for a real HAOS/App restart or installation test.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps" / "sbc5_control_center"
EVALUATOR = APP / "ai_cooling_v5_2.py"


def load(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    return data


def evaluate(model: Path, status: Path, mirror: Path, telemetry: Path, grid: Path,
             temp_milli: int = 49000):
    command = [
        sys.executable, str(EVALUATOR), "step",
        "--model", str(model), "--status", str(status),
        "--mirror", str(mirror), "--telemetry", str(telemetry),
        "--require-private-telemetry",
        "--mode", "learning", "--control-mode", "hybrid",
        "--controller-action", "hold",
        "--temp-milli", str(temp_milli), "--target", "49.0",
        "--pwm", "43", "--baseline", "43",
        "--min-safe", "10", "--maximum", "100",
        "--assist-limit", "4", "--deadband", "0.75",
        "--min-samples", "30", "--grid-profile", str(grid),
    ]
    result = subprocess.run(
        command, capture_output=True, text=True, timeout=15, check=False
    )
    assert result.returncode == 0, (
        f"AI evaluator process failed: {result.returncode}\n"
        f"stdout={result.stdout[-2500:]}\nstderr={result.stderr[-2500:]}"
    )
    assert result.stdout.strip(), "AI evaluator did not return a control result"
    assert model.is_file() and status.is_file() and mirror.is_file()
    current = load(status)
    fields = result.stdout.splitlines()[-1].split("\t")
    assert len(fields) == 44, fields
    assert fields[20] == current["transfer_source"]
    return load(model), current


def main():
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        model = root / "ai_cooling_model.json"
        status = root / "ai_cooling_status.json"
        mirror = root / "ai_cooling_mirror.json"
        telemetry = root / "private_telemetry.json"
        grid = root / "grid.json"

        # Snapshot shaped like the trained low-workload state; use existing
        # regression fields and retain qualified EMA/history.
        seed = {
            "schema": 5,
            "created_epoch": int(time.time()) - 86400,
            "observations_total": 40072,
            "qualified_samples_total": 1169,
            "legacy_samples_total": 0,
            "bins": {
                "49.0|low": {
                    "observations": 40072,
                    "qualified_n": 1169,
                    "ema_pwm": 43.0,
                    "ema_dev": 1.1,
                    "last_qualified_cpu_load_percent": 12.0,
                    "last_cpu_load_percent": 12.0,
                    "last_pwm_percent": 43,
                    "last_temp_c": 49.0,
                },
            },
            "temperature_density": {},
            "workload_load_history": [],
            "last_training_sample_epoch": time.time(),
        }
        model.write_text(json.dumps(seed, ensure_ascii=False), encoding="utf-8")
        telemetry.write_text(json.dumps({
            "schema": 1,
            "sample_epoch": int(time.time()),
            "cpu_core_usage_percent": [10.0, 12.0, 11.0, 15.0],
            "load_1m": 0.36,
            "cpu_core_count": 4,
            "pmic_power_w": 5.5,
            "cpu_frequency_mhz": 2500,
        }), encoding="utf-8")
        telemetry.chmod(0o600)

        initial = hashlib.sha256(model.read_bytes()).hexdigest()
        first, first_status = evaluate(model, status, mirror, telemetry, grid)
        assert first["observations_total"] == seed["observations_total"]
        assert first["qualified_samples_total"] == seed["qualified_samples_total"]
        assert first["bins"]["49.0|low"]["qualified_n"] == 1169
        assert first["bins"]["49.0|low"]["ema_pwm"] == 43.0
        assert hashlib.sha256(model.read_bytes()).hexdigest() != initial
        assert first_status["observations_total"] == 40072
        assert isinstance(first_status["qualification_active_reasons"], list)
        assert type(first_status["qualification_window_ready"]) is bool
        assert first_status["qualification_observation_added"] is False


        # A new interpreter must read the state created by the previous process.
        second, second_status = evaluate(model, status, mirror, telemetry, grid)
        assert second["observations_total"] == 40072
        assert second["qualified_samples_total"] == 1169
        assert second["bins"]["49.0|low"]["qualified_n"] == 1169
        assert second["bins"]["49.0|low"]["ema_pwm"] == 43.0
        assert second_status["observations_total"] == 40072
        assert second_status["qualified_samples_total"] == 1169
        assert "hierarchical_v5" in second, "v5 learning state was not retained"

        # No reset or migration ran: the model persisted solely across process
        # shutdown/startup, as it should on the same /data filesystem.
        print("AI v5.2 full-process restart model persistence: PASS")

        # Replay the full evaluator with exactly two points per thermal window.
        # The gate uses unrounded errors even when the displayed mean is +2.00.
        for bucket, load_pct, previous, temp, gate in (
            ("medium", 40, 51.0, 51000, ""),
            ("medium", 40, 51.0, 51002, "W"),
            ("medium", 40, 48.0, 53000, "I"),
            ("medium", 40, 45.0, 45000, "WI"),
            ("high", 75, 53.0, 53000, "W"),
            ("high", 75, 54.0, 54000, "WI"),
        ):
            now = time.time()
            scenario = dict(second, workload_load_history=[], workload_bucket=bucket,
                            qualification_temp_history=[[now - 10, previous]])
            model.write_text(json.dumps(scenario), encoding="utf-8")
            telemetry.write_text(json.dumps(dict(load(telemetry), sample_epoch=int(now),
                                                  cpu_core_usage_percent=[load_pct] * 4)),
                                 encoding="utf-8")
            learned, info = evaluate(model, status, mirror, telemetry, grid, temp)
            source = info["transfer_source"]
            assert info["workload_bucket"] == bucket and "+qual[" in source
            assert info["qualification_temperature_window_ok"] == ("W" not in gate)
            assert info["qualification_temperature_instant_ok"] == ("I" not in gate)
            assert ("temperature" in info["qualification_active_reasons"]) == bool(gate)
            if gate:
                w = (previous + temp / 1000) / 2 - 49
                i = temp / 1000 - 49
                assert f"+temp[g={gate},w={w:+.2f},i={i:+.2f}]" in source, source
            else:
                assert "+temp[" not in source
            assert learned["qualified_samples_total"] == 1169
            assert info["output_pwm_percent"] == 43
        print("AI v5.2 temperature gate diagnostics: PASS")


if __name__ == "__main__":
    main()
