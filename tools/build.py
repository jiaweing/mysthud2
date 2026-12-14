#!/usr/bin/env python3
"""Builds the release zip.  Usage:  python tools/build.py [--out DIR]

  dist/mysthud.zip         the HUD's files at the top level of the zip (info.vdf, resource,
                           scripts, ...), so it extracts straight into tf/custom/mysthud with
                           no folder in between
  dist/mysthud.zip.sha256  its SHA256, in the format sha256sum --check reads

Left out of the zip: the repository's own files (README, tools, .github) and rayshud's option
sources in resource/ui/#customizations, which only tools/customizations.py reads.

Only files git tracks are packed, in sorted order and with the commit's time stamp, so one
commit always gives the same list of files.  Before the zip is written to dist it is unpacked
and tools/check.py runs on the unpacked folder: what ships is what was checked.
Needs Python 3.10 or newer.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import layoutcheck  # noqa: E402

ROOT = os.path.dirname(HERE)
NAME = "mysthud.zip"


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", ROOT, *args], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def tracked_files() -> list[str]:
    return sorted(p for p in git("ls-files", "-z").split("\0") if p and os.path.isfile(os.path.join(ROOT, p)))


def commit_time() -> tuple[int, int, int, int, int, int]:
    """Time of the commit in UTC, as the zip stores it (a zip cannot hold a date before 1980)."""
    stamp = time.gmtime(int(git("log", "-1", "--format=%ct").strip()))
    return (max(stamp.tm_year, 1980), stamp.tm_mon, stamp.tm_mday, stamp.tm_hour, stamp.tm_min, stamp.tm_sec)


def write_zip(target: str, files: list[str]) -> None:
    when = commit_time()
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            entry = zipfile.ZipInfo(path, when)
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3  # Unix, so the mode below is read
            entry.external_attr = 0o100644 << 16
            with open(os.path.join(ROOT, path), "rb") as fh:
                z.writestr(entry, fh.read(), compresslevel=9)


def verify(target: str, files: list[str], work: str) -> None:
    """Unpack the zip the way a player does and run the checker on the result."""
    with zipfile.ZipFile(target) as z:
        broken = z.testzip()
        if broken:
            sys.exit(f"{NAME}: {broken} is damaged")
        if z.namelist() != files:
            sys.exit(f"{NAME}: holds other files than the ones packed")
        hud = os.path.join(work, "tf", "custom", "mysthud")
        z.extractall(hud)
    if not os.path.isfile(os.path.join(hud, "info.vdf")):
        sys.exit(f"{NAME}: info.vdf is not at the top level of the zip")
    shutil.copytree(HERE, os.path.join(hud, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
    done = subprocess.run([sys.executable, os.path.join(hud, "tools", "check.py")], capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"{NAME}: the unpacked HUD does not pass tools/check.py\n{done.stdout}{done.stderr}")
    print("unpacked zip: " + done.stdout.strip().splitlines()[-1])


def main() -> int:
    args = sys.argv[1:]
    out = os.path.abspath(args[args.index("--out") + 1]) if "--out" in args else os.path.join(ROOT, "dist")
    files = [p for p in tracked_files() if layoutcheck.shipped(p)]
    with tempfile.TemporaryDirectory() as work:
        built = os.path.join(work, NAME)
        write_zip(built, files)
        verify(built, files, work)
        os.makedirs(out, exist_ok=True)
        shutil.copyfile(built, os.path.join(out, NAME))
    with open(os.path.join(out, NAME), "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(os.path.join(out, NAME + ".sha256"), "w", encoding="ascii", newline="\n") as fh:
        fh.write(f"{digest}  {NAME}\n")
    with open(os.path.join(ROOT, "version.txt"), encoding="utf-8") as fh:
        version = fh.read().strip()
    size = os.path.getsize(os.path.join(out, NAME))
    print(f"mysthud {version}: {len(files)} files, {size / 1e6:.1f} MB, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
