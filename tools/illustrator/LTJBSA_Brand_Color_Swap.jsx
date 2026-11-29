/*
  LTJBSA Brand Color Swap for Adobe Illustrator
  ---------------------------------------------
  Replaces off-brand colors in the open document with the LTJBSA brand colors,
  in fills and strokes of paths, text, and process swatches.

  How to run:
    1. Open one master .ai file from the shared drive.
    2. File > Scripts > Other Script... and choose this file.
    3. The script counts what it would change and asks before changing anything.
    4. Check the artwork, then save (keep "Create PDF Compatible File" on).
    5. In the repo, run: python tools/sync_artwork.py
       docs/color-check.md should show the file as "All brand colors."

  Not handled (do these by hand): gradients, placed images, the Est. 1952
  outline and white version, and new artboards. Locked or hidden items are
  (and locked or hidden layers) are opened only while the script runs, then restored.

  The swap table matches MAP in tools/render_logos.py. Keep the two in sync.
*/

#target illustrator

(function () {
    // Source color -> brand color name. Keys: "C:c,m,y,k" (0-100) or "R:r,g,b" (0-255).
    var SWAPS = {
        // Reds -> Lawrence Red
        "C:0,91,82,0": "Red", "C:0,99,100,0": "Red",
        "R:204,0,51": "Red", "R:236,30,36": "Red", "R:237,32,36": "Red", "R:238,60,57": "Red",
        // Charcoals -> Charcoal
        "C:69,64,64,66": "Charcoal", "C:69,63,62,58": "Charcoal", "C:70,67,64,74": "Charcoal", "R:34,31,31": "Charcoal",
        // Rich blacks -> Black
        "C:75,68,67,90": "Black", "R:35,31,32": "Black",
        // Greys -> Dugout Grey
        "R:196,199,201": "Dugout Grey", "R:153,153,153": "Dugout Grey",
        "R:195,197,199": "Dugout Grey", "R:204,203,203": "Dugout Grey",
        // Old pinks -> Storm Pink
        "R:234,128,176": "Storm Pink", "R:255,0,153": "Storm Pink"
    };

    // Brand colors: exact RGB for RGB documents, official CMYK for CMYK documents.
    var BRAND = {
        "Red":         { rgb: [255, 0, 0],     cmyk: [0, 100, 100, 0] },
        "Black":       { rgb: [0, 0, 0],       cmyk: [0, 0, 0, 100] },
        "Charcoal":    { rgb: [51, 51, 51],    cmyk: [0, 0, 0, 80] },
        "Dugout Grey": { rgb: [204, 204, 204], cmyk: [0, 0, 0, 20] },
        "Storm Pink":  { rgb: [255, 20, 147],  cmyk: [0, 92, 42, 0] }
    };

    // Special Logo files keep their own colors.
    var SPECIAL = {
        "LT Flag Hat.ai": 1, "MBC Logo Flag.ai": 1,
        "LT_Logo_beach.ai": 1, "MBC Logo Pastel.ai": 1
    };

    if (app.documents.length === 0) {
        alert("LTJBSA Brand Color Swap\n\nOpen an Illustrator file first.");
        return;
    }
    var doc = app.activeDocument;
    if (SPECIAL[doc.name]) {
        alert("LTJBSA Brand Color Swap\n\n" + doc.name + " is a Special Logo file. " +
              "Special Logos keep their own colors, so nothing was changed.");
        return;
    }
    var isCMYK = (doc.documentColorSpace === DocumentColorSpace.CMYK);

    // Locked or hidden layers block changes, so open them for the run and restore them after.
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
    }

    function r(v) { return Math.round(v); }

    function keyOf(c) {
        if (!c) return null;
        if (c.typename === "CMYKColor") return "C:" + r(c.cyan) + "," + r(c.magenta) + "," + r(c.yellow) + "," + r(c.black);
        if (c.typename === "RGBColor") return "R:" + r(c.red) + "," + r(c.green) + "," + r(c.blue);
        return null;
    }

    function brandColor(name) {
        var b = BRAND[name], c;
        if (isCMYK) {
            c = new CMYKColor();
            c.cyan = b.cmyk[0]; c.magenta = b.cmyk[1]; c.yellow = b.cmyk[2]; c.black = b.cmyk[3];
        } else {
            c = new RGBColor();
            c.red = b.rgb[0]; c.green = b.rgb[1]; c.blue = b.rgb[2];
        }
        return c;
    }

    var counts = {}, skipped = 0, gradients = 0;
    function tally(src, dst) {
        var k = src + "  ->  " + dst;
        counts[k] = (counts[k] || 0) + 1;
    }

    // Returns the brand name for a color, or null. Notes gradients.
    function target(c) {
        if (!c) return null;
        if (c.typename === "GradientColor") { gradients++; return null; }
        var k = keyOf(c);
        return (k && SWAPS[k]) ? { key: k, name: SWAPS[k] } : null;
    }

    function withUnlocked(item, fn) {
        var locked = false, hidden = false;
        try { locked = item.locked; hidden = item.hidden; } catch (e) {}
        try {
            if (locked) item.locked = false;
            if (hidden) item.hidden = false;
            fn();
        } catch (e) {
            skipped++;
        }
        try {
            if (hidden) item.hidden = true;
            if (locked) item.locked = true;
        } catch (e) {}
    }

    function scan(apply) {
        counts = {}; skipped = 0; gradients = 0;
        var i, t, item;

        // 1. Process swatches (spot colors that are process type): updating the swatch updates every use.
        for (i = 0; i < doc.spots.length; i++) {
            var spot = doc.spots[i];
            try {
                if (spot.name === "[Registration]") continue;
                t = target(spot.color);
                if (t) {
                    tally(t.key + " (swatch " + spot.name + ")", t.name);
                    if (apply) spot.color = brandColor(t.name);
                }
            } catch (e) {}
        }

        // 2. Paths (includes paths inside groups and compound paths).
        for (i = 0; i < doc.pathItems.length; i++) {
            item = doc.pathItems[i];
            var fillT = null, strokeT = null;
            try { if (item.filled) fillT = target(item.fillColor); } catch (e) {}
            try { if (item.stroked) strokeT = target(item.strokeColor); } catch (e) {}
            if (fillT) tally(fillT.key + " fill", fillT.name);
            if (strokeT) tally(strokeT.key + " stroke", strokeT.name);
            if (apply && (fillT || strokeT)) {
                (function (it, f, s) {
                    withUnlocked(it, function () {
                        if (f) it.fillColor = brandColor(f.name);
                        if (s) it.strokeColor = brandColor(s.name);
                    });
                })(item, fillT, strokeT);
            }
        }

        // 3. Live text, character by character.
        for (i = 0; i < doc.textFrames.length; i++) {
            var tf = doc.textFrames[i];
            var chars;
            try { chars = tf.textRange.characters; } catch (e) { continue; }
            for (var j = 0; j < chars.length; j++) {
                var attr = chars[j].characterAttributes;
                var cf = null, cs = null;
                try { cf = target(attr.fillColor); } catch (e) {}
                try { cs = target(attr.strokeColor); } catch (e) {}
                if (cf) tally(cf.key + " text fill", cf.name);
                if (cs) tally(cs.key + " text stroke", cs.name);
                if (apply && (cf || cs)) {
                    (function (a, f, s) {
                        withUnlocked(tf, function () {
                            if (f) a.fillColor = brandColor(f.name);
                            if (s) a.strokeColor = brandColor(s.name);
                        });
                    })(attr, cf, cs);
                }
            }
        }
    }

    function report() {
        var lines = [], total = 0;
        for (var k in counts) {
            if (counts.hasOwnProperty(k)) {
                lines.push(counts[k] + " x  " + k);
                total += counts[k];
            }
        }
        lines.sort();
        return { total: total, text: lines.join("\n") };
    }

    // Pass 1: count only.
    scan(false);
    var pre = report();
    var notes = "";
    if (gradients) notes += "\n\n" + gradients + " gradient(s) found. Gradients are not changed; check them by hand.";

    if (pre.total === 0) {
        alert("LTJBSA Brand Color Swap\n\n" + doc.name + "\n\nNo off-brand colors found. Nothing to change." + notes);
        return;
    }

    var ok = confirm("LTJBSA Brand Color Swap\n\n" + doc.name + " (" + (isCMYK ? "CMYK" : "RGB") + " document)\n\n" +
                     "Found " + pre.total + " color(s) to change:\n\n" + pre.text + notes +
                     "\n\nApply these changes?");
    if (!ok) return;

    // Pass 2: apply.
    openLayers(doc.layers);
    try {
        scan(true);
    } finally {
        restoreLayers();
    }
    var done = report();

    // Pass 3: check what is left.
    scan(false);
    var left = report();

    var msg = "LTJBSA Brand Color Swap\n\n" + doc.name + "\n\nChanged " + done.total + " color(s).";
    if (skipped) msg += "\n" + skipped + " item(s) could not be changed. Check them by hand.";
    if (left.total) msg += "\n\nStill off-brand:\n" + left.text;
    else msg += "\n\nAll colors the script checks are now brand colors.";
    msg += notes + "\n\nReview the artwork, then save. To undo everything before saving, use File > Revert.";
    alert(msg);
})();
