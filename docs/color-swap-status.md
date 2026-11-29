# Illustrator Color Swap Status

Checked November 29, 2026 against the files in `source-artwork/` (copied from the shared drive that day). The full list of swaps is in `LTJBSA_Illustrator_Color_Swaps.pdf`. Artboard numbers follow the Illustrator Artboards panel.

The logo images in the guide and in `logos/` already show the brand colors, so nothing below blocks designers. These swaps bring the source files in line.

## Done

| File | Status |
|---|---|
| LLL Circle Patch.ai | Red is now #FF0000. |
| Storm-Script.ai | Stray teal line removed. |
| Lawrence L Logo.ai | CMYK 0, 91, 82, 0 red is gone. |
| LLL Script.ai | Most reds are now #FF0000. |
| Storm Bolt Logo.ai | Pink was updated, but to #FF0099. See below. |

## Still to Do

| File | Change from | Change to | Artboards |
|---|---|---|---|
| Lawrence L Logo.ai | CMYK 0, 99, 100, 0 (red) | Red #FF0000 (CMYK 0, 100, 100, 0) | 2, 3, 4, 6, 12, 13, 14, 15, 16, 17, 18 |
| Lawrence L Logo.ai | CMYK 69, 63, 62, 58 (charcoal) | Charcoal #333333 | 2, 6, 7, 8, 9, 12, 13, 14, 15, 16, 17, 18, 19, 20 |
| Lawrence L Logo.ai | CMYK 75, 68, 67, 90 (rich black) | Black #000000 | 5, 10, 11, 19, 20 |
| Snack Shack Logo.ai | CMYK 0, 91, 82, 0 and 0, 99, 100, 0 (reds) | Red #FF0000 | 2, 3, 4 |
| Snack Shack Logo.ai | CMYK 70, 67, 64, 74 (charcoal) | Charcoal #333333 | 2, 3 |
| Snack Shack Logo.ai | CMYK 75, 68, 67, 90 (rich black) | Black #000000 | 2 |
| Snack Shack Logo.ai | Add a black World-Famous artboard | Duplicate artboard 1, fill Black | New |
| LLL 52 Logo.ai | 2 pt #333333 outline on the lettering | Remove | 1 |
| LLL 52 Logo.ai | White version with red outline | Solid white, no outline | 2 |
| LLL 52 Logo.ai | #333333 | Black #000000 | 3 |
| LLL Script.ai | #231F20 (rich black) | Black #000000 | 1, 2 |
| LLL Script.ai | #EC1E24 | Red #FF0000 | 4 |
| Storm Bolt Logo.ai | #FF0099 | Storm Pink #FF1493 | 9, 10, 11, 19, 22 |
| Storm Bolt Logo.ai | #EA80B0 (old pink) | Storm Pink #FF1493 | 17, 18 |
| Storm Bolt Logo.ai | #999999 | Dugout Grey #CCCCCC | 5, 8, 19, 21, 22 |
| Storm-Script.ai | CMYK 75, 68, 67, 90 (rich black) | Black #000000 | 1 |
| LT Thumderman.ai | #C4C7C9 | Dugout Grey #CCCCCC | 4, 8 |
| LT Wordmark.ai | #C3C5C7 | Dugout Grey #CCCCCC | 1 to 9 |
| LT Wordmark.ai | #CCCBCB | Dugout Grey #CCCCCC | 2 |
| LT Wordmark.ai | #ED2024 and #EC1E24 | Red #FF0000 | 4, 5, 8, 9 |

No changes needed: LT Flag Hat, LT_Logo_beach, MBC Letters and Glove, MBC Logo Flag, MBC Logo Main, MBC Logo Pastel. Special Logos keep their own colors.

To recheck after editing, run `python tools/sync_artwork.py`. It copies the updated masters from the Drive and regenerates `docs/color-check.md`, which lists every off-brand color still present. To check a single file instead:

```
python tools/ai_colors.py "source-artwork/04-Storm/Storm Bolt Logo.ai"
```
