/*
  LTJBSA Color Mapper for Adobe Illustrator
  -----------------------------------------
  Lists every color in the open document and lets you map each one to an
  LTJBSA brand color, then applies the changes.

  How to run:
    1. Open any .ai file (a master from the shared drive, or any other artwork).
    2. File > Scripts > Other Script... and choose this file.
    3. The window lists each color found, most used first, with a swatch,
       its value, and where it is used (fill, stroke, text, swatch).
         - Click the left swatch (or "Show") to select the artwork that uses it.
         - Click the right swatch (or "Pick") to choose an LTJBSA color from the palette,
           or "Keep" to leave it as is.
         - "Suggest nearest" fills in the closest brand color for every off-brand color.
    4. Click Apply. The script reports what changed and anything it could not change.
    5. Check the artwork, then save (keep "Create PDF Compatible File" on).
       To undo everything before saving, use File > Revert.
    6. For a master in the brand guidelines repo, run: python tools/sync_artwork.py

  What it changes: fills and strokes of paths (including paths in groups and compound
  paths), live text character by character, and swatches. A global or spot swatch is
  updated in the Swatches panel, which updates every use of it, and is renamed to the
  brand color name. Locked or hidden items and layers are opened only while the script
  runs, then restored.

  Not changed (reported instead): gradients, patterns, placed or embedded images, and
  artwork inside symbols.

  Suggestions: colors you mapped before are remembered (unless you turn that off) in
  LTJBSA/color_map.txt in your user data folder, and are suggested next time. The known
  old LTJBSA colors below are suggested too. Nothing changes until you click Apply.

  The KNOWN table matches MAP in tools/render_logos.py. Keep the two in sync.
*/

#target illustrator

(function () {
    var TITLE = "LTJBSA Color Mapper";
    var ROWS = 10;

    // ===== pure helpers (no Illustrator objects; tested in tools/illustrator/test_color_mapper.js) =====
    // <pure>
    var BRAND = [
        { name: "Lawrence Red", hex: "#FF0000", rgb: [255, 0, 0], cmyk: [0, 100, 100, 0] },
        { name: "Lawrence White", hex: "#FFFFFF", rgb: [255, 255, 255], cmyk: [0, 0, 0, 0] },
        { name: "Lawrence Black", hex: "#000000", rgb: [0, 0, 0], cmyk: [0, 0, 0, 100] },
        { name: "Charcoal", hex: "#333333", rgb: [51, 51, 51], cmyk: [0, 0, 0, 80] },
        { name: "Dugout Grey", hex: "#CCCCCC", rgb: [204, 204, 204], cmyk: [0, 0, 0, 20] },
        { name: "LTJBSA Grey", hex: "#B2B3B2", rgb: [178, 179, 178], cmyk: [31, 24, 25, 0] },
        { name: "Aluminum Grey", hex: "#F4F6F8", rgb: [244, 246, 248], cmyk: [2, 1, 0, 3] },
        { name: "Light Blue", hex: "#66CCFF", rgb: [102, 204, 255], cmyk: [60, 20, 0, 0] },
        { name: "Light Purple", hex: "#898293", rgb: [137, 130, 147], cmyk: [7, 12, 0, 42] },
        { name: "Softball Yellow", hex: "#EAE71C", rgb: [234, 231, 28], cmyk: [0, 1, 88, 8] },
        { name: "Ewing Blue", hex: "#2B3073", rgb: [43, 48, 115], cmyk: [63, 58, 0, 55] },
        { name: "Carroll Green", hex: "#2F4A53", rgb: [47, 74, 83], cmyk: [43, 11, 0, 67] },
        { name: "Storm Pink", hex: "#FF1493", rgb: [255, 20, 147], cmyk: [0, 92, 42, 0] }
    ];

    // Old LTJBSA colors and their brand replacements. Keys: "C:c,m,y,k" (0-100) or "R:r,g,b" (0-255).
    var KNOWN = {
        "C:0,91,82,0": "Lawrence Red", "C:0,99,100,0": "Lawrence Red",
        "R:204,0,51": "Lawrence Red", "R:236,30,36": "Lawrence Red", "R:237,32,36": "Lawrence Red",
        "R:238,60,57": "Lawrence Red",
        "C:69,64,64,66": "Charcoal", "C:69,63,62,58": "Charcoal", "C:70,67,64,74": "Charcoal",
        "R:34,31,31": "Charcoal", "R:35,31,32": "Lawrence Black",
        "C:75,68,67,90": "Lawrence Black",
        "R:196,199,201": "Dugout Grey", "R:153,153,153": "Dugout Grey",
        "R:195,197,199": "Dugout Grey", "R:204,203,203": "Dugout Grey",
        "R:234,128,176": "Storm Pink", "R:255,0,153": "Storm Pink"
    };

    function brandIndexByName(name) {
        for (var i = 0; i < BRAND.length; i++) if (BRAND[i].name === name) return i;
        return -1;
    }

    function sameVals(a, b) {
        if (a.length !== b.length) return false;
        for (var i = 0; i < a.length; i++) if (Math.round(a[i]) !== Math.round(b[i])) return false;
        return true;
    }

    // kind: "rgb" | "cmyk" | "gray". Gray is percent black, so it is compared as CMYK 0,0,0,g.
    function brandIndexFor(kind, vals) {
        for (var i = 0; i < BRAND.length; i++) {
            if (kind === "rgb" && sameVals(vals, BRAND[i].rgb)) return i;
            if (kind === "cmyk" && sameVals(vals, BRAND[i].cmyk)) return i;
            if (kind === "gray" && sameVals([0, 0, 0, vals[0]], BRAND[i].cmyk)) return i;
        }
        return -1;
    }

    function keyFor(kind, vals) {
        var r = [];
        for (var i = 0; i < vals.length; i++) r.push(Math.round(vals[i]));
        return (kind === "rgb" ? "R:" : kind === "cmyk" ? "C:" : "G:") + r.join(",");
    }

    // Plain conversions, used only when Illustrator's own converter is not available.
    function cmykToRgbNaive(c) {
        var k = 1 - c[3] / 100;
        return [Math.round(255 * (1 - c[0] / 100) * k), Math.round(255 * (1 - c[1] / 100) * k), Math.round(255 * (1 - c[2] / 100) * k)];
    }

    function hexOf(rgb) {
        var s = "#";
        for (var i = 0; i < 3; i++) {
            var h = Math.max(0, Math.min(255, Math.round(rgb[i]))).toString(16).toUpperCase();
            s += (h.length < 2 ? "0" : "") + h;
        }
        return s;
    }

    function rgbToLab(rgb) {
        function lin(v) { v = v / 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
        var r = lin(rgb[0]), g = lin(rgb[1]), b = lin(rgb[2]);
        var x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047;
        var y = (r * 0.2126 + g * 0.7152 + b * 0.0722);
        var z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883;
        function f(t) { return t > 0.008856 ? Math.pow(t, 1 / 3) : 7.787 * t + 16 / 116; }
        var fx = f(x), fy = f(y), fz = f(z);
        return [116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)];
    }

    function nearestBrand(rgb) {
        var a = rgbToLab(rgb), best = -1, bestD = 1e9;
        for (var i = 0; i < BRAND.length; i++) {
            var b = rgbToLab(BRAND[i].rgb);
            var d = Math.sqrt(Math.pow(a[0] - b[0], 2) + Math.pow(a[1] - b[1], 2) + Math.pow(a[2] - b[2], 2));
            if (d < bestD) { bestD = d; best = i; }
        }
        return { index: best, distance: Math.round(bestD) };
    }

    // Remembered choices: one "key=Brand Name" per line.
    function parseMap(text) {
        var out = {}, lines = String(text || "").split(/\r?\n/);
        for (var i = 0; i < lines.length; i++) {
            var ln = lines[i].replace(/^\s+|\s+$/g, "");
            if (!ln || ln.charAt(0) === "#") continue;
            var eq = ln.indexOf("=");
            if (eq < 1) continue;
            var k = ln.substring(0, eq), v = ln.substring(eq + 1);
            if (brandIndexByName(v) >= 0) out[k] = v;
        }
        return out;
    }

    function serializeMap(map) {
        var keys = [], k;
        for (k in map) if (map.hasOwnProperty(k)) keys.push(k);
        keys.sort();
        var lines = ["# LTJBSA Color Mapper: remembered choices (source color = brand color)"];
        for (var i = 0; i < keys.length; i++) lines.push(keys[i] + "=" + map[keys[i]]);
        return lines.join("\n") + "\n";
    }

    function describe(kind, vals, spotName) {
        var r = [];
        for (var i = 0; i < vals.length; i++) r.push(Math.round(vals[i]));
        var base = kind === "rgb" ? "RGB " + r.join(", ") : kind === "cmyk" ? "CMYK " + r.join(", ") : "Gray " + r[0] + "%";
        return spotName ? "Swatch \"" + spotName + "\" (" + base + ")" : base;
    }

    function usesText(u) {
        var parts = [];
        if (u.fill) parts.push("fill " + u.fill);
        if (u.stroke) parts.push("stroke " + u.stroke);
        if (u.text) parts.push("text " + u.text);
        if (u.swatch) parts.push("swatch " + u.swatch);
        return parts.join(", ");
    }
    // </pure>

    // ===== document =====
    if (app.documents.length === 0) {
        alert(TITLE + "\n\nOpen an Illustrator file first.");
        return;
    }
    var doc = app.activeDocument;
    var isCMYK = (doc.documentColorSpace === DocumentColorSpace.CMYK);

    var SPECIAL = { "LT Flag Hat.ai": 1, "MBC Logo Flag.ai": 1, "LT_Logo_beach.ai": 1, "MBC Logo Pastel.ai": 1 };
    if (SPECIAL[doc.name] && !confirm(TITLE + "\n\n" + doc.name + " is a Special Edition logo file. " +
            "Special Edition logos keep their own colors.\n\nOpen the mapper anyway?")) {
        return;
    }

    // ===== remembered choices =====
    var mapFile = File(Folder.userData + "/LTJBSA/color_map.txt");
    var LEARNED = {};
    try {
        if (mapFile.exists && mapFile.open("r")) { LEARNED = parseMap(mapFile.read()); mapFile.close(); }
    } catch (e) {}

    function saveLearned() {
        try {
            if (!mapFile.parent.exists) mapFile.parent.create();
            mapFile.encoding = "UTF-8";
            if (mapFile.open("w")) { mapFile.write(serializeMap(LEARNED)); mapFile.close(); }
        } catch (e) {}
    }

    // ===== color reading =====
    function displayRgb(kind, vals) {
        if (kind === "rgb") return [vals[0], vals[1], vals[2]];
        var cmyk = kind === "gray" ? [0, 0, 0, vals[0]] : vals;
        try {
            var out = app.convertSampleColor(ImageColorSpace.CMYK, cmyk, ImageColorSpace.RGB, ColorConvertPurpose.defaultpurpose);
            if (out && out.length >= 3) return [Math.round(out[0]), Math.round(out[1]), Math.round(out[2])];
        } catch (e) {}
        return cmykToRgbNaive(cmyk);
    }

    // Returns { kind, vals } for a plain color, or null.
    function plain(c) {
        if (!c) return null;
        if (c.typename === "RGBColor") return { kind: "rgb", vals: [c.red, c.green, c.blue] };
        if (c.typename === "CMYKColor") return { kind: "cmyk", vals: [c.cyan, c.magenta, c.yellow, c.black] };
        if (c.typename === "GrayColor") return { kind: "gray", vals: [c.gray] };
        return null;
    }

    function brandColor(i) {
        var b = BRAND[i], c;
        if (isCMYK) {
            c = new CMYKColor();
            c.cyan = b.cmyk[0]; c.magenta = b.cmyk[1]; c.yellow = b.cmyk[2]; c.black = b.cmyk[3];
        } else {
            c = new RGBColor();
            c.red = b.rgb[0]; c.green = b.rgb[1]; c.blue = b.rgb[2];
        }
        return c;
    }

    // ===== scan =====
    var entries, order, notes;

    function entryFor(key, kind, vals, spotName) {
        if (entries[key]) return entries[key];
        var rgb = displayRgb(kind, vals);
        var e = {
            key: key, kind: kind, vals: vals, spotName: spotName || null, rgb: rgb,
            brand: brandIndexFor(kind, vals), uses: { fill: 0, stroke: 0, text: 0, swatch: 0 },
            total: 0, refs: [], items: [], choice: -1, suggestion: "", nearest: nearestBrand(rgb)
        };
        entries[key] = e;
        order.push(e);
        return e;
    }

    // Registers one use of color c. ref = { type, obj, item } is how to change it later.
    function record(c, use, ref) {
        if (!c) return;
        if (c.typename === "GradientColor") { notes.gradients++; return; }
        if (c.typename === "PatternColor") { notes.patterns++; return; }
        if (c.typename === "NoColor") return;
        var e;
        if (c.typename === "SpotColor") {
            var spot = c.spot, p;
            try { p = plain(spot.color); } catch (x) { p = null; }
            if (!p || spot.name === "[Registration]") return;
            e = entryFor("S:" + spot.name, p.kind, p.vals, spot.name);
            ref = { type: "spot", obj: spot, item: ref.item };
        } else {
            var q = plain(c);
            if (!q) return;
            e = entryFor(keyFor(q.kind, q.vals), q.kind, q.vals, null);
        }
        e.uses[use]++;
        e.total++;
        e.refs.push(ref);
        if (ref.item) e.items.push(ref.item);
    }

    function collectSelection(list, out) {
        for (var i = 0; i < list.length; i++) {
            var it = list[i];
            try {
                if (it.typename === "PathItem") out.paths.push(it);
                else if (it.typename === "TextFrame") out.texts.push(it);
                else if (it.typename === "GroupItem") collectSelection(it.pageItems, out);
                else if (it.typename === "CompoundPathItem") collectSelection(it.pathItems, out);
                else if (it.typename === "RasterItem" || it.typename === "PlacedItem") notes.images++;
                else if (it.typename === "SymbolItem") notes.symbols++;
            } catch (e) {}
        }
    }

    function scan(opts) {
        entries = {}; order = [];
        notes = { gradients: 0, patterns: 0, images: 0, symbols: 0 };
        var i, j, paths = [], texts = [];

        if (opts.selection) {
            var sel = { paths: [], texts: [] };
            collectSelection(doc.selection || [], sel);
            paths = sel.paths; texts = sel.texts;
        } else {
            for (i = 0; i < doc.pathItems.length; i++) paths.push(doc.pathItems[i]);
            for (i = 0; i < doc.textFrames.length; i++) texts.push(doc.textFrames[i]);
            try { notes.images = doc.rasterItems.length + doc.placedItems.length; } catch (e) {}
            try { notes.symbols = doc.symbolItems.length; } catch (e) {}
        }

        for (i = 0; i < paths.length; i++) {
            var p = paths[i];
            if (opts.fills) { try { if (p.filled) record(p.fillColor, "fill", { type: "fill", obj: p, item: p }); } catch (e) {} }
            if (opts.strokes) { try { if (p.stroked) record(p.strokeColor, "stroke", { type: "stroke", obj: p, item: p }); } catch (e) {} }
        }

        if (opts.text) {
            for (i = 0; i < texts.length; i++) {
                var tf = texts[i], chars;
                try { chars = tf.textRange.characters; } catch (e) { continue; }
                for (j = 0; j < chars.length; j++) {
                    var a;
                    try { a = chars[j].characterAttributes; } catch (e) { continue; }
                    if (opts.fills) { try { record(a.fillColor, "text", { type: "tfill", obj: a, item: tf }); } catch (e) {} }
                    if (opts.strokes) { try { record(a.strokeColor, "text", { type: "tstroke", obj: a, item: tf }); } catch (e) {} }
                }
            }
        }

        if (opts.swatches && !opts.selection) {
            // Global and spot swatches (shared by every use).
            for (i = 0; i < doc.spots.length; i++) {
                var s = doc.spots[i], sp;
                try {
                    if (s.name === "[Registration]") continue;
                    sp = plain(s.color);
                    if (!sp) continue;
                    var es = entryFor("S:" + s.name, sp.kind, sp.vals, s.name);
                    es.uses.swatch++; es.total++;
                    es.refs.push({ type: "spot", obj: s, item: null });
                } catch (e) {}
            }
            // Plain (non-global) swatches.
            for (i = 0; i < doc.swatches.length; i++) {
                var w = doc.swatches[i], wp;
                try {
                    if (w.color.typename === "SpotColor") continue;
                    wp = plain(w.color);
                    if (!wp) continue;
                    var ew = entryFor(keyFor(wp.kind, wp.vals), wp.kind, wp.vals, null);
                    ew.uses.swatch++; ew.total++;
                    ew.refs.push({ type: "swatch", obj: w, item: null });
                } catch (e) {}
            }
        }

        order.sort(function (x, y) { return y.total - x.total; });
        for (i = 0; i < order.length; i++) suggest(order[i]);
    }

    function suggest(e) {
        e.choice = -1; e.suggestion = "";
        if (e.brand >= 0) { e.suggestion = "brand color"; return; }
        var plainKey = keyFor(e.kind, e.vals);
        if (LEARNED[plainKey]) { e.choice = brandIndexByName(LEARNED[plainKey]); e.suggestion = "remembered"; return; }
        if (KNOWN[plainKey]) { e.choice = brandIndexByName(KNOWN[plainKey]); e.suggestion = "old LTJBSA color"; return; }
    }

    // ===== apply =====
    var layerStates = [];
    function openLayers(layers) {
        for (var i = 0; i < layers.length; i++) {
            var L = layers[i];
            layerStates.push({ layer: L, locked: L.locked, visible: L.visible });
            try { L.locked = false; L.visible = true; } catch (e) {}
            openLayers(L.layers);
        }
    }
    function restoreLayers() {
        for (var i = layerStates.length - 1; i >= 0; i--) {
            var st = layerStates[i];
            try { st.layer.visible = st.visible; st.layer.locked = st.locked; } catch (e) {}
        }
        layerStates = [];
    }

    function withUnlocked(item, fn) {
        if (!item) { fn(); return; }
        var locked = false, hidden = false;
        try { locked = item.locked; hidden = item.hidden; } catch (e) {}
        try { if (locked) item.locked = false; if (hidden) item.hidden = false; } catch (e) {}
        try { fn(); } finally {
            try { if (hidden) item.hidden = true; if (locked) item.locked = true; } catch (e) {}
        }
    }

    function applyAll() {
        var changed = 0, failed = 0, spotsDone = {}, lines = [];
        openLayers(doc.layers);
        try {
            for (var i = 0; i < order.length; i++) {
                var e = order[i];
                if (e.choice < 0) continue;
                var n = 0;
                for (var j = 0; j < e.refs.length; j++) {
                    var ref = e.refs[j];
                    try {
                        (function (r, bi) {
                            withUnlocked(r.item, function () {
                                if (r.type === "fill") r.obj.fillColor = brandColor(bi);
                                else if (r.type === "stroke") r.obj.strokeColor = brandColor(bi);
                                else if (r.type === "tfill") r.obj.fillColor = brandColor(bi);
                                else if (r.type === "tstroke") r.obj.strokeColor = brandColor(bi);
                                else if (r.type === "swatch") r.obj.color = brandColor(bi);
                                else if (r.type === "spot") {
                                    if (!spotsDone[r.obj.name]) {
                                        var oldName = r.obj.name;
                                        r.obj.color = brandColor(bi);
                                        try { r.obj.name = BRAND[bi].name; } catch (x) {}
                                        spotsDone[oldName] = 1;
                                    }
                                }
                            });
                        })(ref, e.choice);
                        n++;
                    } catch (err) { failed++; }
                }
                changed += n;
                lines.push(n + " x  " + describe(e.kind, e.vals, e.spotName) + "  ->  " + BRAND[e.choice].name);
                if (remember.value && e.choice >= 0) LEARNED[keyFor(e.kind, e.vals)] = BRAND[e.choice].name;
            }
        } finally {
            restoreLayers();
        }
        if (remember.value) saveLearned();
        return { changed: changed, failed: failed, text: lines.join("\n") };
    }

    // ===== UI =====
    function fillBrush(g, rgb) { return g.newBrush(g.BrushType.SOLID_COLOR, [rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, 1]); }

    // A button drawn as a color swatch. this.rgb = [r,g,b] or null (draws "Keep").
    function chipButton(parent, w, h) {
        var b = parent.add("button", undefined, "");
        b.preferredSize = [w, h];
        b.rgb = null;
        b.onDraw = function () {
            var g = this.graphics, W = this.size[0], H = this.size[1];
            var pen = g.newPen(g.PenType.SOLID_COLOR, [0.55, 0.55, 0.55, 1], 1);
            g.newPath(); g.rectPath(0, 0, W, H);
            if (this.rgb) {
                g.fillPath(fillBrush(g, this.rgb));
            } else {
                g.fillPath(g.newBrush(g.BrushType.SOLID_COLOR, [0.93, 0.93, 0.93, 1]));
                var tp = g.newPen(g.PenType.SOLID_COLOR, [0.3, 0.3, 0.3, 1], 1);
                var t = "Keep", ts = g.measureString(t);
                g.drawString(t, tp, (W - ts[0]) / 2, (H - ts[1]) / 2);
            }
            g.newPath(); g.rectPath(0, 0, W, H); g.strokePath(pen);
        };
        return b;
    }

    function redraw(ctrl) { try { ctrl.hide(); ctrl.show(); } catch (e) {} }

    // Palette picker. Returns a brand index, -1 for Keep, or null if cancelled.
    function pickBrand(current, forLabel) {
        var w = new Window("dialog", "Choose an LTJBSA color");
        w.alignChildren = "fill";
        w.add("statictext", undefined, "For " + forLabel);
        var result = null, perRow = 5;
        var grid = w.add("group"); grid.orientation = "column"; grid.alignChildren = "left";
        var row = null;
        for (var i = 0; i < BRAND.length; i++) {
            if (i % perRow === 0) { row = grid.add("group"); row.alignChildren = "top"; }
            var cell = row.add("group"); cell.orientation = "column"; cell.alignChildren = "center"; cell.spacing = 2;
            var chip = chipButton(cell, 92, 40);
            chip.rgb = BRAND[i].rgb;
            chip.helpTip = BRAND[i].name + " " + BRAND[i].hex;
            chip.idx = i;
            chip.onClick = function () { result = this.idx; w.close(1); };
            var nm = cell.add("statictext", undefined, (i === current ? "> " : "") + BRAND[i].name);
            nm.preferredSize = [96, 16];
            cell.add("statictext", undefined, BRAND[i].hex);
        }
        var btns = w.add("group"); btns.alignment = "right";
        var keep = btns.add("button", undefined, "Keep original");
        keep.onClick = function () { result = -1; w.close(1); };
        btns.add("button", undefined, "Cancel", { name: "cancel" });
        w.show();
        return result;
    }

    var dlg = new Window("dialog", TITLE);
    dlg.alignChildren = "fill";

    var head = dlg.add("statictext", undefined, "");
    head.preferredSize = [760, 18];

    var optsP = dlg.add("panel", undefined, "Look in");
    optsP.orientation = "row"; optsP.alignChildren = "center";
    var rbDoc = optsP.add("radiobutton", undefined, "Whole document");
    var rbSel = optsP.add("radiobutton", undefined, "Selection only");
    rbDoc.value = true;
    if (!doc.selection || doc.selection.length === 0) rbSel.enabled = false;
    optsP.add("statictext", undefined, "   Include:");
    var cbFill = optsP.add("checkbox", undefined, "Fills"); cbFill.value = true;
    var cbStroke = optsP.add("checkbox", undefined, "Strokes"); cbStroke.value = true;
    var cbText = optsP.add("checkbox", undefined, "Text"); cbText.value = true;
    var cbSw = optsP.add("checkbox", undefined, "Swatches"); cbSw.value = true;
    var cbHide = optsP.add("checkbox", undefined, "Hide brand colors"); cbHide.value = true;

    var listP = dlg.add("panel", undefined, "Colors (most used first)");
    listP.alignChildren = "fill";
    var rows = [];
    for (var r = 0; r < ROWS; r++) {
        var g = listP.add("group");
        g.alignChildren = "center";
        var src = chipButton(g, 40, 22);
        var lbl = g.add("statictext", undefined, "", { multiline: true });
        lbl.preferredSize = [330, 34];
        lbl.characters = 46;
        var arrow = g.add("statictext", undefined, "->");
        var dst = chipButton(g, 40, 22);
        var dl = g.add("statictext", undefined, "", { multiline: true });
        dl.preferredSize = [150, 34];
        var pick = g.add("button", undefined, "Pick");
        pick.preferredSize = [50, 22];
        var show = g.add("button", undefined, "Show");
        show.preferredSize = [50, 22];
        rows.push({ g: g, src: src, lbl: lbl, arrow: arrow, dst: dst, dl: dl, pick: pick, show: show, entry: null });
    }

    var pageG = dlg.add("group"); pageG.alignment = "center";
    var prev = pageG.add("button", undefined, "< Prev");
    var pageL = pageG.add("statictext", undefined, ""); pageL.preferredSize = [150, 18]; pageL.justify = "center";
    var next = pageG.add("button", undefined, "Next >");

    var noteL = dlg.add("statictext", undefined, "", { multiline: true });
    noteL.preferredSize = [760, 32];

    var bottom = dlg.add("group");
    var sugg = bottom.add("button", undefined, "Suggest nearest");
    sugg.helpTip = "Map every off-brand color to the closest LTJBSA color.";
    var reset = bottom.add("button", undefined, "Keep all");
    var remember = bottom.add("checkbox", undefined, "Remember my choices for next time");
    remember.value = true;
    var spacer = bottom.add("group"); spacer.alignment = ["fill", "center"];
    var cancelB = bottom.add("button", undefined, "Cancel", { name: "cancel" });
    var applyB = bottom.add("button", undefined, "Apply", { name: "ok" });

    var page = 0, visible = [];

    function opts() {
        return { selection: rbSel.value, fills: cbFill.value, strokes: cbStroke.value, text: cbText.value, swatches: cbSw.value };
    }

    function rebuildVisible() {
        visible = [];
        for (var i = 0; i < order.length; i++) if (!(cbHide.value && order[i].brand >= 0)) visible.push(order[i]);
        var pages = Math.max(1, Math.ceil(visible.length / ROWS));
        if (page >= pages) page = pages - 1;
    }

    function rowText(e) {
        var lines = describe(e.kind, e.vals, e.spotName) + "  " + hexOf(e.rgb);
        lines += "\n" + usesText(e.uses);
        if (e.brand >= 0) lines += "  (already " + BRAND[e.brand].name + ")";
        return lines;
    }

    function targetText(e) {
        if (e.choice >= 0) return BRAND[e.choice].name + (e.suggestion ? "\n(" + e.suggestion + ")" : "");
        return "Keep" + (e.brand < 0 ? "\nnearest: " + BRAND[e.nearest.index].name : "");
    }

    function refresh() {
        rebuildVisible();
        var pages = Math.max(1, Math.ceil(visible.length / ROWS));
        var offBrand = 0, mapped = 0;
        for (var i = 0; i < order.length; i++) {
            if (order[i].brand < 0) offBrand++;
            if (order[i].choice >= 0) mapped++;
        }
        head.text = doc.name + "  (" + (isCMYK ? "CMYK" : "RGB") + " document)   " + order.length + " colors found, " +
                    offBrand + " off-brand, " + mapped + " set to change.";
        for (var r = 0; r < ROWS; r++) {
            var row = rows[r], e = visible[page * ROWS + r];
            row.entry = e || null;
            row.g.visible = !!e;
            if (!e) continue;
            row.src.rgb = e.rgb; redraw(row.src);
            row.lbl.text = rowText(e);
            row.dst.rgb = e.choice >= 0 ? BRAND[e.choice].rgb : null; redraw(row.dst);
            row.dl.text = targetText(e);
            row.show.enabled = e.items.length > 0;
            row.src.helpTip = e.items.length ? "Select the artwork that uses this color" : "Swatch only";
        }
        pageL.text = visible.length ? "Page " + (page + 1) + " of " + pages + "  (" + visible.length + " shown)" : "No colors to show";
        prev.enabled = page > 0;
        next.enabled = page < pages - 1;
        var n = [];
        if (notes.gradients) n.push(notes.gradients + " gradient fill(s)");
        if (notes.patterns) n.push(notes.patterns + " pattern fill(s)");
        if (notes.images) n.push(notes.images + " image(s)");
        if (notes.symbols) n.push(notes.symbols + " symbol(s)");
        noteL.text = n.length ? "Not changed by this script, check by hand: " + n.join(", ") + "." : "";
    }

    function selectItems(e) {
        try {
            doc.selection = null;
            var seen = [];
            for (var i = 0; i < e.items.length; i++) {
                var it = e.items[i], dup = false;
                for (var j = 0; j < seen.length; j++) if (seen[j] === it) { dup = true; break; }
                if (dup) continue;
                seen.push(it);
                try { it.selected = true; } catch (x) {}
            }
            app.redraw();
        } catch (err) {}
    }

    function bindRow(row) {
        function choose() {
            var e = row.entry; if (!e) return;
            var res = pickBrand(e.choice, describe(e.kind, e.vals, e.spotName));
            if (res === null) return;
            e.choice = res; e.suggestion = "";
            refresh();
        }
        row.dst.onClick = choose;
        row.pick.onClick = choose;
        row.src.onClick = function () { if (row.entry && row.entry.items.length) selectItems(row.entry); };
        row.show.onClick = row.src.onClick;
    }
    for (var b = 0; b < rows.length; b++) bindRow(rows[b]);

    prev.onClick = function () { page--; refresh(); };
    next.onClick = function () { page++; refresh(); };
    function rescan() { scan(opts()); page = 0; refresh(); }
    rbDoc.onClick = rescan; rbSel.onClick = rescan;
    cbFill.onClick = rescan; cbStroke.onClick = rescan; cbText.onClick = rescan; cbSw.onClick = rescan;
    cbHide.onClick = function () { page = 0; refresh(); };
    sugg.onClick = function () {
        for (var i = 0; i < order.length; i++) {
            var e = order[i];
            if (e.brand < 0 && e.choice < 0) { e.choice = e.nearest.index; e.suggestion = "nearest"; }
        }
        refresh();
    };
    reset.onClick = function () {
        for (var i = 0; i < order.length; i++) { order[i].choice = -1; order[i].suggestion = ""; }
        refresh();
    };

    scan(opts());
    refresh();

    if (dlg.show() !== 1) return;

    var mappedCount = 0;
    for (var m = 0; m < order.length; m++) if (order[m].choice >= 0) mappedCount++;
    if (!mappedCount) { alert(TITLE + "\n\nNothing was set to change."); return; }

    var res = applyAll();
    var lastOpts = opts();
    scan(lastOpts);
    var left = [];
    for (var k = 0; k < order.length; k++) {
        if (order[k].brand < 0) left.push(order[k].total + " x  " + describe(order[k].kind, order[k].vals, order[k].spotName));
    }

    var msg = TITLE + "\n\n" + doc.name + "\n\nChanged " + res.changed + " use(s):\n" + res.text;
    if (res.failed) msg += "\n\n" + res.failed + " use(s) could not be changed. Check them by hand.";
    msg += left.length ? "\n\nStill off-brand (" + left.length + "):\n" + left.slice(0, 15).join("\n") + (left.length > 15 ? "\n..." : "")
                       : "\n\nEvery color the script checks is now an LTJBSA brand color.";
    if (noteL.text) msg += "\n\n" + noteL.text;
    msg += "\n\nReview the artwork, then save. To undo everything before saving, use File > Revert.";
    alert(msg);
})();
