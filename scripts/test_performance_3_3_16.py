#!/usr/bin/env python3
"""Offline tests of the shipped PMIC, AI persistence and HA coordinator paths."""
from __future__ import annotations

import asyncio
from contextlib import redirect_stderr, redirect_stdout
import importlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from types import ModuleType, SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps/sbc5_control_center"
NATIVE = ROOT / "custom_components/sbc5_control_center"
sys.path.insert(0, str(APP))
import ai_cooling_v5_2 as ai


def test_pmic():
    shell = (APP / "run_legacy.sh").read_text()
    start = shell.index('  for rail in "${!currents[@]}"')
    end = shell.index('  if [ "$SYS_INPUT_VOLTAGE_V" != "null" ]', start)
    # Exercise the actual production code, including its rounding and JSON sort.
    script = r"""
set -eu -o pipefail
measure() {
  local read_epoch=1234 SYS_PMIC_AVAILABLE=false SYS_PMIC_POWER_W=null SYS_PMIC_RAILS_JSON='[]'
  local -a items=()
""" + shell[start:end] + r"""
  printf '%s|%s|%s\n' "$SYS_PMIC_AVAILABLE" "$SYS_PMIC_POWER_W" "${SYS_PMIC_RAILS_JSON//$'\n'/}"
}
declare -A currents=([incomplete]=2.1) volts=([EXT5V]=5.1)
measure
currents[VDD_CORE]=1.500000; volts[VDD_CORE]=0.800000
currents[A]=0.123456; volts[A]=1.345678
currents[B]=0.000000; volts[B]=0.8
measure
"""
    rows = subprocess.check_output(["bash", "-c", script], text=True, timeout=10).splitlines()
    assert rows[0] == "false|null|[]", rows
    available, watts, data = rows[1].split("|")
    assert available == "true" and watts == "1.366", rows
    rails = json.loads(data)
    assert [v["rail"] for v in rails] == ["A", "B", "VDD_CORE"]
    assert [v["power_w"] for v in rails] == [0.16613, 0, 1.2], rails
    assert rails[0]["current_a"] == 0.123456 and rails[0]["voltage_v"] == 1.345678


def test_ai(folder):
    model, status, mirror, telemetry = (folder / f"{n}.json" for n in ("model", "status", "mirror", "input"))
    args = ["ai_cooling.py", "step", "--model", str(model), "--status", str(status),
            "--mirror", str(mirror), "--telemetry", str(telemetry), "--require-private-telemetry",
            "--mode", "assist", "--control-mode", "automatic", "--controller-action", "hold",
            "--temp-milli", "50200", "--target", "49", "--pwm", "61", "--baseline", "61",
            "--min-safe", "20", "--maximum", "100", "--assist-limit", "5",
            "--deadband", "0.75", "--min-samples", "30"]
    targets = (model, status, mirror)
    def step(i, fail=None):
        now = 1780000000 + i * 10
        telemetry.write_text(json.dumps({"schema": 1, "sample_epoch": now, "cpu_core_usage_percent": [40]*4,
                                         "load_1m": 0.6, "cpu_core_count": 4}))
        telemetry.chmod(0o600)
        writes, output = [], io.StringIO()
        replace = os.replace
        def install(src, dst):
            if Path(dst) == fail:
                raise OSError("simulated storage error")
            if Path(dst) in targets:
                writes.append(Path(dst))
            replace(src, dst)
        with patch.object(sys, "argv", args), patch("time.time", new=lambda: now), \
                patch.object(os, "replace", new=install), redirect_stdout(output), redirect_stderr(io.StringIO()):
            assert ai.main() == 0
        return writes, output.getvalue().strip().split("\t")

    with patch.object(ai.effectiveness, "STATE_PATH", folder / "effect.json"):
        for i in range(4):
            writes, fields = step(i)
            assert writes == list(targets) and len(fields) == 44
            assert status.read_bytes() == mirror.read_bytes()
            assert json.loads(status.read_text())["transfer_source"] == fields[20]
        previous = model.read_bytes()
        try:
            step(4, model)
        except OSError:
            pass
        else:
            raise AssertionError("model write failure was hidden")
        assert model.read_bytes() == previous and not list(folder.glob("*.tmp"))
        writes, fields = step(4, mirror)
        assert writes == [model, status] and len(fields) == 44
        assert step(5)[0] == list(targets) and status.read_bytes() == mirror.read_bytes()

        def broken(m, s, fields):
            m["invalid_partial_update"] = s["invalid_partial_update"] = True
            raise ValueError("simulated finalizer failure")
        with patch.object(ai.base, "_apply_hierarchical_step", new=broken):
            writes, fields = step(6)
        assert len(fields) == 14 and writes[:2] == [model, status]
        assert all("invalid_partial_update" not in json.loads(p.read_text()) for p in (model, status))
        assert len(step(7)[1]) == 44


def load_coordinator():
    def module(name, **attrs):
        result = ModuleType(name)
        result.__dict__.update(attrs)
        sys.modules[name] = result

    class Coordinator:
        def __class_getitem__(cls, key):
            return cls
        def __init__(self, hass, logger, **kwargs):
            self.hass = hass

    module("homeassistant.config_entries", ConfigEntry=object)
    module("homeassistant.core", HomeAssistant=object)
    module("homeassistant.helpers.update_coordinator", DataUpdateCoordinator=Coordinator)
    module("test_sbc5", __path__=[str(NATIVE)])
    module("test_sbc5.const", APP_VERSION="test", DOMAIN="sbc5_control_center")
    return importlib.import_module("test_sbc5.coordinator")


async def test_coordinator():
    mod = load_coordinator()
    reader = sys.modules["test_sbc5.telemetry"]
    shell = (APP / "run_legacy.sh").read_text()
    start = shell.index("'{schema:11,sample_epoch:")
    payload = dict.fromkeys(re.findall(r"([a-z0-9_]+):\$", shell[start:shell.index("}'", start)]))
    payload.update(cpu_temperature=50, fan_level=50, fan_max_level=100, fan_pwm=128, fan_rpm=5000)
    with patch.object(reader, "_read_local_system_metrics", return_value={"hostname": "fallback"}) as local:
        reader._snapshot_from_payload(payload, source="fixture", age=0)
        local.assert_not_called()
        del payload["hostname"], payload["memory_total_mb"]
        assert reader._snapshot_from_payload(payload, source="fixture", age=0).hostname == "fallback"
        local.assert_called_once()

    tasks = []
    def add_task(hass, coro, name):
        tasks.append(asyncio.create_task(coro, name=name))
        return tasks[-1]
    unblock = asyncio.Event()
    calls = []
    async def executor(fn, *args):
        if fn is mod.read_shared_telemetry:
            return "fresh"
        if fn is mod.fetch_download_counts:
            calls.append(fn)
            await unblock.wait()
            if len(calls) == 2:
                raise TimeoutError("offline")
            return {"app": 11, "hacs": 4}
        assert fn is mod._read_ethernet_health
        return {}
    hass = SimpleNamespace(states={}, async_add_executor_job=executor)
    c = mod.SBC5Coordinator(hass, SimpleNamespace(async_create_background_task=add_task))
    first = await asyncio.wait_for(c._async_update_data(), 2)
    assert first.telemetry == "fresh" and first.release_downloads["app"] is None
    await c._async_update_data()
    assert len(tasks) == 1
    unblock.set()
    await tasks[0]
    assert (await c._async_update_data()).release_downloads == {"app": 11, "hacs": 4}
    c._downloads_refresh_at = 0
    await c._async_update_data()
    await tasks[-1]
    assert len(tasks) == 2 and c._release_downloads == {"app": 11, "hacs": 4}
    unblock.clear()
    c._downloads_refresh_at = 0
    await c._async_update_data()
    await asyncio.sleep(0)
    tasks[-1].cancel()
    await asyncio.gather(tasks[-1], return_exceptions=True)
    assert tasks[-1].cancelled() and c._release_downloads == {"app": 11, "hacs": 4}


if __name__ == "__main__":
    test_pmic()
    with tempfile.TemporaryDirectory() as work:
        test_ai(Path(work))
    asyncio.run(test_coordinator())
    print("Batched PMIC, AI persistence, lazy telemetry and counter isolation PASS")
