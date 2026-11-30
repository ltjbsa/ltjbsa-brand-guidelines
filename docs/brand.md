# LTJBSA Brand Guidelines: Onboarding Notes

Use this file to start a new chat about the LTJBSA brand guidelines. It records what was built, every decision made, and how to rebuild the PDF.

Last updated: November 30, 2026 (Little League and Competitive Travel Uniforms pages)

## What Exists

| Deliverable | Description |
|---|---|
| `LTJBSA_Brand_Guidelines.pdf` | The 27-page guide for designers: logos, colors, fonts, usage rules. It replaces the old Lawrence Thunder color guide (2021), which is retired. |
| `docs/LTJBSA_Illustrator_Color_Swaps.pdf` | A per-file list of color swaps Paul makes in the original Illustrator files so they match the guide. |
| This git repository | Everything above plus the Illustrator sources, logo PNGs, fonts, and the scripts that build the guide. See the README. |
| `docs/brand.md` | This file. |
| `docs/color-swap-status.md` | Which swaps are still to be made in the current Illustrator files. |

- **Owner:** Paul, LTJBSA President.
- **Program order:** Storm, Thunder, MBC everywhere, including the LTJBSA Programs list on page 2.
- **Organization name:** exactly "Lawrence Township Junior Baseball Softball Association." No ampersand and no "and." The abbreviation is LTJBSA.

## Ground Rules for the Guide

- Never mention vector files. Paul gives them to designers on request.
- Never use the text "L-City." The LTJBSA logo is "The LTJBSA logo," also called "The Lawrence L."
- No Quick Reference page and no design-system version number in the guide.
- Use only logo versions Paul supplied or approved. Never invent variants.
- Any LTJBSA logo may appear with any other LTJBSA logo, at the same size. Sponsor logos never appear with them, except on uniforms (Paul, November 30, 2026).
- Softball always comes before baseball.
- Never recolor any logo. This applies to every logo, Snack Shack included (Paul, November 29, 2026).
- Bahnschrift is not used anywhere.

## Page Order (27 pages)

Each brand section runs Primary Logos, Secondary Logos, then Special Edition Logos. A brand with nothing for a page skips it. Logo pages carry a logo name label and a one-line intro only, with no rules text. Each logo page has one "Colors" strip under its intro, showing every palette color used on that page. Special Edition pages have none. Tile captions carry no color or field subtext ("Black field", "Red", "White on red", and so on were removed November 30, 2026); the Logo Suite's travel tiles show team names only. The Contents list is generated from the page titles, and the order is set by `ORDER` in `src/build_guide.py`.

1. Cover
2. About this guide and Contents (includes "LTJBSA Programs")
3. Who We Are
4. Brand Colors
5. Logo Suite: LTJBSA ("Lawrence L," alone on its row, no subtext); Lawrence Little League (Circle Patch, Est. 1952 red, Script black on white); Competitive Travel (main logos only, team names with no subtext); Snack Shack
6. LTJBSA Primary Logos (the Lawrence L)
7. LTJBSA Special Edition Logos (LTJBSA Flag)
8. Lawrence Little League Primary Logos (main logo)
9. Lawrence Little League Secondary Logos (Est. 1952 red, black, white; Wordmark labeled White and Red Outline (artboard 8, LAWRENCE_RWR), Red Outline (artboard 6, LAWRENCE_BR), and White Outline on black (artboard 9, LAWRENCE_RW); Script red field, Script black, All-Stars Script). Tee Ball was removed November 30, 2026.
10. Lawrence Little League Uniforms (added November 30, 2026; see Uniforms below)
11. Using Little League Marks (restored November 29, 2026; it had been removed by accident)
12. Competitive Travel Primary Logos. Labels (Paul, November 30, 2026): Storm "Bolt", "Bolt" (black field), "Bolt No Text"; Thunder "Thunderman", "Thunderman" (black field), "Thunderman No Text"; MBC "Glove", "Glove" (black field), "Glove No Text".
13. Competitive Travel Secondary Logos (Storm Script red, black, Storm Pink; Thunder Wordmark grey shadow, black field, red field; MBC Letters and Glove red, black, white)
14. Competitive Travel Special Edition Logos (Storm Pink main and no text; Thunder Flag Hat, Beach, Beach Script; MBC Flag, Wave blue and pink). The MBC Flag outline was removed from the page and from the designer `logos/` folder on November 30, 2026.
15. Competitive Travel Uniforms (added November 30, 2026; see Competitive Travel Uniforms below)
16. Snack Shack Primary Logos (World-Famous white on red, white on black, black; Word Logo). Snack Shack has no Secondary page.
17. Placement, Size, and Clear Space
18. Content Standards for Our Marks
19. Softball Before Baseball
20. Logo Misuse (the "Don't rotate" example uses the World-Famous Snack Shack logo)
21. Fonts (headlines, body, web and email sizes)
22. Logo Fonts (grouped by brand)
23. Color Contrast
24. Photography
25. Web and Email Color System
26. Social Media Graphics
27. Emoji Reference

Removed on November 29, 2026 at Paul's direction: the six per-brand Colors and Fonts pages, Little League Est. 1952 as its own page, Using Competitive Travel Marks, all rules lists on logo pages, and the approved-background rule (the Approved Backgrounds rows, the misuse example, and the checklist line; the misuse example is now "Don't add an outline"). "Alternate" is now "Secondary"; "Special Logos" is now "Special Edition Logos."

## Brand Palette

| Group | Name | Hex | CMYK | Pantone |
|---|---|---|---|---|
| Core | Lawrence Red | #FF0000 | 0, 100, 100, 0 | Warm Red C |
| Core | Lawrence White | #FFFFFF | 0, 0, 0, 0 | No ink |
| Core | Lawrence Black | #000000 | 0, 0, 0, 100 | Black 6 C |
| Neutral | Charcoal | #333333 | 0, 0, 0, 80 | Black 7 C |
| Neutral | Dugout Grey | #CCCCCC | 0, 0, 0, 20 | Cool Gray 3 C |
| Neutral | LTJBSA Grey | #B2B3B2 | 31, 24, 25, 0 | Cool Gray 5 C |
| Neutral | Aluminum Grey | #F4F6F8 | 2, 1, 0, 3 | None (print white) |
| Accent | Light Blue | #66CCFF | 60, 20, 0, 0 | 297 C |
| Accent | Light Purple | #898293 | 7, 12, 0, 42 | 7653 C |
| Accent | Softball Yellow | #EAE71C | 0, 1, 88, 8 | 395 C |
| Accent | Ewing Blue | #2B3073 | 63, 58, 0, 55 | 288 C |
| Accent | Carroll Green | #2F4A53 | 43, 11, 0, 67 | 7477 C |
| Accent | Storm Pink | #FF1493 | 0, 92, 42, 0 | 212 C |

Notes:
- The CMYK values for Red, Black, and Dugout Grey come from the original Thunder guide, and LTJBSA Grey's comes from the LTJBSA logo file. White is no ink. All other CMYK values are standard conversions.
- **Charcoal #333333** is the ink inside logo artwork: the Lawrence L, Snack Shack, and the MBC charcoal versions.
- **Dugout Grey #CCCCCC** is the grey inside the Thunder, Storm, and Little League ring logos.
- **LTJBSA Grey #B2B3B2** appears only in the Lawrence L ribbon. Every grey in the LTJBSA file keeps its original value.
- **Aluminum Grey #F4F6F8** is a light background color. In web and email it is the `--surface` token.
- **Pantone:** coated matches approved by Paul on November 29, 2026. Red is Warm Red C (he chose it over Bright Red C, the closest match, and 485 C). Dugout Grey is Cool Gray 3 C (over Cool Gray 2 C). The rest were the closest non-metallic match by CIEDE2000, measured against Pantone's published sRGB values.
- **Minimum print width (Placement page):** no-text icons 0.5 in; Lawrence L 0.75 in; Little League main, travel main, and World-Famous 1 in; Est. 1952, Storm Script, Thunder Wordmark, MBC Letters and Glove 1.25 in; Snack Shack Word Logo 1.5 in. Embroidery 2 in, or 2.5 in for the Little League main logo and Est. 1952.
- **Designer file names:** the no-text logos are `Storm_No-Text`, `Thunder_No-Text`, `Thunder_No-Text_Reverse`, and `Storm_Pink_No-Text` (renamed from "Alternate" on November 29, 2026).
- **Removed from the palette:** Charcoal 900 #16181B (replaced by Black #000000 everywhere in the guide), Medium Grey #666666, Blue Grey #353A4A, and the old Storm Pink #EA80B0.
- **Web and email tokens are unchanged:** the Web and Email Color System page keeps the design system's own tokens, including `--charcoal-900 #16181B` and `--surface`.

### Logo Backgrounds

There is no approved-background rule. Paul removed it from the guide on November 29, 2026.

## Fonts

| Use | Font | Notes |
|---|---|---|
| Headlines | League Spartan | Futura is also approved |
| Body text | Lato | |
| Web and email | Arial | Sizes are on the Fonts page |
| The Lawrence L | Chomsky Regular | The L is based on it |
| LTJBSA ribbon | Arial | |
| Little League Circle Patch, Est. 1952, and LAWRENCE wordmark | Boucherie Block Bold | |
| Little League Lawrence script | Brush Script Opti Regular | Castcraft Software (Optifont). File: `BrushScriptOpti-Regular.otf` |
| Thunder: THUNDER | Boucherie Block Bold Italic | Tracking -25, no stroke |
| Thunder: LAWRENCE | Franklin Gothic Heavy Italic | Tracking +100, 1 pt stroke. Regular is not used. |
| Storm: LAWRENCE | Open Sans ExtraBold | The word STORM is custom art, not a font |
| MBC: MERCER | Boucherie Block Regular | Not italic |
| MBC: BASEBALL CLUB | League Gothic Regular | Tracking +115 |
| Snack Shack World-Famous | Cubano Regular | |
| Snack Shack Word Logo | Varsity Team Bold | Juan Miguel Castillo. File: `VarsityTeam-Bold.otf` |

Open-licensed fonts are in `fonts/`. Licensed fonts (Boucherie Block, Brush Script Opti, Cubano, Franklin Gothic Heavy, Varsity Team) go in `fonts/licensed/`, which git ignores. See `fonts/README.md`.

## Special Edition Logos (pages 7 and 14)

**Intro line on both pages:** Special Edition logos need LTJBSA approval and are for a themed tournament or special event, one time only.

- **LTJBSA (page 7):** LTJBSA Flag (Lawrence L Logo.ai artboard 21).
- **Competitive Travel (page 14):** Storm Pink main and no text; Thunder Flag Hat (LT Flag Hat.ai), Beach and Beach Script (LT_Logo_beach.ai artboards 1 and 2); MBC Flag (MBC Logo Flag.ai artboard 1), Wave blue and pink (MBC Logo Pastel.ai artboards 1 and 3).

**Display:** logos with a white outline sit on navy #0A2340, a display color only and not in the palette.

**Still open:** the Thunder and LTJBSA Flag outline versions don't exist in the files yet. Paul is to create the artboards, and then they get added.

## Lawrence Little League Uniforms (page 10)

- **Paul's rules on the page:** uniforms are two colors, in any colors; every uniform has the LLL Circle Patch on the left sleeve; a sponsor name or logo may appear on the back and the right sleeve.
- **Placement and Size table (from the Alleson mockups):** LAWRENCE wordmark upper front 3 in tall; front number lower right 3 in; Circle Patch left mid sleeve 3 in; sponsor logo right mid sleeve 3 in; sponsor name upper back 2 in; sponsor logo upper back 3 in; back number center back 8 in. Numbers and sponsor names use Alleson's Elite font. One mockup (men's Electric Green, page 2) has the wordmark at 2.5 in; the other six say 3 in. The City Connect PDF has no text layer, so its sizes weren't read.
- **Left as is, at Paul's direction (November 30, 2026):** the City Connect jersey is three colors, has the Township seal (not the Circle Patch) on the left sleeve and the Lawrence L on the right, and uses the script on the front. The wordmark appears in each uniform's colors; the guide does not call this out as an exception to "never recolor."
- **Tee Ball:** removed from the guide and from the designer `logos/` folder on November 30, 2026.
- **Examples:** front and back mockups from Alleson (the vendor), taken from two PDFs Paul supplied on November 30, 2026 (`2025 LLB Minors AAA-2` and `City Connect Jersey`). The images are in `src/build/uniforms/`. Shown: Scarlet and White (Chick-fil-A Lawrenceville on the back), Electric Green and Navy (Pickup Power Washing logo on the back), Royal and Vintage White (Children's Hospital of Philadelphia logo on the back), Charcoal and Electric Blue (Kampus Klothes on the back), and the Lawrence City Connect jersey (red, white, and ice; script front, player name on the back). The Gorecki Construction logo is on the right sleeve of the four standard mockups.
- **Duplicates skipped:** the AAA-2 PDF has seven pages but five colorways; pages 1 and 4 (Scarlet), 2 and 5 (Green), and 3 and 7 (Royal) repeat. Page 4 was used for Scarlet because it shows a sponsor name on the back.

## Competitive Travel Uniforms (page 15)

- **Jerseys, front and back:** Lawrence Storm (red, grey sleeves), Lawrence Thunder (grey button-front, black sleeves), and Mercer Baseball Club (black, glove logo) are ProLook mockups Paul supplied as images on November 30, 2026; Thunder Beach (Special Edition, Columbia blue) is from the Alleson `Thunder_Beach` mockup PDF.
- **Cap:** Mercer Baseball Club cap, front and back views only (no side views), from the Richardson `CUSTOM ULTRA ON-FIELD TECH PACK` proof: black, red eyelets and button, glove logo front, US flag back.
- **Cleanup:** the ProLook back views had the design tool's selection handles (close, rotate, move, resize) on them. These were removed by mirroring the matching patch from the other side of the jersey, and the Thunder back's "A" was rebuilt from its own left half. The images are in `src/build/uniforms/` (`tu_*.png`).
- **Placement and Size table:** jersey sizes from the Thunder Beach mockup (team logo upper front 6 in, front number lower left 4 in, sleeve logos 3 in, player name upper back 2 in, back number center back 8 in); cap sizes from the Richardson proof (front 3D embroidery 2.36 x 2.36 in, back flag flat embroidery 1.41 x 0.89 in). The ProLook mockups had no size data.
- **No rules text and no captions** on this page; Paul gave no rules for travel uniforms and asked for the team-name captions to be removed (November 30, 2026).

## Logo Source Map

The originals live in `source-artwork/` in this repo. The working copies are in the shared drive `G:\Shared drives\Branding and Artwork\<brand>\Logos & Icons\`. Artboard numbers follow the Illustrator Artboards panel order. Name suffixes: K or B = black, R = red, W = white, G = grey, T = transparent background.

| Guide image | File | Artboard |
|---|---|---|
| LTJBSA logo (The Lawrence L) | Lawrence L Logo.ai (was LTJBSA.ai) | 12 |
| Little League main | LLL Circle Patch.ai | 1 |
| Little League script: red field / black / All-Stars | LLL Script.ai | 5 / 6 / 2 |
| Est. 1952 red / white / black | LLL 1952 Logo.ai | 1 / 2 / 3 |
| LAWRENCE Wordmark: red, white, and red (LAWRENCE_RWR) / black with red outline (LAWRENCE_BR) / red with white outline (LAWRENCE_RW) | LLL LAWRENCE Wordmark.ai | 8 / 6 / 9. Artboard 8's artwork runs past its artboard, so it renders with the `grow` option. Artboards 1 to 5 use off-brand #FF3333 and #231F20. Font: Boucherie Block Bold (noted on the Logo Fonts page). |
| Thunder main / alternate | LT Thumderman.ai | 7 / 5 |
| Thunder main on black field / no text on black field (not in the guide) | LT Thumderman.ai | 10 / 8 |
| Thunder Wordmark: grey shadow / black field / red field | LT Wordmark.ai | 2 / 5 / 9 |
| Storm main / no text / main on black field | Storm Bolt Logo.ai | 21 / 1 / 8 (STORM_Icon_Word_Reverse_BWGR) |
| Storm Pink main / alternate | Storm Bolt Logo.ai | 22 / 10 |
| Storm Script black / red / Storm Pink | Storm-Script.ai | 1 / 2 / 3, as supplied (#FF0099 renders as Storm Pink #FF1493) |
| MBC main / glove / reverse | MBC Logo Main.ai | 45 / 25 / 40 |
| MBC Letters and Glove: white / black / red | MBC Letters and Glove.ai | 1 / 2 / 3 |
| Snack Shack Word Logo / World-Famous white on red / World-Famous white | Snack Shack Logo.ai | 3 / 4 / 1 |
| Snack Shack World-Famous white on black / black (transparent, for white backgrounds) | Snack Shack Logo.ai | 5 / 6 |

Supplied as images, not Illustrator files: the Tee Ball logo (no longer in the guide or the designer folder), the official Little League logo (no longer in the guide), the softball and baseball wordmarks, and the We Are graphic.

## Illustrator Color Swaps (summary)

The full list is in `docs/LTJBSA_Illustrator_Color_Swaps.pdf`. What is still open as of November 29, 2026 is in `docs/color-swap-status.md`.

| Old color | New color | Files |
|---|---|---|
| Off reds: CMYK 0, 91, 82, 0; CMYK 0, 99, 100, 0; #CC0033; #EC1E24 | Red #FF0000 | LTJBSA, LLL Circle Patch, LLL Script, Snack Shack, LT Wordmark |
| Old charcoals | Charcoal #333333 | LTJBSA, Snack Shack |
| Rich black CMYK 75, 68, 67, 90 | Black #000000 | All files that use it |
| #999999, #C4C7C9, #C3C5C7, #CCCBCB | Dugout Grey #CCCCCC | Storm Bolt, LT Thumderman, LT Wordmark |
| #EA80B0 | Storm Pink #FF1493 | Storm Bolt |

Other changes:
- **LLL 1952 Logo.ai:** remove the outline on artboard 1, make artboard 2 solid white with no red outline, and change artboard 3 from charcoal to black. (done)
- **Storm-Script.ai:** delete the stray teal line.
- **Snack Shack Logo.ai:** add a black World-Famous artboard (done: artboards 5 and 6).

The guide's images were already recolored to these values, so they show the target colors before Paul updates his files.

## How to Rebuild the PDF

From the repo root:

1. `pip install -r requirements.txt` and install Poppler (for `pdftocairo`) and Chrome.
2. Put the licensed fonts in `fonts/licensed/` (see `fonts/README.md`).
3. Edit `src/build_guide.py`. It holds every page, the palette (`PAL`), and the CMYK overrides (`CMYK`). The Contents list is built from each page's `toc=` title, so page numbers update on their own.
4. If logo artwork changed on the Drive, run `python tools/sync_artwork.py`. It copies changed masters into `source-artwork/` (the mapping is in `tools/artwork_sources.json`), re-renders those logos with `tools/render_logos.py` (artboards in `JOBS`, color swaps in `MAP`), refreshes `logos/`, rebuilds the PDF, and writes `docs/color-check.md`.
5. Run `python tools/build_pdf.py` (add `--swaps` to rebuild the swap list too).
6. Look at every page. Pages are fixed at 8.5 x 11 in, and anything past the footer is cut off.

Other tools: `tools/ai_colors.py` lists the colors on each artboard, and `tools/ai_artboards.py` reads artboard names from an Illustrator file.

## Related

- **LTJBSA Design System:** the web and email spec, packaged as the `ltjbsa-designer` skill. The Web and Email Color System, Fonts (web sizes), and Emoji Reference pages come from it.
- **Competitive travel marks:** owned by professional entities. As a non-profit, LTJBSA may use them with no paid services or sponsorships, never in the owners' colors, and with no trademark claims.
