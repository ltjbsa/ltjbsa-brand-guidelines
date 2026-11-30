// Tests for LTJBSA_Brand_Color_Swap.jsx (the LTJBSA Color Mapper), run outside Illustrator:
//   node tools/illustrator/test_color_mapper.js
// Part 1 tests the pure helpers. Part 2 runs the whole script against a mock Illustrator
// document and mock ScriptUI, clicks "Suggest nearest", applies, and checks the results.
// The mocks cover only what the script uses; a real run in Illustrator is still the final check.

"use strict";
var fs = require("fs");
var path = require("path");
var assert = require("assert");

var SRC = fs.readFileSync(path.join(__dirname, "LTJBSA_Brand_Color_Swap.jsx"), "utf8").replace(/^#target.*$/m, "");
var passed = 0;
function ok(cond, msg) { assert.ok(cond, msg); passed++; }
function eq(a, b, msg) { assert.deepStrictEqual(a, b, msg); passed++; }

// ---------- Part 1: pure helpers ----------
var pure = SRC.slice(SRC.indexOf("// <pure>"), SRC.indexOf("// </pure>"));
var H = new Function(pure + "\nreturn { BRAND: BRAND, KNOWN: KNOWN, brandIndexFor: brandIndexFor, keyFor: keyFor, hexOf: hexOf," +
    " nearestBrand: nearestBrand, parseMap: parseMap, serializeMap: serializeMap, describe: describe, usesText: usesText," +
    " cmykToRgbNaive: cmykToRgbNaive, brandIndexByName: brandIndexByName };")();

eq(H.BRAND.length, 13, "13 brand colors");
eq(H.brandIndexFor("rgb", [255, 0, 0]), 0, "Lawrence Red by RGB");
eq(H.brandIndexFor("cmyk", [0, 100, 100, 0]), 0, "Lawrence Red by CMYK");
eq(H.brandIndexFor("cmyk", [0.2, 99.6, 100, 0]), 0, "CMYK rounding");
eq(H.brandIndexFor("gray", [80]), 3, "Gray 80% is Charcoal");
eq(H.brandIndexFor("gray", [100]), 2, "Gray 100% is Lawrence Black");
eq(H.brandIndexFor("rgb", [238, 60, 57]), -1, "#EE3C39 is off-brand");
eq(H.keyFor("rgb", [238.2, 59.6, 57]), "R:238,60,57", "key rounding");
eq(H.keyFor("cmyk", [0, 91, 82, 0]), "C:0,91,82,0", "CMYK key");
eq(H.hexOf([238, 60, 57]), "#EE3C39", "hex");
eq(H.BRAND[H.nearestBrand([238, 60, 57]).index].name, "Lawrence Red", "nearest to #EE3C39");
eq(H.BRAND[H.nearestBrand([34, 31, 31]).index].name, "Charcoal", "nearest to #221F1F");
eq(H.BRAND[H.nearestBrand([250, 10, 140]).index].name, "Storm Pink", "nearest to a hot pink");
eq(H.nearestBrand([255, 0, 0]).distance, 0, "exact match has distance 0");
eq(H.cmykToRgbNaive([0, 0, 0, 100]), [0, 0, 0], "naive CMYK black");
var m = H.parseMap("# comment\nR:1,2,3=Charcoal\nbad line\nR:4,5,6=Not A Brand\nC:0,91,82,0=Lawrence Red\n");
eq(m, { "R:1,2,3": "Charcoal", "C:0,91,82,0": "Lawrence Red" }, "parseMap keeps only valid brand names");
eq(H.parseMap(H.serializeMap(m)), m, "serialize round trip");
eq(H.describe("rgb", [1, 2, 3], "PANTONE 485 C"), "Swatch \"PANTONE 485 C\" (RGB 1, 2, 3)", "describe swatch");
eq(H.usesText({ fill: 2, stroke: 0, text: 1, swatch: 1 }), "fill 2, text 1, swatch 1", "usesText");
for (var k in H.KNOWN) ok(H.brandIndexByName(H.KNOWN[k]) >= 0, "KNOWN maps to a real brand name: " + k);

// KNOWN must match MAP in tools/render_logos.py.
var py = fs.readFileSync(path.join(__dirname, "..", "render_logos.py"), "utf8");
var mapBlock = py.slice(py.indexOf("MAP = {"), py.indexOf("}", py.indexOf("MAP = {")));
var hexToName = {};
H.BRAND.forEach(function (b) { hexToName[b.hex] = b.name; });
var pyMap = {};
var re = /\("(rgb|cmyk)",\s*([\d,\s]+)\):\s*"(#[0-9A-F]{6})"/g, mm;
while ((mm = re.exec(mapBlock))) {
    var vals = mm[2].split(",").map(function (v) { return v.trim(); }).filter(Boolean).join(",");
    pyMap[(mm[1] === "rgb" ? "R:" : "C:") + vals] = hexToName[mm[3]];
}
eq(H.KNOWN, pyMap, "KNOWN in the script matches MAP in render_logos.py");

// ---------- Part 2: whole script against mocks ----------
function rgbC(r, g, b) { return { typename: "RGBColor", red: r, green: g, blue: b }; }
var files = {};
var alerts = [];
var ctx = {
    DocumentColorSpace: { RGB: 1, CMYK: 2 },
    ImageColorSpace: { CMYK: 1, RGB: 2 }, ColorConvertPurpose: { defaultpurpose: 1 },
    RGBColor: function () { this.typename = "RGBColor"; },
    CMYKColor: function () { this.typename = "CMYKColor"; },
    Folder: { userData: "/mock/userdata" },
    File: function (p) {
        return {
            path: p, encoding: "", parent: { exists: true, create: function () {} },
            get exists() { return p in files; },
            open: function () { return true; }, close: function () {},
            read: function () { return files[p] || ""; },
            write: function (t) { files[p] = t; }
        };
    },
    alert: function (t) { alerts.push(t); },
    confirm: function () { return true; }
};

// Window mock: every control is a plain object; show() calls ctx.onShow(win).
function Control(type, text, props) {
    this.type = type; this.text = text || ""; this.props = props || {}; this.children = [];
    this.value = false; this.enabled = true; this.visible = true;
}
Control.prototype.add = function (type, bounds, text, props) {
    var c = new Control(type, text, props); c.parentWin = this.parentWin || this; this.children.push(c); return c;
};
Control.prototype.hide = function () {}; Control.prototype.show = function () {};
Control.prototype.find = function (pred) {
    var out = [];
    (function walk(n) { n.children.forEach(function (c) { if (pred(c)) out.push(c); walk(c); }); })(this);
    return out;
};
ctx.Window = function (type, title) {
    var w = new Control("window", title); w.parentWin = w; w.result = 2;
    w.close = function (n) { w.result = n; };
    w.show = function () { var r = ctx.onShow(w); return r === undefined ? w.result : r; };
    return w;
};

// The document.
function path_(name, fill, stroke, extra) {
    var p = { typename: "PathItem", name: name, filled: !!fill, stroked: !!stroke, fillColor: fill, strokeColor: stroke,
              locked: false, hidden: false, selected: false };
    for (var k in extra || {}) p[k] = extra[k];
    return p;
}
var pantone = { name: "PANTONE 485 C", color: rgbC(220, 20, 30) };
var p1 = path_("old red + old charcoal stroke", rgbC(238, 60, 57), rgbC(34, 31, 31));
var p2 = path_("already brand", rgbC(255, 0, 0), null);
var p3 = path_("unknown green", rgbC(10, 200, 20), null);
var p4 = path_("locked spot", { typename: "SpotColor", spot: pantone, tint: 100 }, null, { locked: true, hidden: true });
var p5 = path_("gradient", { typename: "GradientColor" }, null);
var chars = [{ characterAttributes: { fillColor: rgbC(238, 60, 57), strokeColor: { typename: "NoColor" } } },
             { characterAttributes: { fillColor: rgbC(0, 0, 0), strokeColor: { typename: "NoColor" } } }];
var tf = { typename: "TextFrame", locked: false, hidden: false, textRange: { characters: chars } };
var lockedLayer = { locked: true, visible: false, layers: [] };
var doc = {
    name: "Test.ai", documentColorSpace: 1, selection: [],
    pathItems: [p1, p2, p3, p4, p5], textFrames: [tf],
    rasterItems: [{}], placedItems: [], symbolItems: [],
    spots: [pantone, { name: "[Registration]", color: rgbC(0, 0, 0) }],
    swatches: [{ name: "green swatch", color: rgbC(10, 200, 20) }, { name: "pantone", color: { typename: "SpotColor", spot: pantone } }],
    layers: [lockedLayer]
};
ctx.app = { documents: [doc], activeDocument: doc, redraw: function () {},
            convertSampleColor: function () { throw new Error("not available"); } };

var shown = 0;
ctx.onShow = function (w) {
    shown++;
    var btn = function (t) { return w.find(function (c) { return c.type === "button" && c.text === t; })[0]; };
    var head = w.find(function (c) { return c.type === "statictext"; })[0].text;
    ok(/6 colors found, 4 off-brand, 2 set to change/.test(head), "header before suggestions: " + head);
    var note = w.find(function (c) { return c.props.multiline && /Not changed/.test(c.text); })[0];
    ok(note && /1 gradient fill\(s\)/.test(note.text) && /1 image\(s\)/.test(note.text), "gradient and image noted");
    btn("Suggest nearest").onClick();
    head = w.find(function (c) { return c.type === "statictext"; })[0].text;
    ok(/4 set to change/.test(head), "after Suggest nearest: " + head);
    return 1; // Apply
};

var names = Object.keys(ctx);
new Function(names.join(","), SRC).apply(null, names.map(function (n) { return ctx[n]; }));

eq(shown, 1, "dialog shown once");
eq([p1.fillColor.red, p1.fillColor.green, p1.fillColor.blue], [255, 0, 0], "old red fill -> Lawrence Red");
eq([p1.strokeColor.red, p1.strokeColor.green, p1.strokeColor.blue], [51, 51, 51], "old charcoal stroke -> Charcoal");
eq(p2.fillColor.red, 255, "brand color untouched");
ok(p3.fillColor.typename === "RGBColor" && !(p3.fillColor.red === 10 && p3.fillColor.green === 200), "unknown green mapped to nearest");
eq([pantone.color.red, pantone.color.green, pantone.color.blue], [255, 0, 0], "spot swatch updated to Lawrence Red");
eq(pantone.name, "Lawrence Red", "spot swatch renamed");
eq([p4.locked, p4.hidden], [true, true], "locked and hidden item restored");
eq([lockedLayer.locked, lockedLayer.visible], [true, false], "locked hidden layer restored");
eq(chars[0].characterAttributes.fillColor.red, 255, "text fill changed");
eq(chars[1].characterAttributes.fillColor.red, 0, "black text untouched");
eq(doc.swatches[0].color.typename, "RGBColor", "plain swatch is still a color");
ok(!(doc.swatches[0].color.red === 10 && doc.swatches[0].color.green === 200), "plain swatch mapped too");
var saved = files["/mock/userdata/LTJBSA/color_map.txt"] || "";
ok(/R:238,60,57=Lawrence Red/.test(saved) && /R:10,200,20=/.test(saved), "choices remembered");
eq(alerts.length, 1, "one summary alert");
ok(/Every color the script checks is now an LTJBSA brand color/.test(alerts[0]), "summary says all brand:\n" + alerts[0]);

console.log("All " + passed + " checks passed.");
