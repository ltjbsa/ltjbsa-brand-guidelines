/*
  LTJBSA Artboard Renamer for Adobe Illustrator
  ---------------------------------------------
  Names every artboard PREFIX_Name_SUFFIX, where SUFFIX is built from the LTJBSA brand
  colors on that artboard (for example STORM_Bolt_KWGR). If the artboard has no
  background (clear), "_t" is added at the end (for example STORM_Bolt_RWK_t).

  How to run:
    1. Open the .ai file. Run the LTJBSA Color Mapper first if it has off-brand colors
       (they show as X in the suffix).
    2. File > Scripts > Other Script... and choose this file.
    3. Type a Prefix (for example STORM) and a Name (for example Bolt). Both are optional.
       Each artboard row also has its own Name and Suffix boxes you can edit, and a
       checkbox to leave that artboard alone.
    4. Check the New Name column, then click Rename. To undo before saving, use File > Revert.

  Suffix rules:
    - The background color comes first: a filled shape that covers the whole artboard.
    - Then the other colors on the artboard, largest area first, each letter once.
    - No background: "_t" is added after the suffix.
    - Letters: see LETTERS below. Two-letter codes never start with a one-letter code,
      so a suffix always reads one way. X = a color that is not an LTJBSA brand color.
    - Gradients, patterns, and images are not counted; the row notes them.

  Duplicate names get _2, _3, and so on. Spaces become underscores.
*/

#target illustrator

(function () {
    var TITLE = "LTJBSA Artboard Renamer";
    var ROWS = 12;

    // ===== pure helpers (tested in tools/illustrator/test_artboard_renamer.js) =====
    // <pure>
    var LETTERS = [
        { name: "Lawrence Red", code: "R", rgb: [255, 0, 0], cmyk: [0, 100, 100, 0] },
        { name: "Lawrence White", code: "W", rgb: [255, 255, 255], cmyk: [0, 0, 0, 0] },
        { name: "Lawrence Black", code: "K", rgb: [0, 0, 0], cmyk: [0, 0, 0, 100] },
        { name: "Charcoal", code: "C", rgb: [51, 51, 51], cmyk: [0, 0, 0, 80] },
        { name: "Dugout Grey", code: "G", rgb: [204, 204, 204], cmyk: [0, 0, 0, 20] },
        { name: "LTJBSA Grey", code: "LG", rgb: [178, 179, 178], cmyk: [31, 24, 25, 0] },
        { name: "Aluminum Grey", code: "AG", rgb: [244, 246, 248], cmyk: [2, 1, 0, 3] },
        { name: "Light Blue", code: "LB", rgb: [102, 204, 255], cmyk: [60, 20, 0, 0] },
        { name: "Light Purple", code: "LP", rgb: [137, 130, 147], cmyk: [7, 12, 0, 42] },
        { name: "Softball Yellow", code: "Y", rgb: [234, 231, 28], cmyk: [0, 1, 88, 8] },
        { name: "Ewing Blue", code: "EB", rgb: [43, 48, 115], cmyk: [63, 58, 0, 55] },
        { name: "Carroll Green", code: "DG", rgb: [47, 74, 83], cmyk: [43, 11, 0, 67] },
        { name: "Storm Pink", code: "P", rgb: [255, 20, 147], cmyk: [0, 92, 42, 0] }
    ];
    var OFF_BRAND = "X";
    var CLEAR = "t";

    function sameVals(a, b) {
        if (a.length !== b.length) return false;
        for (var i = 0; i < a.length; i++) if (Math.round(a[i]) !== Math.round(b[i])) return false;
        return true;
    }

    // kind: "rgb" | "cmyk" | "gray" (gray = percent black, compared as CMYK 0,0,0,g)
    function letterFor(kind, vals) {
        for (var i = 0; i < LETTERS.length; i++) {
            var L = LETTERS[i];
            if (kind === "rgb" && sameVals(vals, L.rgb)) return L.code;
            if (kind === "cmyk" && sameVals(vals, L.cmyk)) return L.code;
            if (kind === "gray" && sameVals([0, 0, 0, vals[0]], L.cmyk)) return L.code;
        }
        return OFF_BRAND;
    }

    // Illustrator rectangles are [left, top, right, bottom] with y going up.
    function overlapArea(a, b) {
        var w = Math.min(a[2], b[2]) - Math.max(a[0], b[0]);
        var h = Math.min(a[1], b[1]) - Math.max(a[3], b[3]);
        return (w > 0 && h > 0) ? w * h : 0;
    }

    function rectArea(r) { return Math.abs((r[2] - r[0]) * (r[1] - r[3])); }

    // areas: { code: area }. Returns the suffix: background first, then by area, each code once.
    function buildSuffix(bgCode, areas) {
        var list = [], k;
        for (k in areas) if (areas.hasOwnProperty(k) && areas[k] > 0 && k !== bgCode) list.push({ code: k, area: areas[k] });
        list.sort(function (a, b) { return b.area - a.area || (a.code < b.code ? -1 : 1); });
        var s = bgCode || "";
        for (var i = 0; i < list.length; i++) s += list[i].code;
        return s;
    }

    function clean(s) {
        return String(s || "").replace(/^\s+|\s+$/g, "").replace(/\s+/g, "_");
    }

    function buildName(prefix, name, suffix, clear) {
        var parts = [], all = [clean(prefix), clean(name), clean(suffix)];
        for (var i = 0; i < all.length; i++) if (all[i]) parts.push(all[i]);
        if (clear) parts.push(CLEAR);
        return parts.join("_");
    }

    // names: array of strings, or null for rows that keep their current name.
    // taken: names already used by artboards that are not being renamed.
    function dedupe(names, taken) {
        var used = {}, out = [], i;
        for (i = 0; i < taken.length; i++) used[taken[i]] = 1;
        for (i = 0; i < names.length; i++) {
            var n = names[i];
            if (n === null) { out.push(null); continue; }
            var c = n, k = 2;
            while (used[c]) c = n + "_" + (k++);
            used[c] = 1;
            out.push(c);
        }
        return out;
    }

    // True if every suffix reads one way: no two-letter code starts with a one-letter code.
    function codesArePrefixFree() {
        var single = {}, i;
        for (i = 0; i < LETTERS.length; i++) if (LETTERS[i].code.length === 1) single[LETTERS[i].code] = 1;
        single[OFF_BRAND] = 1;
        for (i = 0; i < LETTERS.length; i++) {
            var c = LETTERS[i].code;
            if (c.length > 1 && single[c.charAt(0)]) return false;
        }
        return true;
    }
    // </pure>

    // ===== document =====
    if (app.documents.length === 0) {
        alert(TITLE + "\n\nOpen an Illustrator file first.");
        return;
    }
    var doc = app.activeDocument;

    function plain(c) {
        if (!c) return null;
        if (c.typename === "SpotColor") { try { return plain(c.spot.color); } catch (e) { return null; } }
        if (c.typename === "RGBColor") return { kind: "rgb", vals: [c.red, c.green, c.blue] };
        if (c.typename === "CMYKColor") return { kind: "cmyk", vals: [c.cyan, c.magenta, c.yellow, c.black] };
        if (c.typename === "GrayColor") return { kind: "gray", vals: [c.gray] };
        return null;
    }

    function isShown(item) {
        try {
            if (item.hidden || item.guides || item.clipping) return false;
            var p = item.parent;
            while (p && p.typename !== "Document") {
                if (p.typename === "Layer" && !p.visible) return false;
                if (p.hidden) return false;
                p = p.parent;
            }
        } catch (e) {}
        return true;
    }

    // Reads every artboard: suffix, clear background, notes.
    function analyze() {
        var boards = [], i, j;
        for (i = 0; i < doc.artboards.length; i++) {
            var r = doc.artboards[i].artboardRect;
            boards.push({ index: i, name: doc.artboards[i].name, rect: r, area: rectArea(r),
                          areas: {}, bg: null, bgArea: 0, notes: { gradients: 0, patterns: 0, images: 0 }, empty: true });
        }

        function add(b, c, area) {
            if (area <= 0) return;
            if (c && (c.typename === "GradientColor")) { b.notes.gradients++; b.empty = false; return; }
            if (c && (c.typename === "PatternColor")) { b.notes.patterns++; b.empty = false; return; }
            var p = plain(c);
            if (!p) return;
            var code = letterFor(p.kind, p.vals);
            b.areas[code] = (b.areas[code] || 0) + area;
            b.empty = false;
        }

        for (j = 0; j < doc.pathItems.length; j++) {
            var it = doc.pathItems[j];
            if (!isShown(it)) continue;
            var vb;
            try { vb = it.visibleBounds; } catch (e) { continue; }
            var full = rectArea(vb) || 1;
            for (i = 0; i < boards.length; i++) {
                var b = boards[i], ov = overlapArea(vb, b.rect);
                if (!ov) continue;
                try {
                    if (it.filled) {
                        add(b, it.fillColor, ov);
                        // A filled shape covering the whole artboard is the background (largest wins).
                        var pf = plain(it.fillColor);
                        if (pf && ov >= 0.98 * b.area && ov >= b.bgArea) { b.bg = letterFor(pf.kind, pf.vals); b.bgArea = ov; }
                    }
                } catch (e) {}
                try {
                    if (it.stroked && it.strokeWidth > 0) add(b, it.strokeColor, it.length * it.strokeWidth * (ov / full));
                } catch (e) {}
            }
        }

        for (j = 0; j < doc.textFrames.length; j++) {
            var tf = doc.textFrames[j];
            if (!isShown(tf)) continue;
            var tb, chars;
            try { tb = tf.visibleBounds; chars = tf.textRange.characters; } catch (e) { continue; }
            if (!chars.length) continue;
            for (i = 0; i < boards.length; i++) {
                var tbo = boards[i], tov = overlapArea(tb, tbo.rect);
                if (!tov) continue;
                var each = tov / chars.length;
                for (var c = 0; c < chars.length; c++) {
                    try { add(tbo, chars[c].characterAttributes.fillColor, each); } catch (e) {}
                }
            }
        }

        var imgs = [];
        try { for (j = 0; j < doc.rasterItems.length; j++) imgs.push(doc.rasterItems[j]); } catch (e) {}
        try { for (j = 0; j < doc.placedItems.length; j++) imgs.push(doc.placedItems[j]); } catch (e) {}
        for (j = 0; j < imgs.length; j++) {
            try {
                var ib = imgs[j].visibleBounds;
                for (i = 0; i < boards.length; i++) if (overlapArea(ib, boards[i].rect)) { boards[i].notes.images++; boards[i].empty = false; }
            } catch (e) {}
        }

        for (i = 0; i < boards.length; i++) {
            var bd = boards[i];
            bd.suffix = buildSuffix(bd.bg, bd.areas);
            bd.clear = !bd.bg;
            var n = [];
            if (bd.notes.gradients) n.push("gradient");
            if (bd.notes.patterns) n.push("pattern");
            if (bd.notes.images) n.push("image");
            if (bd.suffix.indexOf(OFF_BRAND) >= 0) n.push("X = off-brand");
            bd.note = bd.empty ? "empty" : n.join(", ");
        }
        return boards;
    }

    var boards = analyze();

    // ===== UI =====
    var dlg = new Window("dialog", TITLE);
    dlg.alignChildren = "fill";
    dlg.add("statictext", undefined, doc.name + "   " + boards.length + " artboard(s).  New names are PREFIX_Name_SUFFIX, plus _t when the background is clear.");

    var top = dlg.add("group");
    top.add("statictext", undefined, "Prefix:");
    var prefixE = top.add("edittext", undefined, ""); prefixE.characters = 14;
    top.add("statictext", undefined, "  Name (for every row left blank):");
    var nameE = top.add("edittext", undefined, ""); nameE.characters = 18;
    var skipEmpty = top.add("checkbox", undefined, "Skip empty artboards"); skipEmpty.value = true;

    var listP = dlg.add("panel", undefined, "Artboards");
    listP.alignChildren = "fill";
    var hdr = listP.add("group");
    var hw = [[24, ""], [30, "#"], [200, "Current name"], [130, "Row name"], [80, "Suffix"], [26, "_t"], [230, "New name"], [120, "Notes"]];
    for (var h = 0; h < hw.length; h++) { var hs = hdr.add("statictext", undefined, hw[h][1]); hs.preferredSize = [hw[h][0], 16]; }

    // Per-artboard state the rows edit.
    var state = [];
    for (var s = 0; s < boards.length; s++) {
        state.push({ use: !(boards[s].empty), rowName: "", suffix: boards[s].suffix, clear: boards[s].clear });
    }

    var rows = [];
    for (var r = 0; r < ROWS; r++) {
        var g = listP.add("group"); g.alignChildren = "center";
        var row = {
            g: g,
            use: g.add("checkbox", undefined, ""),
            num: g.add("statictext", undefined, ""),
            cur: g.add("statictext", undefined, ""),
            nm: g.add("edittext", undefined, ""),
            suf: g.add("edittext", undefined, ""),
            clr: g.add("checkbox", undefined, ""),
            out: g.add("statictext", undefined, ""),
            note: g.add("statictext", undefined, ""),
            i: -1
        };
        row.use.preferredSize = [24, 20]; row.num.preferredSize = [30, 20]; row.cur.preferredSize = [200, 20];
        row.nm.preferredSize = [130, 22]; row.suf.preferredSize = [80, 22]; row.clr.preferredSize = [26, 20];
        row.out.preferredSize = [230, 20]; row.note.preferredSize = [120, 20];
        rows.push(row);
    }

    var pageG = dlg.add("group"); pageG.alignment = "center";
    var prev = pageG.add("button", undefined, "< Prev");
    var pageL = pageG.add("statictext", undefined, ""); pageL.preferredSize = [140, 18]; pageL.justify = "center";
    var next = pageG.add("button", undefined, "Next >");

    var key = dlg.add("statictext", undefined, "", { multiline: true });
    key.preferredSize = [860, 32];
    var codes = [];
    for (var lc = 0; lc < LETTERS.length; lc++) codes.push(LETTERS[lc].code + " " + LETTERS[lc].name);
    key.text = "Letters: " + codes.join(", ") + ", X off-brand.";

    var btns = dlg.add("group"); btns.alignment = "right";
    btns.add("button", undefined, "Cancel", { name: "cancel" });
    var go = btns.add("button", undefined, "Rename", { name: "ok" });

    var page = 0;
    var pages = Math.max(1, Math.ceil(boards.length / ROWS));

    function newNames() {
        var names = [], taken = [];
        for (var i = 0; i < boards.length; i++) {
            var st = state[i], use = st.use && !(skipEmpty.value && boards[i].empty);
            if (use) names.push(buildName(prefixE.text, st.rowName || nameE.text, st.suffix, st.clear));
            else { names.push(null); taken.push(boards[i].name); }
        }
        return dedupe(names, taken);
    }

    function refresh() {
        var names = newNames();
        for (var r = 0; r < ROWS; r++) {
            var row = rows[r], i = page * ROWS + r;
            row.i = i < boards.length ? i : -1;
            row.g.visible = row.i >= 0;
            if (row.i < 0) continue;
            var b = boards[i], st = state[i];
            row.use.value = st.use;
            row.num.text = String(i + 1);
            row.cur.text = b.name;
            row.nm.text = st.rowName;
            row.suf.text = st.suffix;
            row.clr.value = st.clear;
            row.out.text = names[i] === null ? "(keep current)" : names[i];
            row.note.text = b.note;
        }
        pageL.text = "Page " + (page + 1) + " of " + pages;
        prev.enabled = page > 0;
        next.enabled = page < pages - 1;
    }

    function bind(row) {
        row.use.onClick = function () { state[row.i].use = row.use.value; refresh(); };
        row.clr.onClick = function () { state[row.i].clear = row.clr.value; refresh(); };
        row.nm.onChanging = function () { state[row.i].rowName = row.nm.text; refresh(); };
        row.suf.onChanging = function () { state[row.i].suffix = row.suf.text; refresh(); };
    }
    for (var bi = 0; bi < rows.length; bi++) bind(rows[bi]);
    prefixE.onChanging = refresh;
    nameE.onChanging = refresh;
    skipEmpty.onClick = refresh;
    prev.onClick = function () { page--; refresh(); };
    next.onClick = function () { page++; refresh(); };

    refresh();
    if (dlg.show() !== 1) return;

    // ===== rename =====
    var finalNames = newNames(), lines = [], changed = 0, failed = 0;
    // Two passes, so a new name that matches another artboard's current name does not collide.
    for (var a = 0; a < boards.length; a++) {
        if (finalNames[a] === null) continue;
        try { doc.artboards[a].name = "__ltjbsa_tmp_" + a; } catch (e) {}
    }
    for (var z = 0; z < boards.length; z++) {
        if (finalNames[z] === null) continue;
        try {
            doc.artboards[z].name = finalNames[z];
            if (finalNames[z] !== boards[z].name) { changed++; lines.push((z + 1) + ". " + boards[z].name + "  ->  " + finalNames[z]); }
        } catch (e) {
            failed++;
            try { doc.artboards[z].name = boards[z].name; } catch (x) {}
        }
    }

    var msg = TITLE + "\n\n" + doc.name + "\n\nRenamed " + changed + " artboard(s).";
    if (lines.length) msg += "\n\n" + lines.slice(0, 30).join("\n") + (lines.length > 30 ? "\n..." : "");
    if (failed) msg += "\n\n" + failed + " artboard(s) could not be renamed and kept their names.";
    msg += "\n\nCheck the Artboards panel, then save. To undo before saving, use File > Revert.";
    alert(msg);
})();
