# Illustrator Color Swap Status

Checked November 30, 2026 against the files in `source-artwork/`, synced from the shared drive that day. The full list of swaps is in `LTJBSA_Illustrator_Color_Swaps.pdf`, and `color-check.md` is regenerated on every sync. Artboard numbers follow the Illustrator Artboards panel.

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
| LLL 1952 Logo.ai | Done: red, white, and black versions with no outline. Renamed `LLL 1952 Logo.ai` and moved to `03 LLL/Logos & Icons/LLL 1952 Logo/`. |
| Storm-Script.ai | Done (November 30, 2026): black (1), red (2), and Storm Pink #FF1493 (3). No other colors remain, so the stray teal line is gone. |

## Still to Do

| File | Change from | Change to | Artboards |
|---|---|---|---|
| Snack Shack Logo.ai | #221F1F (the old charcoal, converted to RGB) | Charcoal #333333 | 2, 3 (optional: the render already shows #333333) |

**Snack Shack Logo.ai synced November 30, 2026, 1:15 PM ET.** Varsity Team Bold is fixed in the Word Logo and the red is now #FF0000. Only the charcoal swap above is left.

Not needed for the guide: `LLL LAWRENCE Wordmark.ai` artboards 1 to 5 use #FF3333 and #231F20, but the guide uses only artboards 6, 8, and 9, which are already brand colors.

No changes needed: LT Flag Hat, LT_Logo_beach, MBC Letters and Glove, MBC Logo Flag, MBC Logo Main, MBC Logo Pastel. Special Logos keep their own colors.

To recheck after editing, run `python tools/sync_artwork.py`. It copies the updated masters from the Drive and regenerates `docs/color-check.md`, which lists every off-brand color still present. To check a single file instead:

```
python tools/ai_colors.py "source-artwork/04-Storm/Storm Bolt Logo.ai"
```
