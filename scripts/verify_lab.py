#!/usr/bin/env python3
"""Static acceptance checks for Game Feel Lab V1.

Reads the shipped HTML and recipe JSON. Does not launch a browser.
Run from the repository root:

    python3 scripts/verify_lab.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = [ROOT / "index.html", ROOT / "game_feel_lab.html"]
RECIPE_DIR = ROOT / "assets" / "recipes"

RANGES = {
    "hitStop": (0, 200),
    "shakeAmp": (0, 30),
    "shakeDecay": (0.70, 0.96),
    "hitFlash": (0, 120),
    "knockback": (0, 100),
    "particleCount": (0, 60),
    "particleSpeed": (2, 20),
    "baseFreq": (40, 300),
    "noiseMix": (0, 100),
    "pitchVar": (0, 30),
}
WAVEFORMS = {"sine", "triangle", "sawtooth", "square"}
REQUIRED_IDS = [
    "stage-canvas",
    "hud-combo",
    "hud-fps",
    "hud-hitstop-badge",
    "hud-active-label",
    "param-hitStop",
    "param-shakeAmp",
    "param-shakeDecay",
    "param-hitFlash",
    "param-knockback",
    "param-particleCount",
    "param-particleSpeed",
    "param-audioEnabled",
    "param-baseFreq",
    "param-noiseMix",
    "param-pitchVar",
    "json-modal",
    "json-textarea",
    "json-error",
    "btn-slot-a",
    "btn-slot-b",
    "btn-auto-combo",
]
REQUIRED_SNIPPETS = [
    "https://cdn.tailwindcss.com",
    "function playImpactSound",
    "function triggerAttack",
    "function applyPreset",
    "function switchSlot",
    "function saveToSlot",
    "function copyRecipeJSON",
    "function importRecipeJSON",
    "function toggleAutoCombo",
    "AudioContext",
    "createOscillator",
    "createBiquadFilter",
    "e.code === 'Space'",
    "e.key === 'j'",
    "e.key === 'k'",
    "e.key === '1'",
    "e.key === '2'",
    "localStorage",  # expected ABSENT; checked separately
]
ABSENT_SNIPPETS = [
    "localStorage",
    "sessionStorage",
    "URLSearchParams",
    "fetch(",
    "XMLHttpRequest",
]


class CheckError(Exception):
    pass


def fail(message: str) -> None:
    raise CheckError(message)


def extract_presets(html: str) -> dict:
    match = re.search(r"const PRESETS = (\{.*?\});\s*\n\s*// 当前生效", html, re.S)
    if not match:
        fail("Could not find PRESETS object in HTML")
    raw = match.group(1)
    raw = re.sub(r"(\w+):", r'"\1":', raw)
    raw = raw.replace("'", '"')
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(f"PRESETS is not parseable JSON after normalization: {exc}")


def check_html_pair() -> str:
    texts = []
    for path in HTML_FILES:
        if not path.is_file():
            fail(f"Missing {path.name}")
        texts.append(path.read_text(encoding="utf-8"))
    if texts[0] != texts[1]:
        fail("index.html and game_feel_lab.html are not identical")
    return texts[0]


def check_dom_and_runtime(html: str) -> None:
    for element_id in REQUIRED_IDS:
        if f'id="{element_id}"' not in html:
            fail(f"Missing DOM id #{element_id}")
    for snippet in REQUIRED_SNIPPETS:
        if snippet == "localStorage":
            continue
        if snippet not in html:
            fail(f"Missing runtime snippet: {snippet}")
    for snippet in ABSENT_SNIPPETS:
        if snippet in html:
            fail(f"Unexpected persistence/network API present: {snippet}")
    if "min=\"0\" max=\"200\"" not in html:
        fail("hitStop slider range 0-200 not found")
    if "min=\"40\" max=\"300\"" not in html:
        fail("baseFreq slider range 40-300 not found")
    if "isHeavy ? 1.35 : 1.0" not in html:
        fail("Heavy attack multiplier 1.35 not found")


def check_recipe(name: str, recipe: dict) -> None:
    required = [
        "name",
        "hitStop",
        "shakeAmp",
        "shakeDecay",
        "hitFlash",
        "knockback",
        "particleCount",
        "particleSpeed",
        "audioEnabled",
        "waveform",
        "baseFreq",
        "noiseMix",
        "pitchVar",
    ]
    missing = [key for key in required if key not in recipe]
    if missing:
        fail(f"{name} missing fields: {missing}")
    if recipe["waveform"] not in WAVEFORMS:
        fail(f"{name} has invalid waveform {recipe['waveform']!r}")
    if not isinstance(recipe["audioEnabled"], bool):
        fail(f"{name} audioEnabled must be boolean")
    for key, (lo, hi) in RANGES.items():
        value = recipe[key]
        if not isinstance(value, (int, float)):
            fail(f"{name}.{key} is not numeric")
        if value < lo or value > hi:
            fail(f"{name}.{key}={value} outside [{lo}, {hi}]")


def check_presets_match_files(presets: dict) -> None:
    expected_keys = {"cotton", "musou", "souls", "arcade"}
    if set(presets) != expected_keys:
        fail(f"Unexpected preset keys: {sorted(presets)}")
    for key, preset in presets.items():
        check_recipe(f"PRESETS.{key}", preset)
        path = RECIPE_DIR / f"{key}.json"
        if not path.is_file():
            fail(f"Missing recipe file {path.relative_to(ROOT)}")
        exported = json.loads(path.read_text(encoding="utf-8"))
        if exported != preset:
            fail(f"{path.name} does not match PRESETS.{key}")
    hammer = json.loads((ROOT / "docs" / "hammer.json").read_text(encoding="utf-8"))
    if hammer != presets["souls"]:
        fail("docs/hammer.json does not match PRESETS.souls")


def check_assets() -> None:
    required = [
        ROOT / "assets" / "logo.svg",
        ROOT / "assets" / "screenshot-lab-default.png",
        ROOT / "assets" / "screenshot-hit-demo.png",
        ROOT / "assets" / "screenshot-ab-slots.png",
        ROOT / "assets" / "screenshot-json-modal.png",
        ROOT / "README.md",
        ROOT / "打击感实验室-V1.0-MVP需求文档.md",
        ROOT / "打击感实验室-V2.0-自然语言转打击感参数.md",
    ]
    for path in required:
        if not path.is_file():
            fail(f"Missing {path.relative_to(ROOT)}")
    logo = (ROOT / "assets" / "logo.svg").read_text(encoding="utf-8")
    if "<svg" not in logo:
        fail("assets/logo.svg is not an SVG document")


def main() -> int:
    checks = []
    try:
        html = check_html_pair()
        checks.append("index.html 与 game_feel_lab.html 内容一致")
        check_dom_and_runtime(html)
        checks.append("关键 DOM、快捷键、音效与导入导出函数齐全")
        presets = extract_presets(html)
        check_presets_match_files(presets)
        checks.append("四套预设与 assets/recipes、docs/hammer.json 一致且落在合法区间")
        check_assets()
        checks.append("Logo、实机截图、README 与两份 PRD 文件存在")
    except CheckError as exc:
        print(f"FAIL  {exc}")
        return 1

    print("Game Feel Lab static verification")
    for item in checks:
        print(f"PASS  {item}")
    print("All static checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
