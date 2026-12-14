#!/usr/bin/env python3
"""Prints the notes of a release with the install steps, the SHA256 of the zip and the
screenshots added below the changelog.  Usage:  python tools/release_notes.py v1.2.3

Run by .github/workflows/ci.yml after tools/build.py, with the release's tag checked out.
The changelog above the added part is the one release-please wrote: it is read from the
release with the gh command and kept as it is.  Running it again replaces the added part.
Screenshots are the .png and .jpg files in .github/screenshots, in name order.
Needs Python 3.10 or newer.
"""
from __future__ import annotations

import os
import subprocess
import sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!-- mysthud-install -->"
SHOTS = ".github/screenshots"


def added_part(repo: str, tag: str, digest: str) -> str:
    files = f"https://github.com/{repo}/releases/download/{tag}"
    lines = [
        MARK,
        "## Install",
        "",
        f"1. Download [mysthud.zip]({files}/mysthud.zip).",
        "2. Make a folder named `mysthud` in `tf/custom` and extract the zip into it. "
        "`info.vdf` then sits at `tf/custom/mysthud/info.vdf`.",
        "3. Restart your game.",
        "",
        "SHA256 of `mysthud.zip`, also in "
        f"[mysthud.zip.sha256]({files}/mysthud.zip.sha256)",
        "",
        "```",
        digest,
        "```",
    ]
    folder = os.path.join(ROOT, SHOTS)
    shots = sorted(f for f in os.listdir(folder) if f.lower().endswith((".png", ".jpg", ".jpeg"))) if os.path.isdir(folder) else []
    if shots:
        lines += ["", "## Screenshots", ""]
        for name in shots:
            title = os.path.splitext(name)[0].replace("-", " ").replace("_", " ")
            lines.append(f"![{title}](https://raw.githubusercontent.com/{repo}/{tag}/{SHOTS}/{quote(name)})")
    return "\n".join(lines) + "\n"


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    tag = sys.argv[1]
    repo = os.environ["GH_REPO"]
    with open(os.path.join(ROOT, "dist", "mysthud.zip.sha256"), encoding="ascii") as fh:
        digest = fh.read().split()[0]
    body = subprocess.run(
        ["gh", "release", "view", tag, "--json", "body", "--jq", ".body"],
        check=True, capture_output=True, text=True, encoding="utf-8",
    ).stdout
    changelog = body.split(MARK, 1)[0].rstrip()
    sys.stdout.write((changelog + "\n\n" if changelog else "") + added_part(repo, tag, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
