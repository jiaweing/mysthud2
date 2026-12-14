#!/usr/bin/env python3
"""Builds mysthud's drop-in options.  Usage:  python tools/customizations.py [--list]

How the options work
  <dir>/X.res              a tiny file that only chains "#base" lines (written by this script)
  <dir>/X-base.res         the real layout (rayshud's file plus mysthud's own changes)
  #customizations/*.res    options that are available but switched off
  #customizations/_enabled options that are switched on (move a file in or out to toggle it)
  #customizations/_<pack>  a pack of files that is off; renamed to <pack> it is on
  <dir>/X-<piece>.res      a small piece of mysthud's own that is always on (the version label)

--list prints every chained file (path without .res), one per line, for update-from-rayshud.sh.

The game merges the "#base" files in order: the first file that sets a key wins, and later
files only fill in what is still missing.  A "#base" file that does not exist is skipped,
which is what makes the drop-in folder work.

Most options are rebuilt here from rayshud's own variants (resource/ui/#customizations/<Name>),
as the small set of keys that differ from mysthud's base file.  Run this again after pulling
a new rayshud, so the options follow both sides.  Needs Python 3.10 or newer.
"""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vdf  # noqa: E402

ROOT = os.path.dirname(HERE)
UI = os.path.join(ROOT, "resource", "ui")
RAYSHUD = os.path.join(UI, "#customizations")
OPTIONS = os.path.join(ROOT, "#customizations")
ENABLED = os.path.join(OPTIONS, "_enabled")

# file the game reads (path from the HUD folder, without .res) -> its options, strongest first
WRAPPED = {
    "resource/ui/classselection": ["center"],
    "resource/ui/teammenu": ["center"],
    "resource/ui/hudplayerclass": ["alternate", "left"],
    "resource/ui/hudplayerhealth": ["broesel", "cross"],
    "resource/ui/huddamageaccount": ["overhealth"],
    "resource/ui/scoreboard": ["minimal"],
    "resource/ui/mainmenuoverride": ["classic"],
    "resource/ui/mainmenuplaylistentry": ["alternate"],
    "resource/ui/matchmakingdashboardplaylist": ["alternate"],
    "resource/ui/matchmakingplaylist": ["alternate"],
}

# Packs switch many files at once: the folder #customizations/_<pack> is off, renamed to
# #customizations/<pack> it is on. Each file in it is named after the file it changes and
# wins over every option. Packs are mysthud's own files, written by hand.
PACKS = {
    "streamermode": [
        "resource/ui/basechat",
        "resource/ui/dashboardpartymember",
        "resource/ui/disguisestatuspanel",
        "resource/ui/freezepanel_basic",
        "resource/ui/hudarenawinpanel",
        "resource/ui/hudinspectpanel",
        "resource/ui/hudkillstreaknotice",
        "resource/ui/hudmatchstatus",
        "resource/ui/hudmatchsummary",
        "resource/ui/hudplayerclass",
        "resource/ui/hudtournament",
        "resource/ui/matchmakingtooltip",
        "resource/ui/mvmscoreboard",
        "resource/ui/pvprankpanel",
        "resource/ui/scoreboard",
        "resource/ui/spectator",
        "resource/ui/targetid",
        "resource/ui/votehud",
        "resource/ui/winpanel",
        "scripts/hudlayout",
    ],
}


# mysthud's own pieces that are always on and win over packs and options. Written by hand,
# next to the file they change: <file>-<piece>.res.
ALWAYS = {
    "resource/ui/mainmenuoverride": ["version"],
}


def name_of(target):
    return target.rsplit("/", 1)[-1]


def always_path(target, piece):
    return os.path.join(ROOT, *target.split("/")) + f"-{piece}.res"


def targets():
    """Every chained file, in a stable order."""
    out = list(WRAPPED)
    for files in PACKS.values():
        out += [t for t in files if t not in out]
    return out


def pack_dir(pack):
    """A pack's folder as it is now: on (<pack>) or off (_<pack>)."""
    on = os.path.join(OPTIONS, pack)
    return on if os.path.isdir(on) else os.path.join(OPTIONS, "_" + pack)


def base_file(target):
    return os.path.join(ROOT, *target.split("/")) + "-base.res"

# options that come from rayshud: (file, option) -> (rayshud folder, what it does)
FROM_RAYSHUD = {
    ("hudplayerclass", "alternate"): ("Alternate Player Model", "Shows the 3D player model in rayshud's alternate spot."),
    ("hudplayerhealth", "broesel"): ("Broesel Cross", "Health as a broesel style cross. Do not combine with hudplayerhealth-cross."),
    ("hudplayerhealth", "cross"): ("Team Cross", "Adds a team coloured cross next to the health number. Do not combine with hudplayerhealth-broesel."),
    ("huddamageaccount", "overhealth"): ("Damage over Health", "Shows the last damage number above your health."),
    ("scoreboard", "minimal"): ("Minimal Scoreboard", "A smaller scoreboard, good for 6v6 or Prolander."),
    ("mainmenuoverride", "classic"): ("Classic Main Menu", "rayshud's classic main menu."),
    ("mainmenuplaylistentry", "alternate"): ("Alternate Mode Selection", "rayshud's alternate game mode picker. Enable all three *-alternate files of this group together."),
    ("matchmakingdashboardplaylist", "alternate"): ("Alternate Mode Selection", "rayshud's alternate game mode picker. Enable all three *-alternate files of this group together."),
    ("matchmakingplaylist", "alternate"): ("Alternate Mode Selection", "rayshud's alternate game mode picker. Enable all three *-alternate files of this group together."),
}

PIN_KEYS = {"pin_corner_to_sibling", "pin_to_sibling_corner"}
# A pin cannot be deleted from a "#base" file, so it is pointed at a control that does not
# exist: the game then finds no sibling and leaves the control unpinned.
UNPINNED = "mysthud_unpinned"


class N:
    def __init__(self, key, cond=None, value=None, children=None):
        self.key, self.cond, self.value, self.children = key, cond, value, children


def load(path):
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        nodes = vdf.parse(fh.read())
    blocks = [n for n in nodes if n.children is not None]
    if not blocks:
        raise SystemExit(f"{path}: no block found")
    return blocks[-1]


def ident(n):
    return (n.key.lower(), (n.cond or "").lower().replace(" ", ""))


def first_index(children):
    out = {}
    for c in children:
        out.setdefault(ident(c), c)
    return out


def copy(n):
    return N(n.key, n.cond, n.value, None if n.children is None else [copy(c) for c in n.children])


def delta(base, want, path, notes, depth=0):
    """Keys to put in front of `base` so that the merged result reads like `want`."""
    out = []
    bi, wi = first_index(base.children), first_index(want.children)
    seen = set()
    for ch in want.children:
        k = ident(ch)
        if k in seen:
            continue
        seen.add(k)
        b = bi.get(k)
        if b is None or (ch.children is None) != (b.children is None):
            out.append(copy(ch))
        elif ch.children is None:
            if (ch.value or "").strip() != (b.value or "").strip():
                out.append(copy(ch))
        else:
            sub = delta(b, ch, path + "/" + ch.key, notes, depth + 1)
            if sub:
                out.append(N(ch.key, ch.cond, None, sub))
    # A "#base" file cannot delete what the base has, so neutralise it instead.
    for k, b in bi.items():
        if k in wi:
            continue
        where = path + "/" + b.key
        if b.children is None:
            if b.key.lower() == "pin_to_sibling":
                out.append(N(b.key, b.cond, UNPINNED))
            elif b.key.lower() not in PIN_KEYS:
                notes.append(f"kept from base: {where} = {b.value}")
        elif b.key.lower().startswith("if_"):
            # a conditional block (if_mvm ...): point its keys back at the option's own values
            sub = []
            for leaf in b.children:
                own = wi.get(ident(leaf))
                if leaf.children is None and own is not None and own.children is None:
                    sub.append(N(leaf.key, leaf.cond, own.value))
                else:
                    notes.append(f"kept from base: {where}/{leaf.key}")
            if sub:
                out.append(N(b.key, b.cond, None, sub))
        elif depth == 0:
            # a whole control the option does not have: hide it
            out.append(N(b.key, b.cond, None, [N("visible", None, "0"), N("enabled", None, "0")]))
        else:
            notes.append(f"kept from base: {where} (block)")
    return out


def cover(over, other, want):
    """Make `over` also set every key that `other` (a weaker option) sets, so `over` wins."""
    wi, oi = first_index(want.children), first_index(over)
    for s in other.children:
        w = wi.get(ident(s))
        if w is None or (w.children is None) != (s.children is None):
            continue
        o = oi.get(ident(s))
        if s.children is None:
            if o is None:
                over.append(copy(w))
        else:
            fresh = o is None
            if fresh:
                o = N(w.key, w.cond, None, [])
            cover(o.children, s, w)
            if fresh and o.children:
                over.append(o)


def engine_merge(over, base):
    """What the game does with "#base": `over` wins, `base` fills in what is missing."""
    for b in base.children:
        hit = next((o for o in over.children if ident(o) == ident(b)), None)
        if hit is None:
            over.children.append(copy(b))
        elif hit.children is not None and b.children is not None:
            engine_merge(hit, b)
    return over


def flat(n, prefix=""):
    out = {}
    for c in n.children:
        k = prefix + c.key.lower() + (c.cond or "")
        if c.children is None:
            out.setdefault(k, (c.value or "").strip())
        else:
            for kk, vv in flat(c, k + "/").items():
                out.setdefault(kk, vv)
    return out


def dump(nodes, depth=1):
    lines = []
    nodes = [n for n in nodes if n.children is None] + [n for n in nodes if n.children is not None]
    width = max([len(n.key) for n in nodes if n.children is None] + [0])
    for i, n in enumerate(nodes):
        tab = "\t" * depth
        if n.children is None:
            pad = "\t" * max(1, ((width + 2) // 4 + 2) - (len(n.key) + 2) // 4)
            lines.append(f'{tab}"{n.key}"{pad}"{n.value or ""}"' + (f"\t{n.cond}" if n.cond else ""))
        else:
            if lines and lines[-1] != "":
                lines.append("")
            lines.append(f'{tab}"{n.key}"' + (f"\t{n.cond}" if n.cond else ""))
            lines.append(tab + "{")
            lines.extend(dump(n.children, depth + 1))
            lines.append(tab + "}")
            if i != len(nodes) - 1:
                lines.append("")
    return lines


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def option_path(target, option):
    """An option lives in _enabled when it is switched on, else next to it."""
    name = f"{target}-{option}.res"
    on = os.path.join(ENABLED, name)
    return on if os.path.exists(on) else os.path.join(OPTIONS, name)


def build_wrapper(target):
    name = name_of(target)
    up = "../" * target.count("/")
    lines = [
        "// mysthud: this file only chains the pieces together, the layout itself is in",
        f"// {name}-base.res. Packs and options that are switched on win over it.",
        "// See #customizations/readme.txt. Written by tools/customizations.py.",
    ]
    lines += [f'#base "{name}-{piece}.res"' for piece in ALWAYS.get(target, [])]
    lines += [f'#base "{up}#customizations/{p}/{name}.res"' for p, files in PACKS.items() if target in files]
    lines += [f'#base "{up}#customizations/_enabled/{name}-{o}.res"' for o in WRAPPED.get(target, [])]
    lines.append(f'#base "{name}-base.res"')
    write(os.path.join(ROOT, *target.split("/")) + ".res", "\n".join(lines) + "\n")


def build_option(target, option, problems):
    name = name_of(target)
    folder, about = FROM_RAYSHUD[(name, option)]
    base = load(base_file(target))
    want = load(os.path.join(RAYSHUD, folder, name + ".res"))
    notes = []
    over = delta(base, want, "", notes)
    # weaker options of the same file must not leak into this one
    for other in WRAPPED[target]:
        if other != option and (name, other) not in FROM_RAYSHUD:
            p = option_path(name, other)
            if os.path.exists(p) and os.path.getsize(p):
                cover(over, load(p), want)
    root = N(want.key, None, None, over)
    merged = flat(engine_merge(copy(root), copy(base)))
    wanted = flat(want)
    wrong = sorted(k for k in wanted if merged.get(k) != wanted[k])
    if wrong:
        problems.append(f"{name}-{option}: {len(wrong)} keys do not match rayshud's file, e.g. {wrong[:3]}")
    head = [
        f"// mysthud option: {about}",
        f'// Built by tools/customizations.py from rayshud\'s "{folder}" variant, as the keys that',
        f"// differ from {name}-base.res. Do not edit by hand: it is rebuilt on every update.",
        "// To switch it on, move this file into #customizations/_enabled (and back out to switch it off).",
    ]
    out = option_path(name, option)
    write(out, "\n".join(head) + f'\n"{root.key}"\n{{\n' + "\n".join(dump(over)) + "\n}\n")
    state = "ON " if os.path.dirname(out) == ENABLED else "off"
    print(f"  [{state}] {name}-{option}.res  {len(flat(root))} keys" + (f"  ({len(notes)} notes)" if notes else ""))
    for n in notes[:6]:
        print("         " + n)


def main():
    if "--list" in sys.argv[1:]:
        print("\n".join(targets()))
        return 0
    problems = []
    for target in targets():
        name = name_of(target)
        if not os.path.exists(base_file(target)):
            problems.append(f"{target}-base.res is missing")
            continue
        build_wrapper(target)
        for option in WRAPPED.get(target, []):
            if (name, option) in FROM_RAYSHUD:
                build_option(target, option, problems)
            else:
                p = option_path(name, option)
                state = "ON " if os.path.dirname(p) == ENABLED and os.path.exists(p) else "off"
                print(f"  [{state}] {name}-{option}.res  (mysthud's own, kept as is)" + ("" if os.path.exists(p) else "  MISSING"))
    for target, pieces in ALWAYS.items():
        problems += [f"{target}-{piece}.res is missing" for piece in pieces if not os.path.exists(always_path(target, piece))]
    for pack, files in PACKS.items():
        where = pack_dir(pack)
        state = "ON " if os.path.basename(where) == pack else "off"
        missing = [t for t in files if not os.path.exists(os.path.join(where, name_of(t) + ".res"))]
        print(f"  [{state}] pack {pack}: {len(files) - len(missing)} files")
        problems += [f"pack {pack}: {name_of(t)}.res is missing" for t in missing]
    for p in problems:
        print("PROBLEM: " + p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
