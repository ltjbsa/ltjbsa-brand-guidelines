// Tests for LTJBSA_Artboard_Renamer.jsx, run outside Illustrator:
//   node tools/illustrator/test_artboard_renamer.js
// Part 1 tests the pure helpers. Part 2 runs the whole script against a mock Illustrator
// document and mock ScriptUI, types a prefix and names, renames, and checks the results.
// The mocks cover only what the script uses; a real run in Illustrator is still the final check.

"use strict";
var fs = require("fs");
var path = require("path");
var assert = require("assert");

var SRC = fs.readFileSync(path.join(__dirname, "LTJBSA_Artboard_Renamer.jsx"), "utf8").replace(/^#target.*$/m, "");
var passed = 0;
function ok(cond, msg) { assert.ok(cond, msg); passed++; }
function eq(a, b, msg) { assert.deepStrictEqual(a, b, msg); passed++; }

// ---------- Part 1: pure helpers ----------
var pure = SRC.slice(SRC.indexOf("// <pure>"), SRC.indexOf("// </pure>"));
var H = new Function(pure + "\nreturn { LETTERS: LETTERS, letterFor: letterFor, overlapArea: overlapArea, rectArea: rectArea," +
    " buildSuffix: buildSuffix, buildName: buildName, dedupe: dedupe, clean: clean, codesArePrefixFree: codesArePrefixFree };")();

ok(H.codesArePrefixFree(), "every suffix reads one way");
var codes = H.LETTERS.map(function (l) { return l.code; });
eq(codes.length, new Set(codes).size, "codes are unique");
eq(H.letterFor("rgb", [255, 0, 0]), "R", "red");
eq(H.letterFor("cmyk", [0, 0, 0, 100]), "K", "black is K");
eq(H.letterFor("gray", [20]), "G", "gray 20% is Dugout Grey");
eq(H.letterFor("rgb", [47, 74, 83]), "DG", "Carroll Green is DG");
eq(H.letterFor("rgb", [238, 60, 57]), "X", "off-brand is X");
eq(H.overlapArea([0, 100, 100, 0], [50, 100, 150, 0]), 5000, "overlap");
eq(H.overlapArea([0, 100, 100, 0], [200, 100, 300, 0]), 0, "no overlap");
eq(H.buildSuffix("K", { K: 10000, W: 2000, R: 500, G: 800 }), "KWGR", "background first, then by area");
eq(H.buildSuffix(null, { R: 3000, W: 1000 }), "RW", "no background");
eq(H.buildName("STORM", "Bolt", "RWK", true), "STORM_Bolt_RWK_t", "clear adds _t");
eq(H.buildName("", "Bolt No Text", "KWGR", false), "Bolt_No_Text_KWGR", "spaces to underscores, empty prefix dropped");
eq(H.buildName(" ", "", "", true), "t", "only _t part when nothing else");
eq(H.dedupe(["A", "A", null, "B"], ["B"]), ["A", "A_2", null, "B_2"], "dedupe against new and kept names");

// Brand colors must match the Color Mapper's.
var mapper = fs.readFileSync(path.join(__dirname, "LTJBSA_Brand_Color_Swap.jsx"), "utf8");
var mp = mapper.slice(mapper.indexOf("// <pure>"), mapper.indexOf("// </pure>"));
var BR = new Function(mp + "\nreturn BRAND;")();
eq(H.LETTERS.map(function (l) { return [l.name, l.rgb, l.cmyk]; }), BR.map(function (b) { return [b.name, b.rgb, b.cmyk]; }),
   "LETTERS uses the same 13 brand colors as the Color Mapper");

// ---------- Part 2: whole script against mocks ----------
function rgbC(r, g, b) { return { typename: "RGBColor", red: r, green: g, blue: b }; }
var alerts = [];
var ctx = { alert: function (t) { alerts.push(t); } };

function Control(type, text, props) {
    this.type = type; this.text = text || ""; this.props = props || {}; this.children = [];
    this.value = false; this.enabled = true; this.visible = true;
}
Control.prototype.add = function (type, bounds, text, props) { var c = new Control(type, text, props); this.children.push(c); return c; };
Control.prototype.find = function (pred) {
    var out = [];
    (function walk(n) { n.children.forEach(function (c) { if (pred(c)) out.push(c); walk(c); }); })(this);
    return out;
};
ctx.Window = function (type, title) {
    var w = new Control("window", title);
    w.show = function () { return ctx.onShow(w); };
    return w;
};

var layer = { typename: "Layer", visible: true, parent: { typename: "Document" } };
function p(bounds, fill, extra) {
    var o = { typename: "PathItem", parent: layer, hidden: false, guides: false, clipping: false,
              visibleBounds: bounds, filled: !!fill, fillColor: fill, stroked: false, strokeWidth: 0, length: 0 };
    for (var k in extra || {}) o[k] = extra[k];
    return o;
}
// Artboard 1: black background, white (2000), red (500), grey stroke.
// Artboard 2: no background, red (3000) and white (1000).
// Artboard 3: empty.  Artboard 4: no background, off-brand color, hidden green ignored.
var boardsRects = [[0, 100, 100, 0], [200, 100, 300, 0], [400, 100, 500, 0], [600, 100, 700, 0]];
var doc = {
    name: "Storm Bolt Logo.ai",
    artboards: [{ name: "Artboard 1", artboardRect: boardsRects[0] }, { name: "Artboard 2", artboardRect: boardsRects[1] },
                { name: "Empty", artboardRect: boardsRects[2] }, { name: "Artboard 4", artboardRect: boardsRects[3] }],
    pathItems: [
        p([0, 100, 100, 0], rgbC(0, 0, 0)),
        p([10, 90, 60, 50], rgbC(255, 255, 255)),
        p([70, 30, 95, 10], rgbC(255, 0, 0)),
        p([10, 40, 40, 10], null, { stroked: true, strokeWidth: 4, length: 200, strokeColor: rgbC(204, 204, 204) }),
        p([200, 80, 300, 50], rgbC(255, 0, 0)),
        p([220, 40, 270, 20], rgbC(255, 255, 255)),
        p([610, 90, 650, 50], rgbC(238, 60, 57)),
        p([600, 100, 700, 0], rgbC(0, 200, 0), { hidden: true })
    ],
    textFrames: [], rasterItems: [], placedItems: []
};
ctx.app = { documents: [doc], activeDocument: doc };

ctx.onShow = function (w) {
    var edits = w.find(function (c) { return c.type === "edittext"; });
    var prefix = edits[0], name = edits[1];
    prefix.text = "STORM"; prefix.onChanging();
    name.text = "Bolt"; name.onChanging();
    // Row 2 gets its own name. Rows are: [prefix, name] then per row [name, suffix].
    var row2name = edits[2 + 2];
    row2name.text = "Bolt No Text"; row2name.onChanging();
    var outs = w.find(function (c) { return c.type === "statictext" && /^STORM_|^\(keep current\)$/.test(c.text); }).map(function (c) { return c.text; });
    eq(outs, ["STORM_Bolt_KWGR", "STORM_Bolt_No_Text_RW_t", "(keep current)", "STORM_Bolt_X_t"], "preview names");
    var notes = w.find(function (c) { return c.type === "statictext" && /^(X = off-brand|empty)$/.test(c.text); }).map(function (c) { return c.text; });
    eq(notes, ["empty", "X = off-brand"], "row notes");
    return 1;
};

var names = Object.keys(ctx);
new Function(names.join(","), SRC).apply(null, names.map(function (n) { return ctx[n]; }));

eq(doc.artboards.map(function (a) { return a.name; }), ["STORM_Bolt_KWGR", "STORM_Bolt_No_Text_RW_t", "Empty", "STORM_Bolt_X_t"], "artboards renamed");
eq(alerts.length, 1, "one summary alert");
ok(/Renamed 3 artboard/.test(alerts[0]), "summary count");

console.log("All " + passed + " checks passed.");
