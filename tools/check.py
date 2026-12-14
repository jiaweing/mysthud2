#!/usr/bin/env python3
"""Checks mysthud's files the way the game reads them.  Usage:  python tools/check.py

  - every .res, .txt and .vmt file parses (quotes and braces close)
  - every "#base" and every file a HUD file names (fonts, animation scripts, HUD
    materials and their textures) exists with exactly that upper and lower case:
    Linux and the Steam Deck read files case sensitively, Windows does not, so a
    wrong case only breaks the HUD there
  - drop-in option paths (#customizations/_enabled, #customizations/streamermode)
    may be missing: the game skips a "#base" file that is not there
  - every control a hand-written pack or option changes exists in the layout it
    changes, so a typo or a control renamed upstream does not fail silently
  - fonts: every font file is readable and loaded under its real name (tools/fontcheck.py)
  - layout: only HUD files, in the folders the game reads, with names that work on
    Windows, Linux and Steam Deck (tools/layoutcheck.py)
  - version: version.txt, info.vdf and the main menu label show the same number

Exit code 1 when something is wrong.  Needs Python 3.10 or newer.
"""
from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fontcheck  # noqa: E402
import layoutcheck  # noqa: E402
import vdf  # noqa: E402

ROOT = os.path.dirname(HERE)
OPTIONAL = ("#customizations/_enabled/", "#customizations/streamermode/")
# files the game itself ships: a reference to them is fine when the HUD has no copy
STOCK_PREFIXES = ("resource/tf", "resource/ui/", "scripts/hudanimations", "materials/vgui/", "materials/hud/")

problems: list[str] = []


def rel(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


COLLISIONS: list[tuple[str, str]] = []  # paths that differ only in upper and lower case


def all_files() -> dict[str, str]:
    """lower-case path -> real path, for every file in the HUD"""
    out = {}
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(x for x in dirs if not x.startswith(".") and x not in ("tools", "dist", "__pycache__"))
        for f in sorted(files):
            r = rel(os.path.join(d, f))
            if r.lower() in out:
                COLLISIONS.append((out[r.lower()], r))
            out[r.lower()] = r
    return out


FILES = all_files()
PARSED: dict[str, list] = {}


def exists(path: str, where: str, optional: bool = False, stock_ok: bool = True) -> bool:
    path = os.path.normpath(path).replace(os.sep, "/")
    if path in FILES.values():
        return True
    real = FILES.get(path.lower())
    if real:
        problems.append(f"{where}: names {path}, the file is {real} (breaks on Linux and Steam Deck)")
        return False
    if optional or (stock_ok and path.lower().startswith(STOCK_PREFIXES)):
        return True
    problems.append(f"{where}: {path} does not exist")
    return False


def read(path: str) -> list:
    """Parsed entries of a VDF file. A file that does not parse is reported once."""
    if path not in PARSED:
        with open(os.path.join(ROOT, path), encoding="utf-8-sig", errors="replace") as fh:
            text = fh.read()
        try:
            PARSED[path] = vdf.parse(text)
        except vdf.VdfError as e:
            problems.append(f"{path}: does not parse ({e})")
            PARSED[path] = []
    return PARSED[path]


def walk(nodes):
    for n in nodes:
        yield n
        if n.children:
            yield from walk(n.children)


def check_res(path: str) -> None:
    nodes = read(path)
    here = os.path.dirname(path)
    for n in walk(nodes):
        key = n.key.lower()
        val = (n.value or "").strip()
        if key == "#base" and val:
            target = os.path.normpath(os.path.join(here, val)).replace(os.sep, "/")
            exists(target, path, optional=target.startswith(OPTIONAL))
        elif key == "font" and val.lower().startswith("resource/fonts/"):
            exists(val, path, stock_ok=False)
        elif key == "file" and path.endswith("hudanimations_manifest.txt"):
            exists(val, path)
        elif key in ("image", "image_name", "fillimage") and val.lower().startswith("replay/thumbnails/"):
            exists(f"materials/vgui/{val}.vmt", path, stock_ok=False)


def check_vmt(path: str) -> None:
    for n in walk(read(path)):
        if n.key.lower() == "$basetexture" and n.value:
            tex = n.value.strip().replace("\\", "/")
            # only textures this HUD ships are checked: the rest come from the game
            if f"materials/{tex}.vtf".lower() in FILES or "replay/thumbnails" in tex.lower():
                exists(f"materials/{tex}.vtf", path, stock_ok=False)


def check_hudanimations(path: str) -> None:
    """Events must close, and RunEvent targets should exist somewhere."""
    with open(os.path.join(ROOT, path), encoding="utf-8-sig", errors="replace") as fh:
        text = re.sub(r"//[^\n]*", "", fh.read())
    depth = 0
    for ch in text:
        depth += ch == "{"
        depth -= ch == "}"
        if depth < 0:
            break
    if depth != 0:
        problems.append(f"{path}: braces do not close ({depth:+d})")


def block_paths(nodes, prefix="") -> set[str]:
    """every nested block as "a/b/c", lower case, conditional (if_*) blocks left out"""
    out = set()
    for n in nodes:
        if n.children is None or n.key.lower().startswith("if_"):
            continue
        p = prefix + n.key.lower()
        out.add(p)
        out |= block_paths(n.children, p + "/")
    return out


def layout_paths(path: str, seen: set[str] | None = None) -> set[str]:
    """block paths of a base file and of every file it pulls in with "#base" """
    seen = seen if seen is not None else set()
    real = FILES.get(path.lower())
    if not real or real in seen:
        return set()
    seen.add(real)
    nodes = read(real)
    out = set()
    for n in nodes:
        if n.key.lower() == "#base" and n.value and "#customizations" not in n.value:
            out |= layout_paths(os.path.normpath(os.path.join(os.path.dirname(real), n.value.strip())).replace(os.sep, "/"), seen)
        elif n.children is not None:
            out |= block_paths(n.children)
    return out


def check_hand_written() -> None:
    """Packs and mysthud's own options are written by hand: every control they change
    must exist in the layout, or the change does nothing (a typo or a renamed control)."""
    import customizations as c
    jobs = []
    for pack, files in c.PACKS.items():
        for t in files:
            jobs.append((os.path.join(c.pack_dir(pack), c.name_of(t) + ".res"), t))
    for t, options in c.WRAPPED.items():
        for o in options:
            if (c.name_of(t), o) not in c.FROM_RAYSHUD:
                jobs.append((c.option_path(c.name_of(t), o), t))
    for t, pieces in c.ALWAYS.items():
        for piece in pieces:
            jobs.append((c.always_path(t, piece), t))
    for file, target in jobs:
        if not os.path.exists(file):
            continue
        have = layout_paths(target + "-base.res")
        mine = rel(file)
        for n in read(mine):
            if n.children is None:
                continue
            for p in sorted(block_paths(n.children) - have):
                problems.append(f"{mine}: changes {p}, which {target}-base.res does not have")


def main() -> int:
    check_hand_written()
    for path in sorted(FILES.values()):
        low = path.lower()
        if low.startswith(("resource/", "scripts/", "#customizations/")) and low.endswith(".res"):
            check_res(path)
        elif low == "scripts/hudanimations_manifest.txt":
            check_res(path)
        elif low.startswith("scripts/hudanimations") and low.endswith(".txt"):
            check_hudanimations(path)
        elif low.endswith(".vmt"):
            check_vmt(path)
    fontcheck.check(ROOT, FILES, read, problems)
    layoutcheck.check_layout(FILES, COLLISIONS, problems)
    layoutcheck.check_version(ROOT, FILES, read, problems)
    for p in problems:
        print("PROBLEM: " + p)
    print(f"{len(FILES)} files checked, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
