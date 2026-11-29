# Illustrator Color Swap Status

Checked November 29, 2026 against the files in `source-artwork/`, synced from the shared drive that day. The full list of swaps is in `LTJBSA_Illustrator_Color_Swaps.pdf`, and `color-check.md` is regenerated on every sync. Artboard numbers follow the Illustrator Artboards panel.

The logo images in the guide and in `logos/` already show the brand colors, so nothing below blocks designers. These swaps bring the source files in line.

## Done

| File | Status |
|---|---|
| Lawrence L Logo.ai | Reds, charcoal, and black done. The file is now RGB. Its greys keep their original values (the ribbon grey is now #B2B3B2). |
| LLL Circle Patch.ai | Done. |
| LLL Script.ai | Done. |
| Storm Bolt Logo.ai | Done, including Storm Pink #FF1493 and Dugout Grey #CCCCCC. |
| LT Thumderman.ai | Done. |
| LT Wordmark.ai | Done. |

## Still to Do

| File | Change from | Change to | Artboards |
|---|---|---|---|
| Snack Shack Logo.ai | #EE3C39 (the old red, converted to RGB) | Red #FF0000 | 2, 3 |
| Snack Shack Logo.ai | #221F1F (the old charcoal, converted to RGB) | Charcoal #333333 | 2, 3 |
| Snack Shack Logo.ai | Add a black World-Famous artboard | Duplicate artboard 1, fill Black | New |
| LLL 52 Logo.ai | 2 pt #333333 outline on the lettering | Remove | 1 |
| LLL 52 Logo.ai | White version with red outline | Solid white, no outline | 2 |
| LLL 52 Logo.ai | #333333 | Black #000000 | 3 |
| Storm-Script.ai | CMYK 75, 68, 67, 90 (rich black) | Black #000000 | 1 |

No changes needed: LT Flag Hat, LT_Logo_beach, MBC Letters and Glove, MBC Logo Flag, MBC Logo Main, MBC Logo Pastel. Special Logos keep their own colors.

To recheck after editing, run `python tools/sync_artwork.py`. It copies the updated masters from the Drive and regenerates `docs/color-check.md`, which lists every off-brand color still present. To check a single file instead:

```
python tools/ai_colors.py "source-artwork/04-Storm/Storm Bolt Logo.ai"
```
