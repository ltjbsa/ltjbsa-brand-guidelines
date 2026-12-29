# Fonts

## In This Folder (committed)

These are open-licensed, so they can be shared freely.

| File | Font | License |
|---|---|---|
| `league-spartan-latin-*.woff2` | League Spartan (headlines) | SIL Open Font License 1.1 |
| `lato-latin-*.woff2` | Lato (body text) | SIL Open Font License 1.1 |
| `league-gothic-latin-400-normal.woff2` | League Gothic (MBC: BASEBALL CLUB) | SIL Open Font License 1.1 |
| `open-sans-latin-800-normal.woff2` | Open Sans ExtraBold (Storm: LAWRENCE) | SIL Open Font License 1.1 |
| `Chomsky-Regular.otf` | Chomsky (the Lawrence L) | SIL Open Font License 1.1 |
| `LiberationSans-Regular.ttf` | Liberation Sans, a stand-in with the same metrics as Arial for the guide's Arial samples | SIL Open Font License 1.1 |
| `LiberationSans-BoldItalic.ttf` | Liberation Sans Bold Italic, the same stand-in for the Arial Bold Italic sample | SIL Open Font License 1.1 |

Desktop versions of the Google fonts: [League Spartan](https://fonts.google.com/specimen/League+Spartan), [Lato](https://fonts.google.com/specimen/Lato), [League Gothic](https://fonts.google.com/specimen/League+Gothic), [Open Sans](https://fonts.google.com/specimen/Open+Sans).

## In `licensed/` (not committed)

These are commercial fonts. Their licenses don't allow sharing the files, so `.gitignore` keeps them out of the repo. Anyone who needs them should license their own copies.

| File | Font | Used for | Where to get it |
|---|---|---|---|
| `BoucherieBlock-Regular.otf` | Boucherie Block Regular | MBC: MERCER | Adobe Fonts (Laura Worthington) |
| `BoucherieBlock-Bold.otf` | Boucherie Block Bold | Little League Circle Patch, Est. 1952, and the LAWRENCE wordmark | Adobe Fonts (Laura Worthington) |
| `BoucherieBlock-BoldItalic.otf` | Boucherie Block Bold Italic | Thunder: THUNDER | Adobe Fonts (Laura Worthington) |
| `FranklinGothicHeavy-Italic.ttf` | ITC Franklin Gothic Heavy Italic | Thunder: LAWRENCE | Monotype / ITC |
| `FranklinGothicHeavy-Regular.ttf`, `FRAHV.TTF` | ITC Franklin Gothic Heavy | The Thunder guide's specimen | Monotype / ITC |
| `Cubano-Regular.otf` | Cubano | Snack Shack World-Famous | Adobe Fonts |
| `Bahnschrift.ttf` | Bahnschrift | Snack Shack Circle Logo curved lettering | Microsoft, included with Windows. The build uses the installed font when it can. |
| `VarsityTeam-Bold.otf` | Varsity Team Bold | Snack Shack Word Logo | Juan Miguel Castillo. The file has no license text; check its terms before sharing. |
| `BrushScriptOpti-Regular.otf` | Brush Script Opti Regular | Little League Lawrence script | Castcraft Software (Optifont). Commercial; buy a license from a font reseller. |

To rebuild the PDF with the right specimens, put these files in `fonts/licensed/` with the names above. Without them the PDF still builds, but those specimens fall back to a default font.

**Designers don't need these fonts to use the logos.** The lettering is already part of the logo artwork.

`yellowtail-latin-400-normal.woff2` (Yellowtail, Apache 2.0) and `alfa-slab-one-latin-400-normal.woff2` (Alfa Slab One, SIL OFL 1.1) set the Snack Shack Got It artwork and are committed here.
