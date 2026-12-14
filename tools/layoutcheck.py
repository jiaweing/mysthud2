"""Layout and version checks for tools/check.py.

  - the HUD folder holds only HUD files, in the folders the game reads: layouts, schemes, fonts,
    materials and sounds.  No programs, scripts or libraries, nothing an anti-cheat could object to
  - file names work on Windows, Linux and Steam Deck alike
  - the version is one number: version.txt, info.vdf, the main menu label and the release record
"""
from __future__ import annotations

import json
import os
import re

# top-level folder -> file types that belong in it
ALLOWED = {
    "#customizations": {".res", ".txt"},
    "cfg": {".cfg", ".rc"},
    "materials": {".vmt", ".vtf"},
    "resource": {".res", ".txt", ".ttf", ".dat"},
    "scripts": {".res", ".txt", ".png"},
    "sound": {".mp3", ".wav", ".cache"},
}
# files at the top of the HUD folder that the release zip ships
SHIPPED_FILES = {"info.vdf", "version.txt"}
# files at the top that belong to the repository only
REPO_FILES = {
    "README.md", "CHANGELOG.md", "release-please-config.json", ".release-please-manifest.json",
    ".gitattributes", ".gitignore",
}
REQUIRED = (
    "info.vdf", "version.txt", "resource/clientscheme.res", "resource/ui/mainmenuoverride.res",
    "resource/ui/mainmenuoverride-version.res", "scripts/hudlayout.res",
)
# rayshud's own option variants: the source for tools/customizations.py, not read by the game
OPTION_SOURCES = "resource/ui/#customizations/"

UI_VERSION = "3"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
BAD_CHARS = re.compile(r'[<>:"|?*\\\x00-\x1f]')
RESERVED = re.compile(r"^(con|prn|aux|nul|com[1-9]|lpt[1-9])(\..*)?$", re.I)
# Windows stops at 260 characters; the path of tf/custom/mysthud in a default Steam library takes about 80
MAX_PATH = 180


def shipped(path: str) -> bool:
    """True for a file the release zip holds."""
    top = path.split("/", 1)[0]
    if "/" not in path:
        return path in SHIPPED_FILES
    return top in ALLOWED and not path.lower().startswith(OPTION_SOURCES)


def check_layout(files: dict[str, str], collisions: list[tuple[str, str]], problems: list[str]) -> None:
    for a, b in collisions:
        problems.append(f"{a} and {b} differ only in upper and lower case: Windows keeps one of them")
    for path in sorted(files.values()):
        top, _, rest = path.partition("/")
        if not rest:
            if path not in SHIPPED_FILES | REPO_FILES:
                problems.append(f"{path}: not a HUD file, and not one of the repository's own files")
        elif top not in ALLOWED:
            problems.append(f"{path}: {top} is not a folder the game reads from a HUD")
        elif os.path.splitext(path)[1].lower() not in ALLOWED[top]:
            kinds = " ".join(sorted(ALLOWED[top]))
            problems.append(f"{path}: not a HUD file, {top} holds only {kinds}")
        for part in path.split("/"):
            if BAD_CHARS.search(part) or RESERVED.match(part) or part != part.strip() or part.endswith("."):
                problems.append(f"{path}: Windows cannot store the name {part!r}")
        if len(path) > MAX_PATH:
            problems.append(f"{path}: path is {len(path)} characters, over {MAX_PATH} it can break on Windows")
    for path in REQUIRED:
        if path not in files.values():
            problems.append(f"{path} is missing")


def value_at(nodes, *keys: str) -> str | None:
    """Value at a path of keys under the file's root block, keys in any case."""
    level = nodes[0].children if nodes and nodes[0].children is not None else []
    for i, key in enumerate(keys):
        node = next((n for n in level if n.key.lower() == key.lower()), None)
        if node is None:
            return None
        if i == len(keys) - 1:
            return node.value
        level = node.children or []
    return None


def check_version(root: str, files: dict[str, str], parse, problems: list[str]) -> None:
    """files: lower-case path -> real path.  parse(path) -> parsed nodes of a VDF file."""
    if "version.txt" not in files or "info.vdf" not in files:
        return  # reported as missing by check_layout
    with open(os.path.join(root, "version.txt"), encoding="utf-8") as fh:
        version = fh.read().strip()
    if not SEMVER.match(version):
        problems.append(f"version.txt: {version!r} is not a version like 1.2.3")
        return
    info = parse("info.vdf")
    if value_at(info, "ui_version") != UI_VERSION:
        problems.append(f'info.vdf: "ui_version" must be "{UI_VERSION}", or the game does not load the HUD')
    if value_at(info, "version") != version:
        problems.append(f'info.vdf: "version" is {value_at(info, "version")!r}, version.txt says {version}')
    label = "resource/ui/mainmenuoverride-version.res"
    if label in files:
        text = value_at(parse(label), "VersionLabel", "labelText")
        if text != "v" + version:
            problems.append(f"{label}: the main menu shows {text!r}, version.txt says {version}")
    record = os.path.join(root, ".release-please-manifest.json")
    if os.path.exists(record):
        try:
            with open(record, encoding="utf-8") as fh:
                released = json.load(fh).get(".")
        except (ValueError, AttributeError) as e:
            problems.append(f".release-please-manifest.json: does not parse ({e})")
            return
        if released is not None and released != version:
            problems.append(f".release-please-manifest.json: last release is {released}, version.txt says {version}")
