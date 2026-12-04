#!/usr/bin/env python3
"""Ensure fixed dark card backgrounds have local readable foregrounds in both exports."""
import json
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "local_apps/sbc5_control_center"
PAIRS = [
    (APP / "dashboard_card.json", ROOT / "dashboard/sbc5_control_center_diagnostics_card.yaml"),
    (APP / "update_status_card.json", ROOT / "dashboard/update_status_card.yaml"),
]
COLORS = {
    "--primary-text-color": "#F1F5F9",
    "--secondary-text-color": "#CBD5E1",
    "--card-primary-color": "#F1F5F9",
    "--card-secondary-color": "#CBD5E1",
    "--tile-primary-text-color": "#F1F5F9",
    "--tile-secondary-text-color": "#CBD5E1",
}
def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)

def check(root):
    count = 0
    for card in walk(root):
        style = card.get("card_mod", {}).get("style", "")
        if not isinstance(style, str):
            continue
        for body in re.findall(r"(?m)^\s*ha-card\s*\{([^{}]*)\}", style):
            if not re.search(r"\bbackground\s*:\s*(?:rgba?\(|(?:linear|radial)-gradient\()", body):
                continue
            count += 1
            for key, value in COLORS.items():
                assert f"{key}: {value};" in body, (card.get("type"), key)
        if "background: transparent;" in style:
            assert "--card-primary-color: #F1F5F9;" not in style, "Transparent sections must inherit the HA theme"
        if card.get("type") == "custom:apexcharts-card":
            apex = card["apex_config"]
            assert apex["chart"]["foreColor"] == "#CBD5E1"
            assert apex["legend"]["labels"]["colors"] == "#CBD5E1"
            assert apex["tooltip"]["theme"] == "dark"
    return count

def main():
    for json_path, yaml_path in PAIRS:
        json_count = check(json.loads(json_path.read_text(encoding="utf-8")))
        yaml_count = check(yaml.safe_load(yaml_path.read_text(encoding="utf-8")))
        assert json_count == yaml_count and json_count > 0, (json_path, json_count, yaml_count)
        print(f"{json_path.name}: {json_count} dark cards checked in both formats")


if __name__ == "__main__":
    main()
