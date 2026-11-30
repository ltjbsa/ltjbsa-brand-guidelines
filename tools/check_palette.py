"""Keeps illustrator/LTJBSA.palette.txt in step with the guide.

The palette file is what Paul's Illustrator scripts (Color Mapper, Artboard Renamer, in the
czapps-illustrator repo) read for the LTJBSA brand. Its colors must match PAL and the CMYK
values in src/build_guide.py, and its swaps must match MAP in tools/render_logos.py.

    python tools/check_palette.py          check; exits 1 and lists differences if out of step
    python tools/check_palette.py --write  rewrite the palette file from the guide
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETTE = os.path.join(ROOT, "illustrator", "LTJBSA.palette.txt")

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


def render():
    colors, swaps = guide_values()
    w = max(len(n) for n, _h, _c, _p in colors)
    lines = [
        "# LTJBSA palette for the czapps Illustrator scripts (Color Mapper, Artboard Renamer).",
        "# Generated from src/build_guide.py (PAL, CMYK) and tools/render_logos.py (MAP) by",
        "# tools/check_palette.py --write. Edit those, not this file, then regenerate.",
        "# \"print\" marks CMYK values set for print in the guide (not converted from hex).",
        "",
        "name: LTJBSA",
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
    want = render()
    if "--write" in sys.argv:
        os.makedirs(os.path.dirname(PALETTE), exist_ok=True)
        open(PALETTE, "w", encoding="utf-8", newline="\n").write(want)
        print("wrote", os.path.relpath(PALETTE, ROOT))
        return 0
    have = open(PALETTE, encoding="utf-8").read() if os.path.exists(PALETTE) else ""
    if have == want:
        print("illustrator/LTJBSA.palette.txt matches the guide.")
        return 0
    print("illustrator/LTJBSA.palette.txt is out of step with the guide. Run: python tools/check_palette.py --write")
    import difflib
    sys.stdout.writelines(difflib.unified_diff(have.splitlines(True), want.splitlines(True), "palette file", "from the guide"))
    return 1


if __name__ == "__main__":
    sys.exit(main())
