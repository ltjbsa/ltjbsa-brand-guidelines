# LTJBSA Brand Guidelines: Onboarding Notes

Use this file to start a new chat about the LTJBSA brand guidelines. It records what was built, every decision made, and how to rebuild the PDF.

Last updated: December 30, 2026 (Snack Shack pages: vertical Script logos, Store Front Sign, and Retro Logo added; Word Logo and QR posters removed; 21 masters; guide is 28 pages)

## Handoff: Start Here

Read this section first if you are picking up this work in a new chat. Everything below it is the reference: page order, palette, fonts, logo sources, and how to rebuild.

### Where everything lives

| What | Where |
|---|---|
| GitHub repo (private) | `ltjbsa/ltjbsa-brand-guidelines`, branch `main` (moved from the `czaradio` account by December 29, 2026; earlier name `ltjbsa_brand_guidelines`; old addresses redirect). Attach it with `add_repo` as `ltjbsa/ltjbsa-brand-guidelines`; agents push to it. |
| Paul's local clone | `D:\Code\ltjbsa-brand-guidelines` (Windows; renamed from `ltjbsa_brand_guidelines` by December 1, 2026, remote set to the new address). He runs `git pull` there after each push. |
| Illustrator masters | Google shared drive `G:\Shared drives\Branding and Artwork`, folders `01 LTJBSA` to `07 Fonts`. The Drive copies are the masters; `source-artwork/` holds synced copies under their older repo names. Since about December 3, 2026 the Drive folders and files use prefixed names (`LTJBSA-LawrenceLLogo`, `SS-Logo`, `LLL-1952Logo`, `ST-BoltLogo`, `TH-ThundermanLogo`, `MBC-LogoMain`, and so on; `Storm-Script` kept its name). `tools/artwork_sources.json` maps each Drive path to its repo name. |
| Published copy for Paul | `G:\Shared drives\Branding and Artwork\00 Brand Guidelines`: `LTJBSA_Brand_Guidelines.pdf`, `brand.md`, `LTJBSA_Brand_Guidelines_Source.zip` (repo snapshot made with `git archive`, last refreshed December 27, 2026), and a `fonts` folder. Copy all three files after each pushed change. An older `LTJBSA_Illustrator_Color_Swaps.pdf` is still there; it left the repo on December 6, 2026 and is no longer updated. |
| Project doc | The claude.ai Project "LTJBSA Brand Guidelines" holds a copy of this file as `brand.md` at the top level of its Context (it was `claude/brand.md` until December 6, 2026). Keep it identical to `docs/brand.md`. |
| Licensed fonts | `D:\Code\ltjbsa-brand-guidelines\fonts\licensed` and `00 Brand Guidelines\fonts\licensed`. Not in git. |
| Illustrator scripts | Paul's own, brand-neutral repo `czaradio/czapps_illustrator` on GitHub, private; local clone `D:\Code\czapps_illustrator`. Four scripts: Color Mapper, Artboard Renamer, Palette Editor, Text Block (Sergey Osokin's MIT script, v0.4.1, copied as is). Nothing in the scripts may be named for LTJBSA. The LTJBSA and LTJBSA Core palettes ship in its `palettes\` folder (Paul, November 30: "the palette files can live with the Illustrator files"). Install: `git pull`, then `.\install.ps1` (no arguments), click Yes on the admin prompt, restart Illustrator. Palettes go to `%APPDATA%\czapps\palettes`; scripts to Illustrator's `Presets\<lang>\Scripts\czapps`. This repo still has `illustrator\*.palette.txt` and `tools/check_palette.py --write` (open item 12). |

### The routine after every change

1. Edit `src/build_guide.py` (pages), `tools/render_logos.py` (`JOBS`, `MAP`), or `tools/artwork_sources.json` (Drive masters and designer file names).
2. Rebuild: `python3 tools/render_logos.py <key>` for any changed logo, then export the designer PNGs (`sync_artwork.export_logos`, or `python tools/sync_artwork.py --rebuild` on Paul's PC), then `python3 tools/build_pdf.py`.
3. Look at every page you touched. Pages are fixed at 8.5 x 11 in and anything past the footer is silently cut off. Render with `pdftoppm -r 50` and view the images.
4. Update `README.md` page references (Logo Misuse, Content Standards, Using Little League Marks, Logo Fonts, Color Contrast) and this file. If `PAL`, the CMYK values, or `MAP` changed, run `python3 tools/check_palette.py --write` so the Illustrator palette stays in step.
5. Commit with the session's attribution trailer, then push: `git -c push.negotiate=true push -q origin main`.
6. **Always copy to the Drive, unasked, after every push.** Copy all three files to `G:\Shared drives\Branding and Artwork\00 Brand Guidelines`: `LTJBSA_Brand_Guidelines.pdf`, `docs/brand.md`, and `LTJBSA_Brand_Guidelines_Source.zip` (rebuild it with `git archive --format=zip -o <tmp>/src.zip HEAD` after the push, so it matches `main`). Then check each copy is byte-identical (`cmp`) and say so in the reply. Overwriting these three is expected; never delete anything else there.
   - On Paul's PC (Claude Code, `D:\Code\ltjbsa-brand-guidelines`): G: is mounted, so a plain `cp` works.
   - In a cloud session: use `device_commit_files` with `force: true`; the source zip is over 25 MB, so send it by `fileUuid` (see the notes below).
   - Also replace `brand.md` in the claude.ai Project. A cloud session writes it directly. Claude Code on the PC does it in Paul's Chrome (Claude in Chrome): open the project, click **Context**, upload `docs/brand.md` with the dialog's file input, check the new copy shows the new size and "just now", then remove the old `brand.md` with its **⋯** menu, **Remove from project**, **Remove file**. Upload first, remove second, so the project is never without it.
   - (Paul, December 6, 2026: "next time we make updates you know to also copy to drive.")
7. Send Paul the PDF and a reply in his format (below).

### Working with Paul

- **Reply format:** start with "Summary:" and the direct answer. Then numbered decisions, each with lettered options and one marked "(recommended)". Then concise bullets. He answers by number ("1-a, 2-b"). Before acting on an ambiguous or partial answer, say how you read it.
- **Complete work only:** full files, no placeholders. Don't reword his text unless asked; propose first.
- **Standing rules:** see Ground Rules below. The ones most often at risk: never write "L-City", never mention vector files, softball before baseball, Storm then Thunder then MBC, and never recolor a logo.
- **Never delete or recommend deleting** masters, originals, or anything on G: without asking first, even when a request says "move". Copy, then ask what to do with the originals (Paul, November 30, 2026).
- **Precedents:** when a logo comes off the guide, Paul has also removed its designer PNG from `logos/` (MBC Flag Outline; Tee Ball was removed and then restored). Ask before removing others.

### Agent environment notes (cloud session with the Claude desktop bridge)

- **The repo** is attached with `add_repo` (push access) and cloned at `/home/claude/ltjbsa_brand_guidelines`. The licensed fonts are not in git: stage them from `D:\Code\ltjbsa-brand-guidelines\fonts\licensed` with `device_stage_files` and copy them into `fonts/licensed/`, or the Logo Fonts page falls back to default fonts.
- **The G: drive is not mounted in `device_bash`.** Reach it only with `device_list_dir`, `device_stage_files`, and `device_commit_files`. No moves or deletes on G:, so cleanup there is done with a PowerShell script Paul runs. The Google Drive connector cannot see this shared drive.
- **To sync masters:** stage the 17 `.ai` paths from `tools/artwork_sources.json` (they land in `/mnt/user-data/uploads/Branding and Artwork/...`), then run `python3 tools/sync_artwork.py --drive-root "/mnt/user-data/uploads/Branding and Artwork"`. Before committing, check any changed master with `tools/ai_colors.py` and a quick `pdftocairo` render, and compare any changed PNG in `logos/` with its previous version. If Paul says he fixed a file but it shows as unchanged, check its modified time with `device_list_dir`: Google Drive may still be uploading it.
- **`device_commit_files`** takes at most 25 MB from a staged path. For bigger files, send them with `SendUserFile` first and commit by `fileUuid`.
- **Copies through `/mnt/user-data/outputs`** re-encode PNGs, so never copy repo PNGs back to Paul's clone that way. He uses `git pull`.

### Open items (as of November 30, 2026)

| # | Item | Owner | Notes |
|---|---|---|---|
| 1 | Snack Shack Logo.ai still has #221F1F (old charcoal) on artboards 2 and 3. | Paul, optional | Swap it to Charcoal #333333. Cosmetic only: `MAP` in `render_logos.py` already renders it as #333333, so the guide and `logos/` are correct. |
| 4 | Player names on the Competitive Travel uniform backs: "PEZZICOLA" (Storm, Thunder) and "HUGHES" (MBC). | Paul to decide | Recommended: Paul re-exports the three ProLook backs with "PLAYER NAME" and nothing selected, then swap them into `src/build/uniforms/tu_*.png` (front and back pair, transparent background). Not yet answered. |
| 5 | Rules text for the Competitive Travel Uniforms page. | Paul to decide | Recommended: none. Not yet answered. |
| 6 | Thunder and LTJBSA Flag outline artboards. | Paul | Not created yet. The MBC Flag outline has since been removed from the guide, so ask whether these are still wanted. |
| 7 | Designer PNG not shown in the guide: `05-Thunder/Thunder_No-Text_Reverse.png` (the white World-Famous is now on the Snack Shack page). | Paul to decide | By precedent, offer to remove them. |
| 8 | Logo Suite: the Circle Patch tile keeps the subtext "Lawrence Little League, est. 1952." | Paul to confirm | He asked to remove subtext only for the Lawrence L and the travel logos. |
| 9 | Varsity Team Bold license is unknown (free-font site, no license text). | Paul | Check before sharing the file. |
| 11 | First real run of the Color Mapper, the Artboard Renamer, and `install.ps1`. | Paul | All tracked in the `czapps_illustrator` repo; only tested against mocks. Old copies `LTJBSA_Brand_Color_Swap.jsx` and `LTJBSA_Artboard_Renamer.jsx` in `Documents\Settings\Adobe` are superseded and can be deleted. |
| 12 | Duplicate LTJBSA palette files: `illustrator\` in this repo and `palettes\` in czapps_illustrator. | Paul to decide | Recommended: remove this repo's copies and the `--write` step (asked November 30, not answered). |
| 13 | First install (November 30, 7:05 PM): palettes installed; the admin window closed early (exit code -1073741510, 0xC000013A), so the script copy is unconfirmed. | Paul | Check `C:\Program Files\Adobe\Adobe Illustrator*\Presets\*\Scripts\czapps` for 4 .jsx files; if missing, re-run and let the admin window close itself. Offered (not answered): have the installer log the admin step. |

### Decision log, November 29 to 30, 2026 (newest last)

- Reorganized the guide by brand: Primary, Secondary, then Special Edition pages. Removed "Alternate" (now Secondary) and the per-brand Colors and Fonts pages. One Fonts page and one Logo Fonts page.
- One "Colors" strip per logo page. Removed every rules list on logo pages and the approved-background rule. Restored Using Little League Marks (removed by accident).
- Approved Pantone colors and minimum print widths (both on the Placement page and in the palette).
- Never recolor applies to every logo, including Snack Shack. Sponsor logos may appear with ours only on uniforms.
- Renamed the "Alternate" designer files to "No-Text".
- Little League: removed Tee Ball; added the LAWRENCE Wordmark (artboards 8, 6, and 9; Boucherie Block Bold); added the Lawrence Little League Uniforms page with an Alleson sizing table. The City Connect jersey and the uniform wordmark colors were left as is.
- Competitive Travel: Primary labels are Bolt, Thunderman, and Glove (plus "No Text" versions); added the Competitive Travel Uniforms page (ProLook jerseys, Thunder Beach, MBC cap, sizing table); removed the MBC Flag Outline from the guide and from `logos/`.
- Removed all color and field subtext from tile captions. Wordmark tiles are labeled by outline.
- Page order: Who We Are, Brand Colors, all logo pages, Placement, Content Standards, Softball Before Baseball, Logo Misuse, Fonts, Logo Fonts, Color Contrast, Photography, Web and Email, Social Media, Emoji.
- Source review fixes (November 30): "softball glove emoji" corrected to the softball emoji 🥎; the Color Contrast note now points to the Web and Email Color System page by name (it said "next page," which broke when Photography moved); Content Standards lists Storm before Thunder and now includes Snack Shack; the Emoji Reference Programs table lists 🥎 before ⚾ (the design system's own table has ⚾ first). Avoid "next page" references; name the page instead.
- Second review (November 30): Tee Ball logo restored (LL Secondary page, designer file, Which Logo to Use row, 1 in print / 2.5 in embroidery). Which Logo to Use has a Special Edition row. White World-Famous added to the Snack Shack page (on black). Clear space is now 15% of logo width, never under 16 px or 0.125 in. Embroidery and One-Color Printing section added to the Placement page (Lawrence L, Circle Patch, travel No Text). Logos Together moved to the Logo Misuse page to make room. CMYK proofing and Pantone note added to Brand Colors. Pantone and print minimums were already in place.
- Follow-up (November 30, Paul): clear space is 20% of logo width (not 15%), never under 16 px or 0.125 in; the demo shows 18 px on a 90 px logo. The Lawrence L, Circle Patch, and travel No Text logos may be printed as a solid single-color version in one brand color, the only exception to never recolor. Embroidery is not limited to those three; the table keeps embroidery sizes for every logo.
- One-color ink (November 30, Paul chose 1-b): keep "one brand color," meaning any of the 13 palette colors.
- Full sync (November 30, 12:50 ET): all 16 masters staged from the drive. Fifteen matched the repo. Snack Shack Logo.ai differed but is still the unfixed version, so the repo copy was kept (open item 1). Every logo re-rendered with `--rebuild`; no designer PNG changed, and `logos/` matches the `logo_exports` list exactly (nothing missing, nothing extra). `docs/color-check.md` unchanged.
- Recheck (November 30, 1:00 PM ET): Storm-Script.ai fixed on the Drive (artboard 3 is now #FF1493) and synced; renders unchanged. Font cleanup done: `00 Brand Guidelines\fonts\_dup` holds 35 files (23 in `top-level`, 12 in `licensed`). Snack Shack Logo.ai still unchanged on the Drive (open item 1). Open items 2 (Storm-Script) and 3 (fonts) closed; later items keep their numbers.
- Snack Shack synced (November 30, 1:15 PM ET): the Drive file was saved at 1:08 PM. Varsity Team Bold is embedded and the Word Logo renders in it; #EE3C39 is gone (now Red #FF0000). #221F1F is still on artboards 2 and 3 but renders as Charcoal #333333 (open item 1, optional). `Snack-Shack_Word-Logo.png` re-rendered and matches the previous image. The repo no longer holds back any master.
- Color Mapper (November 30, 1:35 PM ET, Paul asked for a universal tool): `tools/illustrator/LTJBSA_Brand_Color_Swap.jsx` was rewritten, same file name. It works on any Illustrator file: lists every color (paths, text, global/spot and plain swatches) with a swatch, value, and use counts; the user maps each to one of the 13 brand colors from a clickable palette, or keeps it; old LTJBSA colors (`KNOWN`, identical to `MAP`) and remembered choices are pre-filled; Suggest nearest uses CIE Lab distance; Show selects the artwork; scope can be the selection. Choices are saved to `Folder.userData/LTJBSA/color_map.txt`. Gradients, patterns, images, and symbols are counted, not changed. Tests: `node tools/illustrator/test_color_mapper.js` (pure helpers, KNOWN vs MAP, and a full mock run). Not yet run in real Illustrator.
- Artboard Renamer (November 30, 4:45 PM ET, Paul chose 1-a, 2-b, 3-a with "_t", 4-a): `tools/illustrator/LTJBSA_Artboard_Renamer.jsx` names artboards `PREFIX_Name_SUFFIX`. Suffix = background color (a filled shape covering 98% or more of the artboard) first, then other colors by area, each once; no background adds a separate lowercase `_t` (Paul's choice, matching files like `..._Black_t.png`). Black is **K** (Paul chose K over B; older names such as `LAWRENCE_BR` and `BWGR` use B). Letters: R, W, K, C Charcoal, G Dugout Grey, LG, AG, LB, LP, Y, EB, **DG Carroll Green** (the agent changed CG to DG because C+G would read the same), P Storm Pink, X off-brand. Global Prefix and Name; each row can override Name and Suffix, toggle `_t`, or be left alone; empty artboards skipped by default; duplicates get `_2`. Tests: `node tools/illustrator/test_artboard_renamer.js` (also checks its colors match the Color Mapper's).
- Scripts made brand-neutral (November 30, 5:15 PM ET, Paul: "these are tools for me personally"; chose 1-a, 2-a, 3-a, 4-a): renamed **Color Mapper** and **Artboard Renamer**, moved out of this repo to Paul's own repo `czapps-illustrator` ("czapps" is his personal-development name, from his nickname "the czar"). All brand details now come from `*.palette.txt` files (colors with hex, CMYK, and renamer code; swaps; skip-files; clear-suffix; off-brand letter), chosen from a Palette list in each script, last one remembered; remembered Color Mapper choices are per palette. `tools/illustrator/` was removed from this repo; `illustrator/LTJBSA.palette.txt` (generated from PAL and MAP by `tools/check_palette.py`) replaces the built-in tables. Toolbar access is through Actions panel buttons (steps in the czapps-illustrator README); no floating panel.
- Palette Editor (November 30, 5:45 PM ET, Paul chose 1-a, 2-a, 3-a, b, c): a third czapps script that creates and edits palette files (hex and RGB linked; CMYK converted until typed, then kept and marked `| print`; import from Swatches or selection; send to Swatches as a group of global swatches; edit swaps and skip files). The palette format gained an optional fifth part, `| print`. `tools/check_palette.py` now marks the five colors with CMYK overrides in `build_guide.py` (Lawrence Red, White, Black, Dugout Grey, LTJBSA Grey) as `print`. The LTJBSA palette should be changed in the guide and regenerated, not in the Palette Editor. Also added: five Suite Design System palettes in czapps-illustrator (plain files, standard CMYK).
- Short palettes (November 30, 5:50 PM ET, Paul: "5-8 colors max"; chose 1-a, 2-a, 3-a): every bundled czapps palette (Suite themes, Snack App, Schedule App) cut to 8 colors, and a czapps test enforces 8 or fewer. LTJBSA keeps its 13-color guide palette; `LTJBSA Core.palette.txt` (7: Lawrence Red, White, Black, Charcoal, Dugout Grey, LTJBSA Grey, Aluminum Grey; 16 of the 18 swaps, the Storm Pink ones dropped) was added beside it and is generated and checked by the same tool.
- SVG export folder (November 30, 6:50 PM ET, Paul asked to move every guide SVG to `C:\Users\czaradio\OneDrive\Desktop\svgs`, renamed, in brand colors): 166 SVGs from the 16 masters' `SVG` folders copied there, renamed `PREFIX_Name_SUFFIX` (prefixes LLL, Storm, Thunder, MBC, Snack_Shack, LTJBSA; names from the guide labels, e.g. Bolt, Bolt_No_Text, Thunderman, Glove, Letters_and_Glove, Est_1952, Circle_Patch, World_Famous, Lawrence_L, Lawrence_L_Banner). 12 files recolored: #CBCBCA and #CCCCCB to Dugout Grey, #676767 and #221F1F to Charcoal, #231F20 to Black, #FF3333 to Red, #F2F2F2 to White, plus the small built-in picture in the Snack Shack Central Park logo. The 10 Special Edition SVGs keep their colors (`X` in the suffix). The originals stay on G: untouched (Paul chose 1-a, 6:55 PM ET: keep them; the `svgs` folder is a working set). The agent wrongly recommended deleting them with a script (`Remove-Original-SVGs.ps1`); Paul flagged that as a dangerous assumption. Never recommend deleting masters or originals; ask first. `svg_rename_map.csv` lists old and new names. Source problems noted, not fixed: both Snack Shack word logos use live text; the Thunderman wordmark artboards cut off "THUNDER".
- Matching names (November 30, 6:48 PM ET, Paul chose 1-b): when names match, every file in the group gets a variant letter before the colors (`MBC_Glove_No_Text_A_KWR_t` to `_F_KWR_t`) instead of `_2` at the end. Built into the czapps Artboard Renamer (commit 935ad29, pushed to `czaradio/czapps_illustrator` when Paul created the repo) and applied to the 53 matching files in the svgs folder.
- Thunder Beach uniform (December 1, 2026, Paul): the Beach image on the Competitive Travel Uniforms page (`src/build/uniforms/tu_beach.png`) now shows the front and back from page 5 of `69046151-18040_THUNDER_R5.pdf`, with the red callout lines removed. Only page 15 changed; it was spliced into the existing PDF because the licensed fonts were not available to this session. Paul then had the note under the Placement and Size table removed: first "Jersey sizes are from the Thunder Beach mockup (Alleson)." (21:25 ET), then "Cap sizes are from the cap proof (Richardson)." (21:59 ET), so the table has no note. The table values stay.
- Snack Shack captions (December 1, 2026, 21:59 ET, Paul): all subtext under the logos on page 16 removed (the four "World-Famous" tiles and the "Word Logo" tile). Full rebuild with the licensed fonts; only pages 15 and 16 changed.
- Drive sync check (December 4, 2026, 15:45 ET, Paul asked to confirm the repo has the latest G: files): every master had been renamed on the Drive, so `tools/artwork_sources.json` pointed at paths that no longer exist. All 16 were found under their new names and the file was updated. Twelve were byte-identical to the repo. Four differed (Lawrence L, Snack Shack, Storm-Script, Thunderman): only their artboard names changed (Paul's Artboard Renamer, e.g. `L_City_Red_Black` to `LTJBSA_LawrenceL_CRWLG_t`); artboard count and order are the same, so `JOBS` in `render_logos.py` still points at the right artboards. Re-rendered: every guide image and designer PNG is pixel-identical, so the PDF was not rebuilt. Only the 4 masters and `artwork_sources.json` were committed. Seen, not changed: the renamer gave an `X` (off-palette) code to Storm-Script artboard 3 (Storm Pink #FF1493, a brand color, so the run likely used the LTJBSA Core palette, which has no Storm Pink; Paul renamed it `Storm_Script_P_t` at 15:42 ET and re-exported the PNG, SVG, and WebP files as `_P_t`; synced, renders unchanged) and to Lawrence L artboards 4, 9, 13, 14, and 17 (#CBCBCA, and #676767 on 13; none are used in the guide). `07 Fonts\licensed` on the Drive holds only Brush Script Opti and Varsity Team (both match the repo's copies); the repo does not pull fonts from the Drive.
- Lawrence Arc Wordmark (December 6, 2026, Paul chose 1-b, 2-a, 3-b): page 10's table row "LAWRENCE wordmark" is now "Lawrence Arc Wordmark", the sentence "From the Alleson uniform mockups." was removed, and a note names the art file ("Art file: LLL-UniformArcWordmark, one version per Alleson uniform color."). Nothing was added about recoloring (3-b). The master `03 LLL/Uniforms & Spirit Wear/LLL-UniformArcWordmark/LLL-UniformArcWordmark.ai` is now in `tools/artwork_sources.json` (repo copy `source-artwork/03-LLL/LLL-UniformArcWordmark.ai`; 17 masters) and its 142 PNGs (71 uniform colors, standard and @4x, Drive names `LLL_UniformFront_<code>_t`, the two-letter codes are uniform colors, not palette letters) are in `logos/02-Little-League/Uniform-Arc-Wordmark/`, copied as is. These PNGs are not renders and are not in `logo_exports`, so the sync script does not refresh them: re-copy them by hand when the Drive exports change. SVG and WebP exports were not added. The wordmark is not shown in the guide and has no `JOBS` entry. Page 10 was spliced into the existing PDF because the licensed fonts were not available (a full build changed only page 22 otherwise).
- Drive copy (December 6, 2026, Paul): the guide PDF and brand.md copied to `00 Brand Guidelines`, the color-swap PDF added there for the first time, and the source zip rebuilt from `main` with `git archive`. Open item 10 closed; later items keep their numbers.
- LAWRENCE wordmark refresh (December 27, 2026, Paul chose wordmark only): synced the two masters that had changed on the Drive, LLL LAWRENCE Wordmark.ai (letter spacing and outlines adjusted) and Storm Bolt Logo.ai (its five guide logos render identically). The three wordmark PNGs in `logos/` were refreshed and only page 9 of the PDF changed. The Snack Shack circle logo (`SS-CircleLogo.ai`) and the other new Drive logos were not added to the guide. `src/build_guide.py` now writes its HTML as UTF-8; the build had failed on Windows because of the emoji.

## Snack Shack (pages 16 and 17, December 30, 2026)

- **Primary (page 16):** Circle Logo, solid red as the main version with the red outline beside it (`SS-CircleLogo.ai` artboards 1 and 7); World-Famous square in red outline, red, black outline, and black (`SS-World Famous.ai` artboards 3, 6, 4, 7); Script, the vertical versions without the star, black outline and ice outline (`SS-Script.ai` artboards 2 and 5).
- **Secondary (page 17):** Got It artwork in one row, labeled "Swoosh" (navy, green) and "Home Plate" (ice, yellow); Store Front Sign (`SS-BuildingSign.ai` artboard 3; not the older `Snack_Shack_*` sign files); Retro Logo, Paul's name for the Diner Sign (`SS-Diner Sign.ai` artboard 1). Intro, approved by Paul: "The Store Front sign, the Retro Logo, and the "Got It" artwork for promoting Snack Shack ordering."
- **Removed December 30 (Paul):** the Word Logo (from pages 5, 16, the minimum print width table, and Logo Fonts) and the QR posters E and F, including their designer PNGs, renders, and the render job. `source-artwork/02-Snack-Shack/Snack Shack Logo.ai` stays in the repo: its Drive folder `SS-Logo` no longer exists, so ask before deleting it.
- **Off-palette, left as drawn:** the Retro Logo ice fill #B8E5FF and the Script ice outline #34C6F4.
- The old stacked World-Famous artwork is out of the guide. The cover still reads "Version Nov 2026" at Paul's choice.
- Logo Fonts: Cubano, Yellowtail, Alfa Slab One, and Bahnschrift (Circle Logo curved lettering only).
- **Fonts on Paul's PC:** `S:\Fonts` holds all his fonts, one folder per family (Paul, December 30, 2026). Bahnschrift comes from Windows; a copy is in `D:\Code\ltjbsa-brand-guidelines\fonts\licensed\Bahnschrift.ttf` for cloud rebuilds.

## What Exists

| Deliverable | Description |
|---|---|
| `LTJBSA_Brand_Guidelines.pdf` | The 28-page guide for designers: logos, colors, fonts, usage rules. It replaces the old Lawrence Thunder color guide (2021), which is retired. |
| This git repository | Everything above plus the Illustrator sources, logo PNGs, fonts, and the scripts that build the guide. See the README. |
| `docs/brand.md` | This file. |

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
- Never recolor any logo. This applies to every logo, Snack Shack included (Paul, November 29, 2026). One exception: the Lawrence L, Circle Patch, and travel No Text logos may be printed as a solid single-color version for one-color printing (Paul, November 30, 2026).
- Bahnschrift is not a brand font. It is listed only for the curved lettering of the Snack Shack Circle Logo (Paul, December 29, 2026).

## Page Order (28 pages)

Each brand section runs Primary Logos, Secondary Logos, then Special Edition Logos. A brand with nothing for a page skips it. Logo pages carry a logo name label and a one-line intro only, with no rules text. Each logo page has one "Colors" strip under its intro, showing every palette color used on that page. Special Edition pages have none. Tile captions carry no color or field subtext ("Black field", "Red", "White on red", and so on were removed November 30, 2026); the Logo Suite's travel tiles show team names only. The Contents list is generated from the page titles, and the order is set by `ORDER` in `src/build_guide.py`.

1. Cover
2. About this guide and Contents (includes "LTJBSA Programs")
3. Who We Are
4. Brand Colors
5. Logo Suite: LTJBSA ("Lawrence L," alone on its row, no subtext); Lawrence Little League (Circle Patch, Est. 1952 red, Script black on white); Competitive Travel (main logos only, team names with no subtext); Snack Shack
6. LTJBSA Primary Logos (the Lawrence L)
7. LTJBSA Special Edition Logos (LTJBSA Flag)
8. Lawrence Little League Primary Logos (Circle Patch)
9. Lawrence Little League Secondary Logos (Est. 1952 red, black, white; Wordmark labeled White and Red Outline (artboard 8, LAWRENCE_RWR), Red Outline (artboard 6, LAWRENCE_BR), and White Outline on black (artboard 9, LAWRENCE_RW); Script red field, Script black, All-Stars Script; Tee Ball). Tee Ball was removed and restored on November 30, 2026.
10. Lawrence Little League Uniforms (added November 30, 2026; see Uniforms below)
11. Using Little League Marks (restored November 29, 2026; it had been removed by accident)
12. Competitive Travel Primary Logos. Labels (Paul, November 30, 2026): Storm "Bolt", "Bolt" (black field), "Bolt No Text"; Thunder "Thunderman", "Thunderman" (black field), "Thunderman No Text"; MBC "Glove", "Glove" (black field), "Glove No Text".
13. Competitive Travel Secondary Logos (Storm Script red, black, Storm Pink; Thunder Wordmark grey shadow, black field, red field; MBC Letters and Glove red, black, white)
14. Competitive Travel Special Edition Logos (Storm Pink main and no text; Thunder Flag Hat, Beach, Beach Script; MBC Flag, Wave blue and pink). The MBC Flag outline was removed from the page and from the designer `logos/` folder on November 30, 2026.
15. Competitive Travel Uniforms (added November 30, 2026; see Competitive Travel Uniforms below)
16. Snack Shack Primary Logos (Circle Logo; World-Famous; Script), followed by Snack Shack Secondary Logos (Got It Swoosh and Home Plate; Store Front Sign; Retro Logo) on the next page. See Snack Shack below.
17. Placement, Size, and Clear Space (clear space 20% of width; Size; Logo Files; Embroidery and One-Color Printing; Minimum Print Width; Which Logo to Use)
18. Content Standards for Our Marks
19. Softball Before Baseball
20. Logo Misuse (the "Don't rotate" example uses the World-Famous Snack Shack logo; Logos Together; Quick Checks)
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
- **Minimum print width (Placement page, Paul approved November 29, 2026):** no-text icons 0.5 in; Lawrence L 0.75 in; Little League main, travel main, and World-Famous 1 in; Est. 1952, Storm Script, Thunder Wordmark, MBC Letters and Glove 1.25 in; Tee Ball 1 in. Embroidery 2 in, or 2.5 in for the Little League main logo, Est. 1952, and Tee Ball.
- **Designer file names:** the no-text logos are `Storm_No-Text`, `Thunder_No-Text`, `Thunder_No-Text_Reverse`, and `Storm_Pink_No-Text` (renamed from "Alternate" on November 29, 2026).
- **Removed from the palette:** Charcoal 900 #16181B (replaced by Black #000000 everywhere in the guide), Medium Grey #666666, Blue Grey #353A4A, and the old Storm Pink #EA80B0.
- **Web and email tokens follow the palette (December 6, 2026, Paul chose option 2 with a Carroll Green text color):** the Web and Email Color System page now lists 24 tokens grouped Core, Neutral, Accent. Each is a brand color or a brand color mixed with white (`-tint`, `-line`) or black (`-deep`, `-press`). Changes from the design system's 26: `--charcoal-900 #16181B` dropped (headings use `--black`); `--charcoal-800`, `--charcoal-700`, `--charcoal-500`, `--charcoal-300` replaced by `--charcoal #333333` and `--charcoal-muted #5C5C5C`; `--line` is Dugout Grey #CCCCCC and `--line-soft` #EDEDED; `--ice-deep` #336680; `--navy` is Ewing Blue #2B3073 (tint #EEEEF4); `--yellow` is Softball Yellow #EAE71C (deep #5E5C0B, tint #FDFDED); new `--green-deep` is Carroll Green #2F4A53 for green pill, badge, and toast text. `--green #15803D` stays as the one web-only color so a complete status still reads as green. Every text pair passes 4.5:1. The design system matches: `ltjbsa-designer` and `ltjbsa-validator` moved to Design System 20261206 with the same 24 tokens (czaradio/czapps-skills#9, merged December 6, 2026); the installed copies update once the rebuilt packages are uploaded to claude.ai. The guide's own page styling uses the same tokens (December 6, 2026): body text #333333 (was #2A2E33), muted #5C5C5C (was #5A616B), borders and rules #CCCCCC (was #D9DEE4 and #B9C0C8), soft rules #EDEDED (was #EDF0F3), and the Color Contrast grades #2F4A53 and #5E5C0B (were #15803D and #854D0E). The Illustrator Color Swaps PDF (`docs/swap-list-src`) uses them too: headings and table headers #000000, body #333333, muted #5C5C5C, rules #CCCCCC, swatch outlines #5C5C5C. Its LTJBSA Grey entries now read #B2B3B2, matching the guide (they said #B3B4B3).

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
| Snack Shack Script and Got It script | Yellowtail | |

Open-licensed fonts are in `fonts/`. Licensed fonts (Boucherie Block, Brush Script Opti, Cubano, Franklin Gothic Heavy) go in `fonts/licensed/`, which git ignores. See `fonts/README.md`.

## Special Edition Logos (pages 7 and 14)

**Intro line on both pages:** Special Edition logos need LTJBSA approval and are for a themed tournament or special event, one time only.

- **LTJBSA (page 7):** LTJBSA Flag (Lawrence L Logo.ai artboard 21).
- **Competitive Travel (page 14):** Storm Pink main and no text; Thunder Flag Hat (LT Flag Hat.ai), Beach and Beach Script (LT_Logo_beach.ai artboards 1 and 2); MBC Flag (MBC Logo Flag.ai artboard 1), Wave blue and pink (MBC Logo Pastel.ai artboards 1 and 3).

**Display:** logos with a white outline sit on navy #0A2340, a display color only and not in the palette.

**Still open:** the Thunder and LTJBSA Flag outline versions don't exist in the files yet. Paul is to create the artboards, and then they get added.

## Lawrence Little League Uniforms (page 10)

- **Paul's rules on the page:** uniforms are two colors, in any colors; every uniform has the LLL Circle Patch on the left sleeve; a sponsor name or logo may appear on the back and the right sleeve.
- **Placement and Size table (from the Alleson mockups):** Lawrence Arc Wordmark upper front 3 in tall (row renamed from "LAWRENCE wordmark" on December 6, 2026); front number lower right 3 in; Circle Patch left mid sleeve 3 in; sponsor logo right mid sleeve 3 in; sponsor name upper back 2 in; sponsor logo upper back 3 in; back number center back 8 in. Numbers and sponsor names use Alleson's Elite font. Notes under the table (December 6, 2026): "Numbers and sponsor names are set in Alleson's Elite font." and "Art file: LLL-UniformArcWordmark, one version per Alleson uniform color." The source sentence "From the Alleson uniform mockups." was removed at Paul's direction. One mockup (men's Electric Green, page 2) has the wordmark at 2.5 in; the other six say 3 in. The City Connect PDF has no text layer, so its sizes weren't read.
- **Left as is, at Paul's direction (November 30, 2026):** the City Connect jersey is three colors, has the Township seal (not the Circle Patch) on the left sleeve and the Lawrence L on the right, and uses the script on the front. The wordmark appears in each uniform's colors; the guide does not call this out as an exception to "never recolor."
- **Tee Ball:** removed on November 30, 2026, then restored the same day at Paul's request (LL Secondary page; `logos/02-Little-League/LLL_Tee-Ball.png`).
- **Examples:** front and back mockups from Alleson (the vendor), taken from two PDFs Paul supplied on November 30, 2026 (`2025 LLB Minors AAA-2` and `City Connect Jersey`). The images are in `src/build/uniforms/`. Shown: Scarlet and White (Chick-fil-A Lawrenceville on the back), Electric Green and Navy (Pickup Power Washing logo on the back), Royal and Vintage White (Children's Hospital of Philadelphia logo on the back), Charcoal and Electric Blue (Kampus Klothes on the back), and the Lawrence City Connect jersey (red, white, and ice; script front, player name on the back). The Gorecki Construction logo is on the right sleeve of the four standard mockups.
- **Duplicates skipped:** the AAA-2 PDF has seven pages but five colorways; pages 1 and 4 (Scarlet), 2 and 5 (Green), and 3 and 7 (Royal) repeat. Page 4 was used for Scarlet because it shows a sponsor name on the back.

## Competitive Travel Uniforms (page 15)

- **Jerseys, front and back:** Lawrence Storm (red, grey sleeves), Lawrence Thunder (grey button-front, black sleeves), and Mercer Baseball Club (black, glove logo) are ProLook mockups Paul supplied as images on November 30, 2026; Thunder Beach (Special Edition) is now the all-over tropical print short-sleeve shirt from page 5 of `69046151-18040_THUNDER_R5.pdf` (item PR064, Option 5, dated 07/07/2022), front and back, replacing the Alleson `Thunder_Beach` Columbia blue jersey on December 1, 2026. The mockup's red callout lines (the number font leader and the 8 in x 10 in dimension line) were removed by patching from the print's own repeat.
- **Cap:** Mercer Baseball Club cap, front and back views only (no side views), from the Richardson `CUSTOM ULTRA ON-FIELD TECH PACK` proof: black, red eyelets and button, glove logo front, US flag back.
- **Cleanup:** the ProLook back views had the design tool's selection handles (close, rotate, move, resize) on them. These were removed by mirroring the matching patch from the other side of the jersey, and the Thunder back's "A" was rebuilt from its own left half. The images are in `src/build/uniforms/` (`tu_*.png`).
- **Placement and Size table:** jersey sizes from the earlier Alleson Thunder Beach mockup (team logo upper front 6 in, front number lower left 4 in, sleeve logos 3 in, player name upper back 2 in, back number center back 8 in); cap sizes from the Richardson proof (front 3D embroidery 2.36 x 2.36 in, back flag flat embroidery 1.41 x 0.89 in). The ProLook mockups had no size data. There is no note under the table; both source sentences were removed on December 1, 2026 at Paul's direction.
- **No rules text and no captions** on this page; Paul gave no rules for travel uniforms and asked for the team-name captions to be removed (November 30, 2026).

## Logo Source Map

The originals live in `source-artwork/` in this repo. The working copies are in the shared drive `G:\Shared drives\Branding and Artwork\<brand>\Logos & Icons\`. Artboard numbers follow the Illustrator Artboards panel order. Name suffixes in the existing files: K or B = black, R = red, W = white, G = grey, T = transparent background. New names from the Artboard Renamer use K for black and `_t` for a clear background (see the README letter table).

| Guide image | File | Artboard |
|---|---|---|
| LTJBSA logo (The Lawrence L) | Lawrence L Logo.ai (was LTJBSA.ai) | 12 |
| Circle Patch (Little League main) | LLL Circle Patch.ai | 1 |
| Little League script: red field / black / All-Stars | LLL Script.ai | 5 / 6 / 2 |
| Est. 1952 red / white / black | LLL 1952 Logo.ai | 1 / 2 / 3 |
| LAWRENCE Wordmark: red, white, and red (LAWRENCE_RWR) / black with red outline (LAWRENCE_BR) / red with white outline (LAWRENCE_RW) | LLL LAWRENCE Wordmark.ai | 8 / 6 / 9. Artboard 8's artwork runs past its artboard, so it renders with the `grow` option. Artboards 1 to 5 use off-brand #FF3333 and #231F20. Font: Boucherie Block Bold (noted on the Logo Fonts page). |
| Thunderman / Thunderman No Text | LT Thumderman.ai | 7 / 5 |
| Thunderman on black / no text on black (designer file only, not in the guide) | LT Thumderman.ai | 10 / 8 |
| Thunder Wordmark: grey shadow / black field / red field | LT Wordmark.ai | 2 / 5 / 9 |
| Bolt / Bolt No Text / Bolt on black | Storm Bolt Logo.ai | 21 / 1 / 8 (STORM_Icon_Word_Reverse_BWGR) |
| Storm Pink main / no text | Storm Bolt Logo.ai | 22 / 10 |
| Storm Script black / red / Storm Pink | Storm-Script.ai | 1 / 2 / 3 (artboard 3 fixed to #FF1493 on November 30, 2026) |
| Glove (main) / Glove No Text / Glove on black | MBC Logo Main.ai | 45 / 25 / 40 |
| MBC Letters and Glove: white / black / red | MBC Letters and Glove.ai | 1 / 2 / 3 |
| Snack Shack Script, vertical: black outline / ice outline | SS-Script.ai | 2 / 5 |
| Snack Shack Store Front Sign | SS-BuildingSign.ai | 3 |
| Snack Shack Retro Logo | SS-Diner Sign.ai | 1 |
| Snack Shack Circle Logo: solid red (main) / red outline | SS-CircleLogo.ai | 1 / 7 |
| Snack Shack World-Famous square: red outline / black outline / red / black | SS-World Famous.ai | 3 / 4 / 6 / 7 |
| Not shown in the guide: Lawrence Arc Wordmark (uniform fronts, referenced on page 10) | LLL-UniformArcWordmark.ai | Not rendered; the 71 uniform-color PNGs Paul exported are in `logos/02-Little-League/Uniform-Arc-Wordmark/` |

Supplied as images, not Illustrator files: the Tee Ball logo, the official Little League logo (shown on the Using Little League Marks page), the softball and baseball wordmarks, and the We Are graphic.

## Illustrator Color Swaps (summary)

The swap-list PDF, its source, `color-swap-status.md`, and `color-check.md` left the repo on December 6, 2026 (Paul). `python tools/sync_artwork.py` still writes `docs/color-check.md` locally (git-ignored), listing the off-brand colors left in each file.

| Old color | New color | Files |
|---|---|---|
| Off reds: CMYK 0, 91, 82, 0; CMYK 0, 99, 100, 0; #CC0033; #EC1E24 | Red #FF0000 | LTJBSA, LLL Circle Patch, LLL Script, Snack Shack, LT Wordmark |
| Old charcoals | Charcoal #333333 | LTJBSA, Snack Shack |
| Rich black CMYK 75, 68, 67, 90 | Black #000000 | All files that use it |
| #999999, #C4C7C9, #C3C5C7, #CCCBCB | Dugout Grey #CCCCCC | Storm Bolt, LT Thumderman, LT Wordmark |
| #EA80B0 | Storm Pink #FF1493 | Storm Bolt |

Other changes:
- **LLL 1952 Logo.ai:** remove the outline on artboard 1, make artboard 2 solid white with no red outline, and change artboard 3 from charcoal to black. (done)
- **Storm-Script.ai:** delete the stray teal line; change artboard 3 to Storm Pink. (done November 30, 2026)
- **Snack Shack Logo.ai:** add a black World-Famous artboard (done: artboards 5 and 6).

The guide's images were already recolored to these values, so they show the target colors before Paul updates his files.

## How to Rebuild the PDF

From the repo root:

1. `pip install -r requirements.txt` and install Poppler (for `pdftocairo`) and Chrome.
2. Put the licensed fonts in `fonts/licensed/` (see `fonts/README.md`).
3. Edit `src/build_guide.py`. It holds every page, the palette (`PAL`), the CMYK overrides (`CMYK`), and the Pantone matches (`PMS`). The Contents list is built from each page's `toc=` title, and the page order is the `ORDER` list, so page numbers update on their own.
4. If logo artwork changed on the Drive, run `python tools/sync_artwork.py` (see the agent notes above for running it from a cloud session). It copies changed masters into `source-artwork/` (the mapping is in `tools/artwork_sources.json`), re-renders those logos with `tools/render_logos.py` (artboards in `JOBS`, color swaps in `MAP`), refreshes `logos/`, rebuilds the PDF, and writes `docs/color-check.md`.
5. Run `python tools/build_pdf.py`.
6. Look at every page. Pages are fixed at 8.5 x 11 in, and anything past the footer is cut off.

Other tools: `tools/ai_colors.py` lists the colors on each artboard, and `tools/ai_artboards.py` reads artboard names from an Illustrator file.

## Related

- **LTJBSA Design System:** the web and email spec, packaged as the `ltjbsa-designer` skill. The Web and Email Color System, Fonts (web sizes), and Emoji Reference pages come from it.
- **Competitive travel marks:** owned by professional entities. As a non-profit, LTJBSA may use them with no paid services or sponsorships, never in the owners' colors, and with no trademark claims.
