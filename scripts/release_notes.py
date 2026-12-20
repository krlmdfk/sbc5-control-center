#!/usr/bin/env python3
"""The App owns one bilingual history. Both GitHub Releases use one section."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "RELEASE_NOTES.md"
BASE = "https://github.com/krlmdfk/sbc5-control-center"
HEADING = re.compile(r"^## (\d+\.\d+\.\d+)$", re.M)
CHANNELS = {"field_test": "Field-test", "stable": "Stable", "candidate": "Candidate"}


def entries(text: str) -> dict[str, str]:
    headings = list(HEADING.finditer(text))
    if not headings or len(headings) != len(re.findall(r"^## ", text, re.M)):
        raise ValueError("Missing or invalid release heading")
    result = {}
    previous = None
    for i, heading in enumerate(headings):
        version = heading[1]
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        block = text[heading.start():end].rstrip() + "\n"
        if version in result or re.findall(r"^### (.+)$", block, re.M) != ["English", "Polski"]:
            raise ValueError(f"Duplicate or incomplete release {version}")
        number = tuple(map(int, version.split(".")))
        if previous is not None and number >= previous:
            raise ValueError(f"Unordered release {version}")
        if not re.match(r"^## [^\n]+\n\n\*\*(?:Field-test|Stable|Candidate)\*\* · \d{4}-\d{2}-\d{2} · ", block):
            raise ValueError(f"Missing date or channel for {version}")
        if any(not part.strip() for part in re.split("^### (?:English|Polski)$", block, flags=re.M)[1:]):
            raise ValueError(f"Empty translation for {version}")
        result[version] = block
        previous = number
    return result


def channel(body: str) -> str:
    return body.splitlines()[2].split(" · ")[0].strip("*")


def current(version: str, root: Path = ROOT) -> str:
    history = entries((root / NAME).read_text(encoding="utf-8"))
    if next(iter(history)) != version:
        raise ValueError(f"Expected {version} at the top of {NAME}")
    return history[version]


def header(version: str, date: str, channel: str) -> str:
    labels = [f"**{CHANNELS[channel]}**", date]
    labels.append(f"[App]({BASE}/releases/tag/{version})")
    labels.append(f"[HACS]({BASE}-integration/releases/tag/{version})")
    return f"## {version}\n\n" + " · ".join(labels)


def prepend(version: str, date: str, channel: str, sections: dict[str, list[str]],
            root: Path = ROOT) -> None:
    path = root / NAME
    text = path.read_text(encoding="utf-8")
    history = entries(text)
    if tuple(map(int, version.split("."))) <= tuple(map(int, next(iter(history)).split("."))):
        raise ValueError("Release notes must advance the version")
    parts = [header(version, date, channel)]
    for language in ("English", "Polski"):
        lines = list(dict.fromkeys(" ".join(line.split()) for line in sections[language] if line.strip()))
        if not lines:
            raise ValueError(f"Missing {language} release notes")
        parts.extend(["### " + language, "\n".join("- " + line for line in lines)])
    pos = HEADING.search(text).start()
    updated = text[:pos] + "\n\n".join(parts) + "\n\n" + text[pos:]
    parsed = entries(updated)
    if parsed.pop(version, None) is None or parsed != history:
        raise ValueError("Release notes history changed unexpectedly")
    path.write_text(updated, encoding="utf-8")


def sync(dest: Path, version: str) -> None:
    source = (ROOT / NAME).read_bytes()
    history = entries(source.decode("utf-8"))
    if next(iter(history)) != version:
        raise ValueError("The prepared App version and notes differ")
    target = dest / NAME
    if target.exists():
        for key, block in entries(target.read_text(encoding="utf-8")).items():
            if key != version and history.get(key) != block:
                raise ValueError(f"Unmerged HACS release notes for {key}")
    target.write_bytes(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--historical", action="store_true", help="Allow a specific archived version")
    args = parser.parse_args()
    body = (entries((ROOT / NAME).read_text(encoding="utf-8"))[args.version]
            if args.historical else current(args.version))
    if args.output:
        if args.output.resolve() == ROOT / NAME:
            parser.error("Refusing to overwrite the shared history")
        args.output.write_text(body, encoding="utf-8")
    else:
        print(body, end="")
