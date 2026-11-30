"""Keeps illustrator/LTJBSA.palette.txt and illustrator/LTJBSA Core.palette.txt in step with the guide.

The palette file is what Paul's Illustrator scripts (Color Mapper, Artboard Renamer, in the
czapps-illustrator repo) read for the LTJBSA brand. Its colors must match PAL and the CMYK
values in src/build_guide.py, and its swaps must match MAP in tools/render_logos.py.

    python tools/check_palette.py          check; exits 1 and lists differences if out of step
    python tools/check_palette.py --write  rewrite the palette files from the guide

LTJBSA Core is the short version (Paul, November 30, 2026): the core and neutral colors only,
with the swaps that land on them.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETTE = os.path.join(ROOT, "illustrator", "LTJBSA.palette.txt")
CORE = os.path.join(ROOT, "illustrator", "LTJBSA Core.palette.txt")
CORE_COLORS = ["Lawrence Red", "Lawrence White", "Lawrence Black", "Charcoal", "Dugout Grey", "LTJBSA Grey", "Aluminum Grey"]

# Artboard Renamer codes (Paul, November 30, 2026). Black is K. Carroll Green is DG, since CG
# would also read as Charcoal + Dugout Grey.
CODES = {
    "Lawrence Red": "R", "Lawrence White": "W", "Lawrence Black": "K", "Charcoal": "C", "Dugout Grey": "G",
    "LTJBSA Grey": "LG", "Aluminum Grey": "AG", "Light Blue": "LB", "Light Purple": "LP", "Softball Yellow": "Y",
    "Ewing Blue": "EB", "Carroll Green": "DG", "Storm Pink": "P",
}
# Special Edition logo files keep their own colors.
SKIP_FILES = ["LT Flag Hat.ai", "MBC Logo Flag.ai", "LT_Logo_beach.ai", "MBC Logo Pastel.ai"]


def guide_values():
    src = open(os.path.join(ROOT, "src", "build_guide.py"), encoding="utf-8").read()
    ns = {}
    exec(src[src.index("PAL = ["):src.index("def lum")], ns)
    # Colors with CMYK set in build_guide.py's CMYK table are print values, not conversions: marked "print".
    colors = [(n, h.upper(), ns["cmyk"](h).replace(" ", ""), h.upper() in ns["CMYK"]) for n, h, _g in ns["PAL"]]
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    rsrc = open(os.path.join(ROOT, "tools", "render_logos.py"), encoding="utf-8").read()
    mns = {}
    exec(rsrc[rsrc.index("MAP = {"):rsrc.index("# CMYK colors that stay")], mns)
    name_by_hex = {h: n for n, h, _c, _p in colors}
    swaps = []
    for key, hexv in mns["MAP"].items():
        kind, vals = key[0], key[1:]
        swaps.append(("R:" if kind == "rgb" else "C:") + ",".join(str(v) for v in vals) + " -> " + name_by_hex[hexv.upper()])
    return colors, swaps


def render(core=False):
    colors, swaps = guide_values()
    if core:
        colors = [c for c in colors if c[0] in CORE_COLORS]
        swaps = [s for s in swaps if s.split(" -> ")[1] in CORE_COLORS]
    w = max(len(n) for n, _h, _c, _p in colors)
    lines = [
        ("# LTJBSA Core palette (the core and neutral colors; use the full LTJBSA palette for program accents)"
         if core else "# LTJBSA palette") + " for the czapps Illustrator scripts.",
        "# Generated from src/build_guide.py (PAL, CMYK) and tools/render_logos.py (MAP) by",
        "# tools/check_palette.py --write. Edit those, not this file, then regenerate.",
        "# \"print\" marks CMYK values set for print in the guide (not converted from hex).",
        "",
        "name: " + ("LTJBSA Core" if core else "LTJBSA"),
        "",
    ]
    for n, h, c, pr in colors:
        lines.append(f"color: {n.ljust(w)} | {h} | {c.ljust(11)} | {CODES[n]}" + (" | print" if pr else ""))
    lines.append("")
    lines += [f"swap: {s}" for s in swaps]
    lines.append("")
    lines += [f"skip-file: {f}" for f in SKIP_FILES]
    lines += ["", "clear-suffix: t", "offbrand-letter: X", ""]
    return "\n".join(lines)


def main():
    bad = 0
    for path, core in ((PALETTE, False), (CORE, True)):
        want = render(core)
        rel = os.path.relpath(path, ROOT)
        if "--write" in sys.argv:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8", newline="\n").write(want)
            print("wrote", rel)
            continue
        have = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if have == want:
            print(rel, "matches the guide.")
            continue
        bad = 1
        print(rel, "is out of step with the guide. Run: python tools/check_palette.py --write")
        import difflib
        sys.stdout.writelines(difflib.unified_diff(have.splitlines(True), want.splitlines(True), "palette file", "from the guide"))
    return bad


if __name__ == "__main__":
    sys.exit(main())
