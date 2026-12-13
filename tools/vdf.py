"""Span-preserving parser for Valve KeyValues (VDF) text as used by TF2 HUD files.

The parser keeps the byte offsets of every key, value and block so a caller can
edit one value, delete one entry or insert one entry without touching the rest
of the file (comments and formatting stay exactly as they were).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field


class VdfError(Exception):
    pass


@dataclass
class Tok:
    kind: str  # 'str' | '{' | '}' | 'cond'
    text: str  # unquoted text
    start: int
    end: int
    quoted: bool = False


@dataclass
class Node:
    key: str
    cond: str | None = None
    value: str | None = None
    children: list["Node"] | None = None
    start: int = 0  # offset of the key token
    end: int = 0  # offset just past the value token, its condition, or the closing brace
    val_start: int = 0
    val_end: int = 0
    open_brace: int = -1
    close_brace: int = -1
    parent: "Node | None" = field(default=None, repr=False)

    @property
    def is_block(self) -> bool:
        return self.children is not None

    def ident_key(self) -> tuple[str, str]:
        return (self.key.lower(), (self.cond or "").lower().replace(" ", ""))


def tokenize(text: str) -> list[Tok]:
    toks: list[Tok] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in " \t\r\n﻿":
            i += 1
            continue
        if c == "/" and i + 1 < n and text[i + 1] == "/":
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == "{" or c == "}":
            toks.append(Tok(c, c, i, i + 1))
            i += 1
            continue
        if c == '"':
            j = text.find('"', i + 1)
            if j < 0:
                raise VdfError(f"unterminated quote at offset {i}")
            toks.append(Tok("str", text[i + 1 : j], i, j + 1, True))
            i = j + 1
            continue
        if c == "[":
            j = text.find("]", i)
            nl = text.find("\n", i)
            if j >= 0 and (nl < 0 or j < nl):
                toks.append(Tok("cond", text[i : j + 1], i, j + 1))
                i = j + 1
                continue
        j = i
        while j < n and text[j] not in ' \t\r\n"{}':
            j += 1
        toks.append(Tok("str", text[i:j], i, j))
        i = j
    return toks


def parse(text: str) -> list[Node]:
    """Parse a whole file. Returns the top-level entries (#base lines and root blocks)."""
    toks = tokenize(text)
    pos = 0

    def parse_entries(parent: Node | None, depth: int) -> list[Node]:
        nonlocal pos
        out: list[Node] = []
        while pos < len(toks):
            t = toks[pos]
            if t.kind == "}":
                if depth == 0:
                    raise VdfError(f"unexpected }} at offset {t.start}")
                return out
            if t.kind != "str":
                raise VdfError(f"expected a key at offset {t.start}, got {t.text!r}")
            node = Node(key=t.text, start=t.start, parent=parent)
            pos += 1
            if pos >= len(toks):
                raise VdfError(f"key {t.text!r} at offset {t.start} has no value")
            v = toks[pos]
            if v.kind == "cond":
                node.cond = v.text
                pos += 1
                if pos >= len(toks):
                    raise VdfError(f"key {t.text!r} at offset {t.start} has no value")
                v = toks[pos]
            if v.kind == "{":
                node.open_brace = v.start
                pos += 1
                node.children = parse_entries(node, depth + 1)
                if pos >= len(toks) or toks[pos].kind != "}":
                    raise VdfError(f"block {t.text!r} opened at offset {v.start} is never closed")
                node.close_brace = toks[pos].start
                node.end = toks[pos].end
                pos += 1
            elif v.kind == "str":
                node.value = v.text
                node.val_start, node.val_end = v.start, v.end
                node.end = v.end
                pos += 1
                if pos < len(toks) and toks[pos].kind == "cond":
                    node.cond = toks[pos].text
                    node.end = toks[pos].end
                    pos += 1
            else:
                raise VdfError(f"key {t.text!r} at offset {t.start} is followed by {v.text!r}")
            out.append(node)
        if depth != 0:
            raise VdfError("file ends inside a block")
        return out

    return parse_entries(None, 0)


def index_children(children: list[Node]) -> dict[tuple[str, str, int], Node]:
    """Identity of an entry among its siblings: (key, condition, n-th with that key)."""
    seen: dict[tuple[str, str], int] = {}
    out: dict[tuple[str, str, int], Node] = {}
    for c in children:
        k = c.ident_key()
        if k[0] == "#base":
            out[("#base", (c.value or "").lower().replace("\\", "/"), 0)] = c
            continue
        i = seen.get(k, 0)
        seen[k] = i + 1
        out[(k[0], k[1], i)] = c
    return out


def norm_value(v: str | None) -> str:
    return re.sub(r"\s+", " ", (v or "").strip()).lower().replace("\\", "/")


def subtree_sig(node: Node, loose: bool = True):
    """Order-insensitive signature of an entry, used to tell if two versions mean the same."""
    if node.is_block:
        items = []
        for ident, c in index_children(node.children or []).items():
            items.append((ident, subtree_sig(c, loose)))
        return ("B", tuple(sorted(items, key=repr)))
    return ("L", norm_value(node.value) if loose else node.value)


def line_start(text: str, off: int) -> int:
    return text.rfind("\n", 0, off) + 1


def line_end(text: str, off: int) -> int:
    """Offset just past the newline that ends the line containing off."""
    j = text.find("\n", off)
    return len(text) if j < 0 else j + 1


def node_source(text: str, node: Node) -> str:
    """Whole lines that hold the entry (with a trailing comment on its last line)."""
    return text[line_start(text, node.start) : line_end(text, node.end)]


def to_plain(nodes: list[Node]):
    """Nested plain structure for tools that only read values: list of (key, cond, value|list)."""
    return [(n.key, n.cond, to_plain(n.children) if n.is_block else n.value) for n in nodes]
