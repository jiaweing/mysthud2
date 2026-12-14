"""Font checks for tools/check.py.

  - every font file in resource/fonts is a readable TrueType or OpenType font
  - a scheme loads it ("CustomFontFiles"), under the family name the font file itself carries:
    the game asks for a font by that name, and a wrong name silently gives the fallback font
  - every font name a scheme uses is a font the HUD loads or one the game or system has
"""
from __future__ import annotations

import os
import struct

FONT_DIR = "resource/fonts/"
SFNT_MAGIC = (b"\x00\x01\x00\x00", b"OTTO", b"true")
REQUIRED_TABLES = ("cmap", "head", "hhea", "hmtx", "maxp", "name")
# Fonts that come with the game or the system. A scheme may use them without loading a file.
STOCK_FONTS = {
    "arial", "arial black", "buttons", "buttonssc", "courier new", "georgia", "halflife2",
    "helvetica", "helvetica bold", "lucida console", "marlett", "tahoma", "team fortress",
    "tfd", "trebuchet ms", "verdana", "verdana bold", "verdana bold italic", "verdana italic",
}


class FontError(Exception):
    pass


def family_names(data: bytes) -> set[str]:
    """Family names (name ids 1 and 16) of a TrueType or OpenType font."""
    if len(data) < 12 or data[:4] not in SFNT_MAGIC:
        raise FontError("not a TrueType or OpenType file")
    count = struct.unpack(">H", data[4:6])[0]
    tables = {}
    for i in range(count):
        entry = data[12 + 16 * i : 28 + 16 * i]
        if len(entry) < 16:
            raise FontError("the table list is cut off")
        tag, _, offset, length = struct.unpack(">4sLLL", entry)
        if offset + length > len(data):
            raise FontError(f"table {tag.decode('latin1')} runs past the end of the file")
        tables[tag.decode("latin1")] = (offset, length)
    missing = [t for t in REQUIRED_TABLES if t not in tables]
    if not ({"glyf", "loca"} <= tables.keys() or "CFF " in tables or "CFF2" in tables):
        missing.append("glyf or CFF")
    if missing:
        raise FontError("missing table " + ", ".join(missing))
    start, length = tables["name"]
    name = data[start : start + length]
    if len(name) < 6:
        raise FontError("the name table is cut off")
    _, records, strings = struct.unpack(">HHH", name[:6])
    out = set()
    for i in range(records):
        record = name[6 + 12 * i : 18 + 12 * i]
        if len(record) < 12:
            raise FontError("the name table is cut off")
        platform, _, _, name_id, size, offset = struct.unpack(">HHHHHH", record)
        if name_id in (1, 16):
            raw = name[strings + offset : strings + offset + size]
            text = raw.decode("utf-16-be" if platform in (0, 3) else "latin1", "replace").strip()
            if text:
                out.add(text)
    if not out:
        raise FontError("has no family name")
    return out


def scheme_blocks(nodes, wanted: str):
    """Blocks called `wanted` right under a scheme file's root block."""
    for root in nodes:
        for child in root.children or []:
            if child.children is not None and child.key.lower() == wanted:
                yield child


def check(root: str, files: dict[str, str], parse, problems: list[str]) -> None:
    """files: lower-case path -> real path.  parse(path) -> parsed nodes of a .res file."""
    shipped: dict[str, set[str]] = {}
    for low, real in sorted(files.items()):
        if not low.startswith(FONT_DIR):
            continue
        try:
            with open(os.path.join(root, real), "rb") as fh:
                shipped[low] = {n.lower() for n in family_names(fh.read())}
        except FontError as e:
            problems.append(f"{real}: not a usable font ({e})")
            shipped[low] = set()

    schemes = [r for low, r in sorted(files.items())
               if low.startswith("resource/") and low.endswith(".res") and not low.startswith("resource/ui/")]
    loaded: set[str] = set()
    known = set(STOCK_FONTS)
    for path in schemes:
        for block in scheme_blocks(parse(path), "customfontfiles"):
            for entry in block.children:
                if entry.children is None:
                    file, name = entry.value or "", None
                else:
                    values = {c.key.lower(): (c.value or "") for c in entry.children if c.children is None}
                    file, name = values.get("font", ""), values.get("name")
                low = file.strip().replace("\\", "/").lower()
                if name:
                    known.add(name.strip().lower())
                if not low.startswith(FONT_DIR):
                    continue
                if low not in shipped:
                    if entry.children is None:
                        problems.append(f"{path}: {file} does not exist")
                    continue
                loaded.add(low)
                if not name:
                    known |= shipped[low]
                elif shipped[low] and name.strip().lower() not in shipped[low]:
                    real = ", ".join(sorted(shipped[low]))
                    problems.append(f'{path}: loads {files[low]} as "{name}", the font file calls itself {real}')

    for low in sorted(set(shipped) - loaded):
        problems.append(f"{files[low]}: no scheme loads this font (CustomFontFiles)")

    for path in schemes:
        for block in scheme_blocks(parse(path), "fonts"):
            for font in block.children:
                for size in font.children or []:
                    for c in size.children or []:
                        if c.key.lower() == "name" and c.children is None and (c.value or "").strip().lower() not in known:
                            problems.append(f'{path}: font {font.key} uses "{c.value}", which no scheme loads and the game does not have')
