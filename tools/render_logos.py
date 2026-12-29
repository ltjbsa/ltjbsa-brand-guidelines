"""Render the logo images used in the brand guide from the Illustrator source files.

Illustrator files saved with "Create PDF Compatible File" store each artboard as a
PDF page, so this script opens them with pikepdf, swaps off-brand colors for the
brand colors (see MAP), renders each artboard with pdftocairo, trims it, and saves
a transparent PNG to src/build/logos/.

Usage (from the repo root):
    python tools/render_logos.py            # render every job
    python tools/render_logos.py lcity      # render one or more jobs by key

Needs: Python 3, pikepdf, Pillow, numpy, and pdftocairo (Poppler) on the PATH.
Artboard numbers follow the order in Illustrator's Artboards panel.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
import pikepdf
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source-artwork")
OUT = os.path.join(ROOT, "src", "build", "logos")

# Off-brand source color -> brand color. Keys: ('rgb', r, g, b) or ('cmyk', c, m, y, k) in 0-255 / 0-100.
MAP = {
    # Reds -> Lawrence Red
    ("cmyk", 0, 91, 82, 0): "#FF0000", ("cmyk", 0, 99, 100, 0): "#FF0000",
    ("rgb", 204, 0, 51): "#FF0000", ("rgb", 236, 30, 36): "#FF0000", ("rgb", 237, 32, 36): "#FF0000",
    ("rgb", 238, 60, 57): "#FF0000",
    # Charcoals -> Charcoal
    ("cmyk", 69, 64, 64, 66): "#333333", ("cmyk", 69, 63, 62, 58): "#333333", ("cmyk", 70, 67, 64, 74): "#333333",
    ("rgb", 34, 31, 31): "#333333",
    # Rich blacks -> Black
    ("cmyk", 75, 68, 67, 90): "#000000", ("rgb", 35, 31, 32): "#000000",
    # Greys -> Dugout Grey
    ("rgb", 196, 199, 201): "#CCCCCC", ("rgb", 153, 153, 153): "#CCCCCC",
    ("rgb", 195, 197, 199): "#CCCCCC", ("rgb", 204, 203, 203): "#CCCCCC",
    # Old pinks -> Storm Pink (illustrator/LTJBSA.palette.txt is generated from MAP: run python tools/check_palette.py --write after a change)
    ("rgb", 234, 128, 176): "#FF1493", ("rgb", 255, 0, 153): "#FF1493",
}
# CMYK colors that stay as they are, given as the RGB Illustrator shows for them.
KEEP = {
    ("cmyk", 31, 24, 25, 0): "#B2B3B2",  # LTJBSA Grey (Lawrence L ribbon)
    ("cmyk", 20, 15, 16, 0): "#CDD1D1",
    ("cmyk", 59, 51, 50, 20): "#6B6E70",
    ("cmyk", 0, 0, 0, 0): "#FFFFFF",
    ("cmyk", 0, 0, 0, 100): "#000000",
}

# key, file, artboard, options
#   brand=False : render as supplied (Special Logos keep their own colors)
#   fill        : paint the whole logo one color ("black", "white" or a hex)
#   extra       : per-job color swaps added to MAP
#   teal        : drop a stray teal path
#   field       : crop to the wordmark inside a solid field of this hex
#   grow        : widen the page by this many points (artwork that runs past its artboard)
JOBS = [
    ("lcity", "Lawrence L Logo.ai", 12, {}),
    ("lll1952", "LLL Circle Patch.ai", 1, {}),
    ("lllscript", "LLL Script.ai", 5, {}),
    ("script_thin", "LLL Script.ai", 6, {}),
    ("script_allstars", "LLL Script.ai", 2, {}),
    ("ll_wm_rwr", "LLL LAWRENCE Wordmark.ai", 8, {"grow": 400}),
    ("ll_wm_black", "LLL LAWRENCE Wordmark.ai", 6, {}),
    ("ll_wm_red_w", "LLL LAWRENCE Wordmark.ai", 9, {}),
    ("ll52_red", "LLL 1952 Logo.ai", 1, {}),
    ("ll52_white", "LLL 1952 Logo.ai", 2, {}),
    ("ll52_black", "LLL 1952 Logo.ai", 3, {}),
    ("snack_word", "Snack Shack Logo.ai", 3, {}),
    ("snack_wf_rw", "Snack Shack Logo.ai", 4, {}),
    ("snack_wf_white", "Snack Shack Logo.ai", 1, {}),
    ("snack_wf_kw", "Snack Shack Logo.ai", 5, {}),
    ("snack_wf_black", "Snack Shack Logo.ai", 6, {}),
    ("ss_circle", "SS-CircleLogo.ai", 1, {}),
    ("ss_circle_outline", "SS-CircleLogo.ai", 7, {}),
    ("ss_wf_or", "SS-World Famous.ai", 3, {}),
    ("ss_wf_kr", "SS-World Famous.ai", 6, {}),
    ("ss_wf_ok", "SS-World Famous.ai", 4, {}),
    ("ss_wf_kk", "SS-World Famous.ai", 7, {}),
    ("storm_main", "Storm Bolt Logo.ai", 21, {}),
    ("storm_alt", "Storm Bolt Logo.ai", 1, {}),
    ("storm_reverse", "Storm Bolt Logo.ai", 8, {}),
    ("storm_pink_main", "Storm Bolt Logo.ai", 22, {}),
    ("storm_pink_alt", "Storm Bolt Logo.ai", 10, {}),
    ("storm_script_red", "Storm-Script.ai", 2, {}),
    ("storm_script_black", "Storm-Script.ai", 1, {}),
    ("storm_script_pink", "Storm-Script.ai", 3, {}),
    ("thunder_main_l", "LT Thumderman.ai", 7, {}),
    ("thunder_alt_l", "LT Thumderman.ai", 5, {}),
    ("thunder_main", "LT Thumderman.ai", 10, {}),
    ("thunder_alt", "LT Thumderman.ai", 8, {}),
    ("thunder_wm2", "LT Wordmark.ai", 2, {}),
    ("thunder_wm5_c", "LT Wordmark.ai", 5, {"field": "#000000"}),
    ("thunder_wm9_c", "LT Wordmark.ai", 9, {"field": "#FF0000"}),
    ("mbc_full", "MBC Logo Main.ai", 45, {}),
    ("mbc_glove", "MBC Logo Main.ai", 25, {}),
    ("mbc_reverse", "MBC Logo Main.ai", 40, {}),
    ("mbc_lg_w", "MBC Letters and Glove.ai", 1, {}),
    ("mbc_lg_k", "MBC Letters and Glove.ai", 2, {}),
    ("mbc_lg_r", "MBC Letters and Glove.ai", 3, {}),
    # Special Logos: rendered as supplied
    ("flag_ltjbsa", "Lawrence L Logo.ai", 21, {"brand": False}),
    ("flag_hat", "LT Flag Hat.ai", 1, {"brand": False}),
    ("flag_mbc", "MBC Logo Flag.ai", 1, {"brand": False}),
    ("flag_mbc_outline", "MBC Logo Flag.ai", 3, {"brand": False}),
    ("beach_main", "LT_Logo_beach.ai", 1, {"brand": False}),
    ("beach_script", "LT_Logo_beach.ai", 2, {"brand": False}),
    ("wave_blue", "MBC Logo Pastel.ai", 1, {"brand": False}),
    ("wave_pink", "MBC Logo Pastel.ai", 3, {"brand": False}),
]
# Not rendered here (supplied as images): ll_official, teeball, sb_softball, sb_baseball, we_are


def hex_rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


def find(name):
    for dirpath, _, files in os.walk(SRC):
        if name in files:
            return os.path.join(dirpath, name)
    sys.exit(f"Missing source file: {name} (expected somewhere under source-artwork/)")


def color_key(vals):
    if len(vals) == 3:
        return ("rgb",) + tuple(round(v * 255) for v in vals)
    if len(vals) == 4:
        return ("cmyk",) + tuple(round(v * 100) for v in vals)
    return None


def recolor(obj, pdf, cmap, seen):
    """Rewrite fill and stroke colors in a page or form XObject, recursively."""
    if obj.objgen in seen and obj.objgen != (0, 0):
        return
    seen.add(obj.objgen)
    new = []
    for operands, op in pikepdf.parse_content_stream(obj):
        name = str(op)
        if name in ("rg", "RG", "k", "K", "sc", "scn", "SC", "SCN") and operands and \
                all(not isinstance(x, pikepdf.Name) for x in operands):
            vals = [float(x) for x in operands]
            k = color_key(vals)
            # Every CMYK color is rewritten as RGB so swapped and unswapped colors share one color space.
            if k in cmap or len(vals) == 4:
                if k in cmap:
                    rgb = hex_rgb(cmap[k])
                elif k in KEEP:
                    rgb = hex_rgb(KEEP[k])
                else:
                    c, m, y, kk = vals
                    rgb = tuple((1 - v) * (1 - kk) for v in (c, m, y))
                stroke = name in ("K", "SC", "SCN", "RG")
                new.append((list(rgb), pikepdf.Operator("RG" if stroke else "rg")))
                continue
        new.append((operands, op))
    data = pikepdf.unparse_content_stream(new)
    if isinstance(obj, pikepdf.Page):
        obj.Contents = pdf.make_stream(data)
        res = obj.Resources
    else:
        obj.write(data)
        res = obj.get("/Resources")
    if res is not None and "/XObject" in res:
        for _, xo in res.XObject.items():
            if xo.get("/Subtype") == "/Form":
                recolor(xo, pdf, cmap, seen)


def trim(im, pad_frac=0.02):
    bb = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    pad = int(pad_frac * max(im.size))
    return im.crop((max(0, bb[0] - pad), max(0, bb[1] - pad),
                    min(im.width, bb[2] + pad), min(im.height, bb[3] + pad)))


def render(key, fname, artboard, opts):
    pdf = pikepdf.open(find(fname))
    page = pdf.pages[artboard - 1]
    if opts.get("brand", True):
        recolor(page, pdf, {**MAP, **opts.get("extra", {})}, set())
    one = pikepdf.new()
    one.pages.append(page)
    if "grow" in opts:
        # artwork runs past the artboard: widen the page by this many points on every side
        g = opts["grow"]
        x0, y0, x1, y1 = [float(v) for v in one.pages[0].MediaBox]
        box = pikepdf.Array([x0 - g, y0 - g, x1 + g, y1 + g])
        for k in ("/MediaBox", "/CropBox", "/TrimBox", "/BleedBox", "/ArtBox"):
            if k in one.pages[0]:
                one.pages[0][k] = box
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "a.pdf")
        one.save(p)
        subprocess.run(["pdftocairo", "-png", "-transp", "-r", "150", "-singlefile", p,
                        os.path.join(tmp, "a")], check=True)
        im = Image.open(os.path.join(tmp, "a.png")).convert("RGBA")
    a = np.array(im)
    if opts.get("teal"):
        r, g, b = (a[..., i].astype(int) for i in range(3))
        a[(g - r > 25) & (b - r > 15), 3] = 0
    if "fill" in opts:
        f = {"black": "#000000", "white": "#FFFFFF"}.get(opts["fill"], opts["fill"])
        a[..., :3] = [int(f[i:i + 2], 16) for i in (1, 3, 5)]
    im = trim(Image.fromarray(a))
    if "field" in opts:
        f = np.array([int(opts["field"][i:i + 2], 16) for i in (1, 3, 5)])
        arr = np.array(im).astype(int)
        mask = (np.abs(arr[..., :3] - f).sum(-1) > 30) & (arr[..., 3] > 200)
        ys, xs = np.where(mask)
        pad = int(0.03 * arr.shape[1])
        im = im.crop((max(0, xs.min() - pad), max(0, ys.min() - pad),
                      min(arr.shape[1], xs.max() + pad), min(arr.shape[0], ys.max() + pad)))
    if im.width > 1400:
        im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    im.save(os.path.join(OUT, key + ".png"), optimize=True)
    print(f"{key:20s} <- {fname} artboard {artboard}")


if __name__ == "__main__":
    want = set(sys.argv[1:])
    for job in JOBS:
        if not want or job[0] in want:
            render(*job)
