"""Generate the LTJBSA Brand Guidelines as one HTML file (src/build/index.html).

Run tools/build_pdf.py to build the PDF. Every page is defined below with page();
the palette is PAL, CMYK overrides are CMYK, and the table of contents is contents.
"""
import sys, html

import os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")

# ---------- palette (Canva "LTJBSA Colors", sampled from screenshot; first three confirmed in design system) ----------
PAL = [
    ("Lawrence Red", "#FF0000", "Core"),
    ("Lawrence White", "#FFFFFF", "Core"),
    ("Lawrence Black", "#000000", "Core"),
    ("Charcoal", "#333333", "Neutral"),
    ("Dugout Grey", "#CCCCCC", "Neutral"),
    ("LTJBSA Grey", "#B2B3B2", "Neutral"),
    ("Aluminum Grey", "#F4F6F8", "Neutral"),
    ("Light Blue", "#66CCFF", "Accent"),
    ("Light Purple", "#898293", "Accent"),
    ("Softball Yellow", "#EAE71C", "Accent"),
    ("Ewing Blue", "#2B3073", "Accent"),
    ("Carroll Green", "#2F4A53", "Accent"),
    ("Storm Pink", "#FF1493", "Accent"),
]


CMYK = {"#FF0000": "0, 100, 100, 0", "#000000": "0, 0, 0, 100", "#CCCCCC": "0, 0, 0, 20", "#FFFFFF": "0, 0, 0, 0", "#B2B3B2": "31, 24, 25, 0"}


def cmyk(h):
    if h.upper() in CMYK:
        return CMYK[h.upper()]
    r, g, b = [c / 255 for c in rgb(h)]
    k = 1 - max(r, g, b)
    if k >= 1:
        return "0, 0, 0, 100"
    c, m, y = [(1 - x - k) / (1 - k) for x in (r, g, b)]
    return ", ".join(str(round(v * 100)) for v in (c, m, y, k))


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(h):
    def f(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb(h)
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def grade(r):
    if r >= 7:
        return "AAA"
    if r >= 4.5:
        return "AA"
    if r >= 3:
        return "Large text only"
    return "Not for text"


def ink(h):
    return "#FFFFFF" if ratio(h, "#FFFFFF") >= ratio(h, "#000000") else "#000000"


# ---------- web and email tokens, grouped like the brand palette (Core, Neutral, Accent) ----------
# Each token is a brand color, or a brand color mixed with white (-tint, -line) or black (-deep, -press).
# The one exception is --green #15803D, kept so a "complete" status still reads as green;
# its text color, --green-deep, is Carroll Green.
TOK = [
    ("Core", "--red", "#FF0000", "Lawrence Red. H2 rule, masthead stripe, red status edge, red divider"),
    ("Core", "--red-deep", "#CC0000", "Lawrence Red, darkened. Prose links, primary button fill (white text)"),
    ("Core", "--red-press", "#A60000", "Lawrence Red, darkened. Primary button hover (white text)"),
    ("Core", "--red-tint", "#FFF1F1", "Red status card and notice background"),
    ("Core", "--red-line", "#FFD1D1", "Red notice border"),
    ("Core", "--black", "#000000", "Lawrence Black. Headings, numerals' fill, dark button fill (white text), focus ring, masthead gradient end"),
    ("Core", "--white", "#FFFFFF", "Lawrence White. Cards and page; text on red-deep, red-press, black, charcoal, and navy fills"),
    ("Neutral", "--charcoal", "#333333", "Charcoal. Body text, masthead gradient start, dark button hover"),
    ("Neutral", "--charcoal-muted", "#5C5C5C", "Charcoal, lightened. Muted text: meta lines, captions, footers"),
    ("Neutral", "--line", "#CCCCCC", "Dugout Grey. Card and table borders; masthead intro text on charcoal"),
    ("Neutral", "--line-soft", "#EDEDED", "Dugout Grey, lightened. Heading underlines, row rules"),
    ("Neutral", "--surface", "#F4F6F8", "Aluminum Grey. Page and footer band, neutral notice, meta block"),
    ("Accent", "--ice", "#66CCFF", "Light Blue. Open accordion edge, info edge, nav chip hover fill (charcoal text only), masthead eyebrow"),
    ("Accent", "--ice-deep", "#336680", "Light Blue, darkened. Ice pill, badge, and toast text"),
    ("Accent", "--ice-tint", "#EAF7FF", "Info notice background, ice button fill"),
    ("Accent", "--ice-line", "#B8E5FF", "Info notice border"),
    ("Accent", "--green", "#15803D", "Web only. Complete or confirmed: green status edge"),
    ("Accent", "--green-deep", "#2F4A53", "Carroll Green. Green pill, badge, and toast text"),
    ("Accent", "--green-tint", "#ECFDF5", "Green status card and notice background"),
    ("Accent", "--yellow", "#EAE71C", "Softball Yellow. Action required: yellow status edge and borders (charcoal text only as a fill)"),
    ("Accent", "--yellow-deep", "#5E5C0B", "Softball Yellow, darkened. Yellow pill, badge, toast, and email status badge text"),
    ("Accent", "--yellow-tint", "#FDFDED", "Yellow status card, notice, and badge background"),
    ("Accent", "--navy", "#2B3073", "Ewing Blue. Data: table headers (white text), data pills, and stat numbers"),
    ("Accent", "--navy-tint", "#EEEEF4", "Navy pill and badge background"),
]

pages = []


def page(inner, cls="", footer=True, style="", toc=None):
    pages.append((inner, cls, footer, style, toc))


def head(kicker, title, intro=""):
    h = f'<div class="kick">{kicker}</div><h1>{title}</h1>'
    if intro:
        h += f'<p class="intro">{intro}</p>'
    return h


def logo(name, h=None, w=None, extra=""):
    st = ""
    if h:
        st += f"height:{h};"
    if w:
        st += f"width:{w};"
    return f'<img src="logos/{name}.png" style="{st}{extra}" alt="">'


def tile(inner, bg="#FFFFFF", label="", sub="", h="2.0in", border=True, labelcolor=None):
    b = "border:1px solid #CCCCCC;" if border else ""
    lc = labelcolor or "#000000"
    cap = ""
    if label:
        cap = f'<div class="cap"><b>{label}</b>' + (f"<span>{sub}</span>" if sub else "") + "</div>"
    return f'<div class="tilewrap"><div class="tile" style="background:{bg};height:{h};{b}">{inner}</div>{cap}</div>'


# ================= PAGE 1: COVER =================
page(f"""
<div class="cover">
  <div class="bar"></div>
  <div class="coverlogo">{logo('lcity', h='3.6in')}</div>
  <div class="covertxt">
    <div class="covertitle">Brand Guidelines</div>
    <div class="coversub">Fonts, colors, and logo usage for designers</div>
    <div class="coverorg">Lawrence Township Junior Baseball Softball Association (LTJBSA)</div>
    <div class="coverver">Version Nov 2026</div>
  </div>
</div>
""", cls="coverpage", footer=False)

# ================= PAGE 2: ABOUT + CONTENTS =================
page(f"""
{head('About This Guide', 'Brand Guidelines for Designers',
      'This guide covers the three things a designer needs to produce LTJBSA material that looks right: logos, colors, and fonts.')}
<div class="two">
  <div>
    <h2>Contents</h2>
    %%TOC%%
  </div>
  <div>
    <h2>Naming the Organization</h2>
    <p>The only permitted expansion of LTJBSA is:</p>
    <p class="callout"><b>Lawrence Township Junior Baseball Softball Association</b></p>
    <ul>
      <li>No ampersand and no "and" between Baseball and Softball.</li>
      <li>The abbreviation is LTJBSA. In running copy, the acronym alone is preferred.</li>
    </ul>
    <h2>LTJBSA Programs</h2>
    <ul class="tight">
      <li>Lawrence Little League</li>
      <li>Lawrence Storm</li>
      <li>Lawrence Thunder</li>
      <li>Mercer Baseball Club</li>
      <li>LTJBSA Tee Ball</li>
      <li>Snack Shack</li>
    </ul>
  </div>
</div>
""")

# ================= WHO WE ARE =================
page(f"""
{head('Brand', 'Who We Are')}
<div class="who">
  <div class="whotxt">
    <p>We believe that providing a trusted, hometown space where kids can try, learn, and grow can make a lasting, positive impact on a player&#8217;s development as an athlete and a person.</p>
    <p>Getting up to bat is scary. But so is a job interview. Or giving a presentation. Life has a lot of scary moments, and part of growing up is learning how to deal with them.</p>
    <p>Sports create anxiety-filled situations where kids can learn to cope with pressure and shine, rather than struggle in the moment. Fundamentally, what happens on our fields doesn&#8217;t matter, so players get to learn how to thrive in a setting that ultimately doesn&#8217;t mean anything if they fail.</p>
  </div>
  <div class="whoimg"><img src="logos/we_are.png" alt=""></div>
</div>
""", toc="Who We Are")

# ================= LOGO SUITE =================
def mini(img, label, sub, bg="#FFFFFF", border=True, h="1.15in"):
    return tile(logo(img, h="1.0in"), bg=bg, label=label, sub=sub, h=h, border=border)


page(f"""
{head('Logos', 'The Logo Suite', 'The main logos, grouped by who they represent. Every version is on the pages that follow. Use only approved logos, exactly as supplied.')}
<h2>LTJBSA</h2>
<div class="grid4">
  {mini('lcity','Lawrence L','')}
</div>
<h2>Lawrence Little League</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr);gap:.15in">
  {tile(logo('lll1952', h='1.0in'), bg='#FFFFFF', label='Circle Patch', sub='Lawrence Little League, est. 1952', h='1.15in')}
  {tile(logo('ll52_red', w='88%'), bg='#FFFFFF', label='Est. 1952', h='1.15in')}
  {tile(logo('script_thin', w='92%'), bg='#FFFFFF', label='Script', h='1.15in')}
</div>
<h2>Competitive Travel Family</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr);gap:.15in">
  {tile(logo('storm_main', h='.95in'), bg='#FFFFFF', label='Lawrence Storm', h='1.1in')}
  {tile(logo('thunder_main_l', h='1.0in'), bg='#FFFFFF', label='Lawrence Thunder', h='1.1in')}
  {tile(logo('mbc_full', h='.95in'), bg='#FFFFFF', label='Mercer Baseball Club', h='1.1in')}
</div>
<h2>Snack Shack</h2>
<div class="grid3" style="gap:.15in">
  {tile(logo('ss_circle', h='.9in'), label='Circle Logo', h='1.0in')}
  {tile(logo('ss_wf_kr', h='.9in'), label='World-Famous', h='1.0in')}
</div>
""", toc="Logo Suite")


# Palette chips shown under each group of logos. Names and values come from PAL.
PALHEX = {n: h for n, h, g in PAL}


def chips(*names):
    out = '<div class="chips"><span class="chl">Colors</span>'
    for n in names:
        hx = PALHEX[n]
        bd = "border:1px solid #CCCCCC;" if hx.upper() in ("#FFFFFF", "#F4F6F8") else ""
        out += f'<div class="chip"><i style="background:{hx};{bd}"></i><div><b>{n}</b><span>{hx}</span></div></div>'
    return out + "</div>"


NAVY = "#0A2340"  # display field for Special Logos with a white outline

# ================= LTJBSA =================
page(f"""
{head('Logos', 'LTJBSA Primary Logos', 'The LTJBSA logo, also called "The Lawrence L," is the default for anything from the league as a whole.')}
{chips('Lawrence Red', 'Charcoal', 'LTJBSA Grey', 'Lawrence White')}
<div class="hero" style="margin-top:.15in">{logo('lcity', h='4.6in')}</div>
""", toc="LTJBSA Primary Logos")

page(f"""
{head('Logos', 'LTJBSA Special Edition Logos', 'Special Edition logos need LTJBSA approval and are for a themed tournament or special event, one time only.')}
<div class="grid3" style="grid-template-columns:repeat(2,1fr);margin-top:.15in">
  {tile(logo('flag_ltjbsa', h='2.2in'), bg=NAVY, label='LTJBSA Flag', sub='The Lawrence L', h='2.6in', border=False)}
</div>
""", toc="LTJBSA Special Edition Logos")

# ================= LAWRENCE LITTLE LEAGUE =================
page(f"""
{head('Logos', 'Lawrence Little League Primary Logos', 'The main Lawrence Little League logo, for Little League program content.')}
{chips('Lawrence Red', 'Charcoal', 'Lawrence Black', 'Dugout Grey', 'Lawrence White')}
<div class="hero" style="margin-top:.15in">{logo('lll1952', h='4.6in')}</div>
""", toc="Lawrence Little League Primary Logos")

page(f"""
{head('Logos', 'Lawrence Little League Secondary Logos', 'The Est. 1952, wordmark, script, and Tee Ball versions of the Lawrence Little League logo.')}
{chips('Lawrence Red', 'Lawrence Black', 'Lawrence White')}
<h2>Est. 1952</h2>
<div class="grid3">
  {tile(logo('ll52_red', w='92%'), bg='#FFFFFF', label='Red', h='1.2in')}
  {tile(logo('ll52_black', w='92%'), bg='#FFFFFF', label='Black', h='1.2in')}
  {tile(logo('ll52_white', w='92%'), bg='#000000', label='White', h='1.2in', border=False)}
</div>
<h2>Wordmark</h2>
<div class="grid3">
  {tile(logo('ll_wm_rwr', w='92%'), bg='#FFFFFF', label='White and Red Outline', h='1.2in')}
  {tile(logo('ll_wm_black', w='92%'), bg='#FFFFFF', label='Red Outline', h='1.2in')}
  {tile(logo('ll_wm_red_w', w='92%'), bg='#000000', label='White Outline', h='1.2in', border=False)}
</div>
<h2>Script</h2>
<div class="grid3">
  {tile('<img src="logos/lllscript.png" style="width:100%;height:auto;max-height:none">', bg='#FF0000', label='Script', h='1.1in', border=False)}
  {tile('<img src="logos/script_thin.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='Script', h='1.1in')}
  {tile('<img src="logos/script_allstars.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='All-Stars Script', h='1.1in')}
</div>
<h2>Tee Ball</h2>
<div class="grid3">
  {tile(logo('teeball', h='1.0in'), bg='#FFFFFF', label='Tee Ball', h='1.15in')}
</div>
""", toc="Lawrence Little League Secondary Logos")

# ================= LL UNIFORMS =================
def uni(img, label, sub, h='1.75in'):
    return tile(f'<img src="uniforms/{img}.png">', bg='#FFFFFF', label=label, sub=sub, h=h)


page(f"""
{head('Logos', 'Lawrence Little League Uniforms', 'How the Lawrence wordmark is used on Little League uniforms. Each uniform is shown front and back.')}
<ul>
  <li><b>Colors:</b> uniforms are two colors, and they may be any colors.</li>
  <li><b>Sleeve patch:</b> every uniform has the Lawrence Little League Circle Patch on the left sleeve.</li>
  <li><b>Sponsor:</b> a sponsor name or logo may appear on the back and the right sleeve.</li>
</ul>
<div class="grid3" style="grid-template-columns:repeat(2,1fr);gap:.15in">
  {uni('uni_scarlet', 'Scarlet and White', '')}
  {uni('uni_green', 'Electric Green and Navy', '')}
  {uni('uni_royal', 'Royal and Vintage White', '')}
  {uni('uni_charcoal', 'Charcoal and Electric Blue', '')}
</div>
<div class="grid3" style="grid-template-columns:repeat(2,1fr);gap:.15in;margin-top:.1in;align-items:start">
  <div>
    <h2 style="margin-top:0">Lawrence City Connect</h2>
    {uni('uni_city', 'Lawrence City Connect', '')}
  </div>
  <div>
    <h2 style="margin-top:0">Placement and Size</h2>
    <table class="tbl sm">
      <tr><th>Element</th><th>Location</th><th>Height</th></tr>
      <tr><td>Lawrence Arc Wordmark</td><td>Upper front</td><td>3 in</td></tr>
      <tr><td>Front number</td><td>Lower right front</td><td>3 in</td></tr>
      <tr><td>Circle Patch</td><td>Left sleeve, mid</td><td>3 in</td></tr>
      <tr><td>Sponsor logo</td><td>Right sleeve, mid</td><td>3 in</td></tr>
      <tr><td>Sponsor name</td><td>Upper back</td><td>2 in</td></tr>
      <tr><td>Sponsor logo</td><td>Upper back</td><td>3 in</td></tr>
      <tr><td>Back number</td><td>Center back</td><td>8 in</td></tr>
    </table>
    <p class="note">Numbers and sponsor names are set in Alleson's Elite font.</p>
    <p class="note">Art file: LLL-UniformArcWordmark, one version per Alleson uniform color.</p>
  </div>
</div>
""", toc="Lawrence Little League Uniforms")

# ================= LL MARKS =================
page(f"""
{head('Logos', 'Using Little League Marks', 'Little League marks belong to Little League Baseball, Incorporated, and LTJBSA may use them only under its charter. This page summarizes the rules from Little League for designers.')}
<div class="two" style="align-items:center">
  <div class="hero" style="margin:0;padding:.25in">{logo('ll_official', w='3.0in')}</div>
  <div>
    <p>Little League is a federally chartered corporation. Under 36 U.S.C. 130506, it has the exclusive right to use, and to authorize others to use, the names "Little League" and "Little Leaguer," the official emblem, and its other trademarked logos and marks.</p>
    <p class="note">Official Little League program logo, shown unaltered.</p>
  </div>
</div>
<div class="two">
  <div>
    <h2>What Is Allowed</h2>
    <ul>
      <li>Use the marks for authorized Little League activities, and only while the league remains chartered.</li>
      <li>Use "Little League" as part of the local league name, such as Lawrence Little League.</li>
      <li>Never edit or alter a mark, and follow Little League's logo usage guidelines.</li>
      <li>Always capitalize the marks, and use them only for Little League activities.</li>
    </ul>
  </div>
  <div>
    <h2>What Is Not Allowed</h2>
    <ul>
      <li>Using the marks for any other activity or program, or in a combined name that covers unrelated programs.</li>
      <li>Placing the marks on the websites, flyers, ads, social posts, or press releases of other sports organizations, businesses, or commercial enterprises.</li>
      <li>Using the marks on any business product or service, or giving a third party the right to use them, even in return for a donation.</li>
      <li>Implying that Little League endorses a company or product.</li>
      <li>Using the marks as a generic term for all youth sports programs.</li>
    </ul>
  </div>
</div>
<h2>Sponsors and Fundraising</h2>
<ul>
  <li>Present sponsors as donors to the local league. Their business gain should not be the focus.</li>
  <li>Do not use the marks to raise funds for activities other than Little League activities.</li>
  <li>Using the marks to exploit the program, a league, a team, or a player for financial or other benefit can put a league's charter at risk.</li>
</ul>
<p class="note">Use by anyone who is not chartered by Little League, or in an unauthorized way, infringes Little League's trademark rights.</p>
""", toc="Using Little League Marks")

# ================= COMPETITIVE TRAVEL =================
page(f"""
{head('Logos', 'Competitive Travel Primary Logos', 'The main logos for Lawrence Storm, Lawrence Thunder, and Mercer Baseball Club. Each team logo is for that team&#8217;s content.')}
{chips('Lawrence Red', 'Lawrence Black', 'Dugout Grey', 'Lawrence White')}
<h2>Lawrence Storm</h2>
<div class="grid3">
  {tile(logo('storm_main', h='1.1in'), bg='#FFFFFF', label='Bolt', h='1.3in')}
  {tile(logo('storm_reverse', h='1.3in', extra='display:block;margin:0 auto;'), bg='#000000', label='Bolt', h='1.3in', border=False)}
  {tile(logo('storm_alt', h='1.1in'), bg='#FFFFFF', label='Bolt No Text', h='1.3in')}
</div>
<h2>Lawrence Thunder</h2>
<div class="grid3">
  {tile(logo('thunder_main_l', h='1.1in'), bg='#FFFFFF', label='Thunderman', h='1.3in')}
  {tile(logo('thunder_main', h='1.1in', extra='display:block;margin:0 auto;'), bg='#000000', label='Thunderman', h='1.3in', border=False)}
  {tile(logo('thunder_alt_l', h='1.1in'), bg='#FFFFFF', label='Thunderman No Text', h='1.3in')}
</div>
<h2>Mercer Baseball Club</h2>
<div class="grid3">
  {tile(logo('mbc_full', h='1.1in'), bg='#FFFFFF', label='Glove', h='1.3in')}
  {tile(logo('mbc_reverse', h='1.1in', extra='display:block;margin:0 auto;'), bg='#000000', label='Glove', h='1.3in', border=False)}
  {tile(logo('mbc_glove', h='1.1in'), bg='#FFFFFF', label='Glove No Text', h='1.3in')}
</div>
""", toc="Competitive Travel Primary Logos")

page(f"""
{head('Logos', 'Competitive Travel Secondary Logos', 'Script and wordmark versions of the team logos. Each team logo is for that team&#8217;s content.')}
{chips('Lawrence Red', 'Lawrence Black', 'Dugout Grey', 'Storm Pink', 'Lawrence White')}
<h2>Lawrence Storm</h2>
<div class="grid3">
  {tile(logo('storm_script_red', w='88%'), bg='#FFFFFF', label='Storm Script', h='1.2in')}
  {tile(logo('storm_script_black', w='88%'), bg='#FFFFFF', label='Storm Script', h='1.2in')}
  {tile(logo('storm_script_pink', w='88%'), bg='#FFFFFF', label='Storm Script', h='1.2in')}
</div>
<h2>Lawrence Thunder</h2>
<div class="grid3">
  {tile(logo('thunder_wm2', w='92%'), bg='#FFFFFF', label='Wordmark', h='1.2in')}
  {tile(logo('thunder_wm5_c', w='92%'), bg='#000000', border=False, label='Wordmark', h='1.2in')}
  {tile(logo('thunder_wm9_c', w='92%'), bg='#FF0000', border=False, label='Wordmark', h='1.2in')}
</div>
<h2>Mercer Baseball Club</h2>
<div class="grid3">
  {tile(logo('mbc_lg_r', w='92%'), bg='#FFFFFF', label='Letters and Glove', h='1.2in')}
  {tile(logo('mbc_lg_k', w='92%'), bg='#FFFFFF', label='Letters and Glove', h='1.2in')}
  {tile(logo('mbc_lg_w', w='92%'), bg='#000000', label='Letters and Glove', h='1.2in', border=False)}
</div>
""", toc="Competitive Travel Secondary Logos")

page(f"""
{head('Logos', 'Competitive Travel Special Edition Logos', 'Special Edition logos need LTJBSA approval and are for a themed tournament or special event, one time only.')}
<h2>Lawrence Storm</h2>
<div class="grid4">
  {tile(logo('storm_pink_main', w='88%'), bg='#FFFFFF', label='Storm Pink', h='1.1in')}
  {tile(logo('storm_pink_alt', w='80%'), bg='#FFFFFF', label='Storm Pink', sub='No text', h='1.1in')}
</div>
<h2>Lawrence Thunder</h2>
<div class="grid4">
  {tile(logo('flag_hat', w='90%'), bg=NAVY, label='Flag Hat', h='1.1in', border=False)}
  {tile(logo('beach_main', w='88%'), bg='#FFFFFF', label='Beach', h='1.1in')}
  {tile(logo('beach_script', w='92%'), bg='#FFFFFF', label='Beach Script', h='1.1in')}
</div>
<h2>Mercer Baseball Club</h2>
<div class="grid4">
  {tile(logo('flag_mbc', h='1.0in'), bg=NAVY, label='Flag', h='1.1in', border=False)}
  {tile(logo('wave_blue', h='1.0in'), bg=NAVY, label='Wave', h='1.1in', border=False)}
  {tile(logo('wave_pink', h='1.0in'), bg=NAVY, label='Wave', h='1.1in', border=False)}
</div>
""", toc="Competitive Travel Special Edition Logos")

# ================= TRAVEL UNIFORMS =================
page(f"""
{head('Logos', 'Competitive Travel Uniforms', 'How the team logos are used on competitive travel uniforms and caps. Each uniform is shown front and back.')}
<div class="grid3" style="grid-template-columns:repeat(2,1fr);gap:.15in">
  {uni('tu_storm', '', '', h='2.0in')}
  {uni('tu_thunder', '', '', h='2.0in')}
  {uni('tu_mbc', '', '', h='2.0in')}
  {uni('tu_beach', '', '', h='2.0in')}
</div>
<div class="grid3" style="grid-template-columns:repeat(2,1fr);gap:.15in;margin-top:.1in;align-items:start">
  <div>
    <h2 style="margin-top:0">Cap</h2>
    {uni('tu_hat', '', '', h='1.75in')}
  </div>
  <div>
    <h2 style="margin-top:0">Placement and Size</h2>
    <table class="tbl sm">
      <tr><th>Element</th><th>Location</th><th>Size</th></tr>
      <tr><td>Team logo</td><td>Upper front</td><td>6 in tall</td></tr>
      <tr><td>Front number</td><td>Lower left front</td><td>4 in tall</td></tr>
      <tr><td>Sleeve logos</td><td>Lower sleeves</td><td>3 in tall</td></tr>
      <tr><td>Player name</td><td>Upper back</td><td>2 in tall</td></tr>
      <tr><td>Back number</td><td>Center back</td><td>8 in tall</td></tr>
      <tr><td>Cap front logo</td><td>Front, 3D embroidery</td><td>2.36 x 2.36 in</td></tr>
      <tr><td>Cap back flag</td><td>Back, flat embroidery</td><td>1.41 x 0.89 in</td></tr>
    </table>
  </div>
</div>
""", toc="Competitive Travel Uniforms")

# ================= SNACK SHACK =================
page(f"""
{head('Logos', 'Snack Shack Primary Logos', 'The Circle Logo is the main Snack Shack logo. The World-Famous square logo and the Script logo are also approved.')}
{chips('Lawrence Red', 'Charcoal', 'Lawrence Black', 'Lawrence White')}
<h2>Circle Logo</h2>
<div class="grid3" style="grid-template-columns:2fr 1fr;gap:.15in">
  {tile(logo('ss_circle', h='2.7in'), h='2.85in')}
  {tile(logo('ss_circle_outline', h='1.9in'), h='2.85in')}
</div>
<h2>World-Famous</h2>
<div class="grid4">
  {tile(logo('ss_wf_or', h='1.45in'), h='1.62in')}
  {tile(logo('ss_wf_kr', h='1.45in'), h='1.62in')}
  {tile(logo('ss_wf_ok', h='1.45in'), h='1.62in')}
  {tile(logo('ss_wf_kk', h='1.45in'), h='1.62in')}
</div>
<h2>Script</h2>
<div class="grid3" style="grid-template-columns:repeat(2,1fr);gap:.15in">
  {tile(logo('ss_script_red', h='1.55in'), h='1.7in')}
  {tile(logo('ss_script_ice', h='1.55in'), h='1.7in')}
</div>
""", toc="Snack Shack Primary Logos")

def art(name, w, h):
    return f'<img src="logos/{name}.png" style="width:{w};height:{h};display:block">'

page(f"""
{head('Logos', 'Snack Shack Secondary Logos', 'The Store Front sign, the Retro Logo, and the "Got It" artwork for promoting Snack Shack ordering.')}
<div class="grid4" style="gap:.14in;grid-template-columns:repeat(4,minmax(0,1fr))"><h2 style="grid-column:1 / span 2">Swoosh</h2><h2 style="grid-column:3 / span 2">Home Plate</h2></div>
<div class="grid4" style="gap:.14in;grid-template-columns:repeat(4,minmax(0,1fr))">{art('ss_swoosh_navy','100%','auto')}{art('ss_swoosh','100%','auto')}{art('ss_plate_ice','100%','auto')}{art('ss_plate_yellow','100%','auto')}</div>
<h2 style="margin-top:.3in">Store Front Sign</h2>
{tile(logo('ss_storefront', w='96%'), h='1.7in')}
<h2 style="margin-top:.3in">Retro Logo</h2>
{tile(logo('ss_retro', h='2.8in'), h='3.0in')}
""", toc="Snack Shack Secondary Logos")



# Pantone (coated) matches, approved by Paul on November 29, 2026.
PMS = {
    "#FF0000": "Warm Red C", "#FFFFFF": "No ink", "#000000": "Black 6 C",
    "#333333": "Black 7 C", "#CCCCCC": "Cool Gray 3 C", "#B2B3B2": "Cool Gray 5 C",
    "#F4F6F8": "None (print white)", "#66CCFF": "297 C", "#898293": "7653 C",
    "#EAE71C": "395 C", "#2B3073": "288 C", "#2F4A53": "7477 C", "#FF1493": "212 C",
}


def sw(name, hx, grp):
    r, g, b = rgb(hx)
    ic = ink(hx)
    bd = "border:1px solid #CCCCCC;" if hx.upper() in ("#FFFFFF",) else ""
    cm = f'<span style="display:block">CMYK {cmyk(hx)}</span><span style="display:block">Pantone {PMS[hx.upper()]}</span>'
    return f"""<div class="sw"><div class="swc" style="background:{hx};color:{ic};{bd}"><span>{name}</span></div>
    <div class="swt"><b>{hx}</b><span>RGB {r}, {g}, {b}</span>{cm}</div></div>"""


# ================= PAGE 7: PLACEMENT / SIZE / CLEAR SPACE =================
page(f"""
{head('Logos', 'Placement, Size, and Clear Space', 'Digital sizes are in pixels and shown at actual size on screen. Print sizes are in inches.')}
<div class="two">
  <div>
    <h2>Clear Space</h2>
    <div style="display:flex;gap:.15in;align-items:flex-start">
      <div>
        <p>Keep clear space on every side equal to at least 20% of the logo&#8217;s width. Never less than 16 px on screen or 0.125 in in print.</p>
        <p class="note">Shown at 90 px wide with 18 px (20%) of clear space (dashed). A 2 ft banner logo needs about 4.8 in.</p>
      </div>
      <div class="csdemo" style="padding:0;flex:none"><div class="csbox"><img src="logos/lcity.png" style="width:90px;display:block"></div></div>
    </div>
    <h2>Size</h2>
    <ul>
      <li><b>Email headers:</b> the LTJBSA logo is 140 px wide on every email.</li>
      <li><b>Digital minimum:</b> never under 80 px wide, so the Little League ring text stays legible.</li>
      <li><b>Scaling:</b> set the width and let the height scale automatically.</li>
    </ul>
    <h2>Logo Files</h2>
    <ul>
      <li>Use only the logos shown in this guide. A logo that is not in this guide is not used.</li>
      <li>Never recolor, rotate, crop, stretch, add shadows to, or change the opacity of any logo.</li>
    </ul>
    <h2>Embroidery and One-Color Printing</h2>
    <ul>
      <li>The Lawrence L, the Little League Circle Patch, and the travel No Text logos may be used for embroidery or one-color printing.</li>
      <li>For one-color printing, these three may be a solid single color in one brand color. This is the only exception to never recolor.</li>
    </ul>
  </div>
  <div>
    <h2>Minimum Print Width</h2>
    <table class="tbl sm" style="white-space:nowrap">
      <tr><th>Logo</th><th>Print</th><th>Embroidery</th></tr>
      <tr><td>Travel no-text logos</td><td>0.5 in</td><td>2 in</td></tr>
      <tr><td>The Lawrence L</td><td>0.75 in</td><td>2 in</td></tr>
      <tr><td>Little League main</td><td>1 in</td><td>2.5 in</td></tr>
      <tr><td>Travel main logos</td><td>1 in</td><td>2 in</td></tr>
      <tr><td>Snack Shack Circle, Square</td><td>1 in</td><td>2 in</td></tr>
      <tr><td>Tee Ball</td><td>1 in</td><td>2.5 in</td></tr>
      <tr><td>Little League Est. 1952</td><td>1.25 in</td><td>2.5 in</td></tr>
      <tr><td>Storm Script, Thunder Wordmark,<br>MBC Letters and Glove</td><td>1.25 in</td><td>2 in</td></tr>
    </table>
    <h2>Which Logo to Use</h2>
    <table class="tbl sm">
      <tr><th>Content</th><th>Logo</th></tr>
      <tr><td>The league as a whole; every email header</td><td style="white-space:nowrap">LTJBSA</td></tr>
      <tr><td>Little League program content</td><td style="white-space:nowrap">Lawrence Little League</td></tr>
      <tr><td>Storm team content</td><td style="white-space:nowrap">Lawrence Storm</td></tr>
      <tr><td>Thunder team content</td><td style="white-space:nowrap">Lawrence Thunder</td></tr>
      <tr><td>Mercer Baseball Club content</td><td style="white-space:nowrap">Mercer Baseball Club</td></tr>
      <tr><td>Tee Ball program content</td><td style="white-space:nowrap">Tee Ball</td></tr>
      <tr><td>Snack Shack content</td><td style="white-space:nowrap">Snack Shack</td></tr>
      <tr><td>A themed tournament or special event, with LTJBSA approval</td><td style="white-space:nowrap">Special Edition</td></tr>
    </table>
  </div>
</div>
""", toc="Placement, Size, and Clear Space")

# ================= PAGE 8: MISUSE =================
def dont(inner, label, bg="#FFFFFF", border=True):
    b = "border:1px solid #CCCCCC;" if border else ""
    return f'<div class="tilewrap"><div class="tile dont" style="background:{bg};height:1.75in;{b}overflow:hidden">{inner}<div class="x">&#10005;</div></div><div class="cap"><b>{label}</b></div></div>'


def M(img, extra="", h="1.3in"):
    return f'<img src="logos/{img}.png" style="height:{h};{extra}">'
page(f"""
{head('Logos', 'Logo Misuse', 'Never alter a logo. These examples use the LTJBSA, Lawrence Little League, Lawrence Storm, and Snack Shack logos, and the same rules apply to every logo in this guide.')}
<div class="grid4">
  {dont(M('lll1952', 'width:1.9in;height:1.0in'), "Don't stretch or squash")}
  {dont(M('storm_main', 'filter:hue-rotate(200deg)'), "Don't recolor")}
  {dont(M('ss_wf_kr', 'transform:rotate(-22deg)', h='1.2in'), "Don't rotate")}
  {dont(M('storm_main', 'filter:drop-shadow(7px 7px 5px rgba(0,0,0,.65))'), "Don't add shadows or effects")}
</div>
<div class="grid4" style="margin-top:.15in">
  {dont(M('lll1952', 'opacity:.3'), "Don't change opacity")}
  {dont('<img src="logos/lcity.png" style="height:2.1in;margin:-.35in 0 0 -.55in">', "Don't crop")}
  {dont(M('lcity', 'filter:drop-shadow(3px 0 0 #66CCFF) drop-shadow(-3px 0 0 #66CCFF) drop-shadow(0 3px 0 #66CCFF) drop-shadow(0 -3px 0 #66CCFF)'), "Don't add an outline")}
  {dont('<img src="logos/lll1952.png" style="height:1.15in;max-width:60%"><img src="logos/storm_alt.png" style="height:.5in;max-width:30%;margin-left:.08in">', "Don't mix logo sizes")}
</div>
<h2>Logos Together</h2>
<p>Any LTJBSA logo may appear with any other LTJBSA logo. Sponsor logos never appear with them, except on uniforms. Logos shown together must be the same size.</p>
<div class="together">
  <div class="tg"><img src="logos/lcity.png" style="height:.5in"></div>
  <div class="tg"><img src="logos/lll1952.png" style="height:.5in"></div>
  <div class="tg"><img src="logos/storm_main.png" style="height:.5in"></div>
  <div class="tg"><img src="logos/thunder_main_l.png" style="height:.5in"></div>
</div>
<p class="note">Four logos at the same size.</p>
<h2>Quick Checks Before You Export</h2>
<ul>
  <li>Is the logo one of the approved files, unmodified?</li>
  <li>Is the clear space at least 20% of the logo&#8217;s width (16 px minimum), and is the logo at least 80 px wide?</li>
  <li>If it appears with other logos, are they all the same size?</li>
</ul>
""", toc="Logo Misuse")

# ================= CONTENT STANDARDS =================
page(f"""
{head('Brand', 'Content Standards for Our Marks', 'Our logos stand for a welcoming community of kids and families. Anything shown with them has to fit that.')}
<h2>Never Shown With Our Marks</h2>
<ul class="big">
  <li>References to alcohol</li>
  <li>References to tobacco</li>
  <li>Politics</li>
  <li>Anything intended for adults only</li>
</ul>
<h2>Everyone Is Welcome</h2>
<p class="callout">We celebrate everyone, regardless of their background or beliefs. We do not display any message that, in our judgment, could be considered discriminatory.</p>
<h2>What This Means for Designers</h2>
<ul>
  <li>This applies to any piece that carries an LTJBSA, Lawrence Little League, Lawrence Storm, Lawrence Thunder, Mercer Baseball Club, or Snack Shack logo.</li>
  <li>If you are unsure whether a message or image fits, ask before using it with a logo.</li>
</ul>
""", toc="Content Standards for Our Marks")

# ================= PHOTOGRAPHY =================
page(f"""
{head('Brand', 'Photography', 'Photos should always show our mission of try, learn, grow.')}
<div class="two">
  <div>
    <h2 style="margin-top:.1in">Show the Team</h2>
    <ul>
      <li>Always show groups of kids, not just one.</li>
      <li>We play a team sport, so show the team. If one player is highlighted, show others alongside in the background.</li>
      <li>Show coaches as teachers and mentors, not as imposing authority figures.</li>
    </ul>
    <h2>Photos</h2>
    <ul>
      <li>Use wide-angle photos or short clips that show the action and keep players anonymous.</li>
    </ul>
  </div>
  <div>
    <h2 style="margin-top:.1in">Never Show</h2>
    <ul>
      <li>A close-up photo of any single player.</li>
      <li>A player&#8217;s full name.</li>
      <li>The back of a jersey showing a name.</li>
      <li>Any graphic that lets someone match a name to a jersey number.</li>
    </ul>
  </div>
</div>
<h2>Examples</h2>
<div class="photos">
  <img src="photos/p3.jpg" alt=""><img src="photos/p2.jpg" alt=""><img src="photos/p6.jpg" alt="">
  <img src="photos/p4.jpg" alt=""><img src="photos/p1.jpg" alt=""><img src="photos/p5.jpg" alt="">
</div>
""", toc="Photography")

# ================= SOCIAL MEDIA GRAPHICS =================
page(f"""
{head('Brand', 'Social Media Graphics', 'These rules come from the Competitive Travel Program guidelines. They apply to graphics, photos, and captions for team social media accounts.')}
<div class="two">
  <div>
    <h2 style="margin-top:.1in">Every Post</h2>
    <ul>
      <li>Use the hashtag <b>#playball08648</b>.</li>
      <li>Tag <b>@ltjbsa</b> and <b>@LawrenceCompetitiveTravel</b>.</li>
    </ul>
    <h2>Account Handles</h2>
    <ul>
      <li>Use a graduation year, such as Thunder2030, because it stays stable.</li>
      <li>Avoid an age group, such as Storm11U.</li>
    </ul>
    <h2>Look and Feel</h2>
    <ul>
      <li>Use high-quality photos and videos.</li>
      <li>Keep the visual tone consistent across posts, built on the team colors and good lighting.</li>
    </ul>
  </div>
  <div>
    <h2 style="margin-top:.1in">Never Show</h2>
    <ul>
      <li>Schedules, game times, or locations of events.</li>
    </ul>
    <h2>Words</h2>
    <ul>
      <li>Celebrate team effort and sportsmanship over individual results.</li>
      <li>Show respect for opponents. Never use words like dominated, destroyed, or obliterated.</li>
    </ul>
  </div>
</div>
""", toc="Social Media Graphics")

# ================= PAGE 9: BRAND COLORS =================
def group(title, g, cols=5):
    return f'<h2>{title}</h2><div class="swgrid" style="grid-template-columns:repeat({cols},1fr)">' + "".join(sw(n, h, gg) for n, h, gg in PAL if gg == g) + "</div>"


page(f"""
{head('Color', 'Brand Colors', 'The LTJBSA palette. Lawrence Red, White, and Black carry the brand, and the neutrals and accents support them.')}
{group('Core', 'Core')}
{group('Neutrals', 'Neutral', 4)}
{group('Accents', 'Accent', 6)}
<p class="note">CMYK values for Lawrence Red, Lawrence Black, Dugout Grey, and LTJBSA Grey come from our source files; the rest are standard conversions. Lawrence Red shifts in CMYK and sublimation, so print spot colors with the Pantone match where you can, and always get a proof before a large print run.</p>
""", toc="Brand Colors")

# ================= PAGE 10: CONTRAST =================
rows = ""
for n, hx, g in PAL:
    rw, rb = ratio(hx, "#FFFFFF"), ratio(hx, "#000000")
    cell = lambda r, c: f'<td><b>{r:.2f}:1</b><br><span class="g {"ok" if r>=4.5 else ("lg" if r>=3 else "no")}">{grade(r)}</span></td>'
    rows += f"""<tr><td><span class="dot" style="background:{hx}"></span> {n}<br><span class="mut">{hx}</span></td>
    <td><div class="pv" style="background:{hx};color:#FFFFFF">Aa Play Ball</div></td>{cell(rw,0)}
    <td><div class="pv" style="background:{hx};color:#000000">Aa Play Ball</div></td>{cell(rb,0)}</tr>"""
page(f"""
{head('Color', 'Color Contrast', 'Use this table to pick readable text on each palette color. Ratios follow WCAG 2.1, and body text needs 4.5:1 or better.')}
<table class="tbl ct">
<tr><th>Background</th><th colspan="2">White Text</th><th colspan="2">Black Text</th></tr>
{rows}
</table>
<p class="note" style="margin-top:.12in">Lawrence Red #FF0000 measures 4.00:1 against white, so it is a mark color (rules, stripes, edges, dividers), not a text color on white. For red text or red button fills on white, use the web and email red #CC0000 on the Web and Email Color System page.</p>
""", toc="Color Contrast")

# ================= PAGE 11: DIGITAL COLOR SYSTEM =================
def trow(t):
    _, n, hx, use = t
    bd = "border:1px solid #CCCCCC;" if hx.upper() in ("#FFFFFF", "#F4F6F8", "#EDEDED", "#FFF1F1", "#EAF7FF", "#ECFDF5", "#FDFDED", "#EEEEF4", "#FFD1D1", "#B8E5FF") else ""
    return f'<tr><td class="tk"><span class="dot" style="background:{hx};{bd}"></span> {n}</td><td class="hx">{hx}</td><td>{use}</td></tr>'


def trows():
    out, last = "", None
    for t in TOK:
        if t[0] != last:
            last = t[0]
            out += f'<tr class="tkg"><td colspan="3">{last}</td></tr>'
        out += trow(t)
    return out


half = 13
page(f"""
{head('Color', 'Web and Email Color System', 'Web pages and emails use exactly these 24 values, grouped like the brand palette. Each token is a brand color or a lighter or darker version of one. --green is the one web-only color, kept so a complete status still reads as green. Green, yellow, and navy are for status, data, and alert components only.')}
<table class="tbl tk2">
<tr><th>Token</th><th>Hex</th><th>Used For</th></tr>
{trows()}
</table>
""", toc="Web and Email Color System")

# ================= FONTS =================
page(f"""
{head('Fonts', 'Fonts', 'Headlines, body text, and logo lettering each have an assigned font. The logo fonts are on the next page.')}
<div class="fontcard">
  <div class="fl">Headlines</div>
  <div class="fn" style="font-family:'League Spartan';font-weight:800">League Spartan</div>
  <div class="fs" style="font-family:'League Spartan';font-weight:700">Registration Is Open</div>
  <div class="fg" style="font-family:'League Spartan'">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789</div>
  <div class="fd">Futura is also approved for headlines.</div>
</div>
<div class="fontcard">
  <div class="fl">Body Text</div>
  <div class="fn" style="font-family:'Lato';font-weight:900">Lato</div>
  <div class="fs" style="font-family:'Lato';font-weight:700">Opening Day is Saturday, March 14.</div>
  <div class="fg" style="font-family:'Lato'">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789</div>
  <div class="fd">Lato is the font for body text.</div>
</div>
<h2>Web and Email</h2>
<p>Web pages and emails built from the design system use Arial, in these sizes.</p>
<table class="tbl sm">
  <tr><th>Style</th><th>Size</th><th>Weight / Line Height</th></tr>
  <tr><td>Heading 1</td><td>28 px</td><td>800 / 1.2</td></tr>
  <tr><td>Heading 2</td><td>26 px</td><td>800 / 1.2</td></tr>
  <tr><td>Heading 3</td><td>22 px</td><td>800 / 1.2</td></tr>
  <tr><td>Intro paragraph</td><td>18 px</td><td>1.5 line height</td></tr>
  <tr><td>Body</td><td>16 px</td><td>1.6 line height</td></tr>
  <tr><td>Small text</td><td>14 px</td><td>Meta lines and captions</td></tr>
  <tr><td>Pill</td><td>12 px</td><td>800</td></tr>
</table>
""", toc="Fonts")


def lf(label, name, style, specimen, desc):
    """A compact logo-font card."""
    return f"""<div class="fontcard lfc">
  <div class="fl">{label}</div>
  <div class="fn" style="{style}">{name}</div>
  <div class="fs" style="{style}">{specimen}</div>
  <div class="fd">{desc}</div>
</div>"""


AZ = "ABCDEFGHIJKLM 12345"
page(f"""
{head('Fonts', 'Logo Fonts', 'The fonts used for the lettering in each logo, grouped by brand.')}
<style>.tight2 ~ h2{{margin:.11in 0 .05in}}</style><span class="tight2"></span>
<h2>LTJBSA</h2>
<div class="lfgrid">
  {lf('The Lawrence L', 'Chomsky Regular', "font-family:'Chomsky'", 'L', 'The L in the LTJBSA logo is based on Chomsky Regular.')}
  {lf('Ribbon Lettering', 'Arial', "font-family:'Arial Specimen'", AZ, 'The LAWRENCE lettering on the ribbon.')}
</div>
<h2>Lawrence Little League</h2>
<div class="lfgrid">
  {lf('Circle Patch, Est. 1952, and Wordmark', 'Boucherie Block Bold', "font-family:'Boucherie Block Bold'", AZ, 'The lettering in the Circle Patch, the Est. 1952 logos, and the LAWRENCE wordmark.')}
  {lf('Lawrence Script', 'Brush Script Opti Regular', "font-family:'Brush Script Opti'", 'Lawrence Little League', 'The Lawrence lettering in the script logos.')}
  {lf('All-Stars Lettering', 'Arial Bold Italic', "font-family:'Arial Specimen';font-weight:700;font-style:italic", AZ, 'The ALL-STARS lettering in the All-Stars script logo.')}
</div>
<h2>Competitive Travel</h2>
<div class="lfgrid">
  {lf('Storm: LAWRENCE', 'Open Sans ExtraBold', "font-family:'Open Sans ExtraBold'", AZ, 'The word STORM in the logo is custom art and not a font.')}
  {lf('Thunder: THUNDER', 'Boucherie Block Bold Italic', "font-family:'Boucherie Block';letter-spacing:-.025em", AZ, 'Tracking -25. No stroke.')}
  {lf('Thunder: LAWRENCE', 'Franklin Gothic Heavy Italic', "font-family:'Franklin Gothic Heavy Italic';letter-spacing:.1em", AZ, 'Tracking +100. Stroke 1 pt.')}
  {lf('MBC: MERCER', 'Boucherie Block Regular', "font-family:'Boucherie Block Regular'", AZ, 'Not italic.')}
  {lf('MBC: BASEBALL CLUB', 'League Gothic Regular', "font-family:'League Gothic';letter-spacing:.115em", AZ, 'Tracking +115.')}
</div>
<style>.ssf .fn.plain{{font-family:Lato!important;font-weight:700}}.ssf .lfc{{padding:.06in .07in!important}}.ssf .fn{{font-size:9pt!important;white-space:nowrap}}</style>
<h2>Snack Shack</h2>
<div class="lfgrid ssf" style="grid-template-columns:repeat(5,minmax(0,1fr));gap:.07in">
  {lf('Circle Logo ring', 'Bahnschrift', "font-family:'Bahnschrift Logo'", 'PARK 08648', 'The curved lettering only.').replace('class="fn"', 'class="fn plain"')}
  {lf('World-Famous', 'Cubano Regular', "font-family:'Cubano'", 'ABCDE 123', 'SNACK SHACK in the Circle and World-Famous logos and the Store Front Sign.')}
  {lf('Script', 'Yellowtail', "font-family:'Yellowtail'", 'ABCDE 123', 'The Script and Retro logos, and Snack Shack&#8217;s in Got It.')}
  {lf('Retro tagline', 'League Gothic Regular', "font-family:'League Gothic'", 'ABCDE 123', 'THE WORLD FAMOUS in the Retro Logo.')}
  {lf('Got It: headline', 'Alfa Slab One', "font-family:'Alfa Slab One'", 'ABCDE 123', 'GOT IT.')}
</div>
""", toc="Logo Fonts")

# ================= SOFTBALL BEFORE BASEBALL =================
page(f"""
{head('Brand', 'Softball Before Baseball', 'Whenever something covers both sports, softball comes first and baseball comes second.')}
<div class="pairlogos"><img src="logos/sb_softball.png" alt=""><img src="logos/sb_baseball.png" alt=""></div>
<p class="cap" style="text-align:center;font-size:10pt"><b>Softball first, baseball second</b><span>Shown at the same size.</span></p>
<h2>How to Apply It</h2>
<ul>
  <li>Use the softball emoji 🥎 first and the baseball emoji ⚾ second when a heading covers both sports.</li>
  <li>Name softball before baseball in headings and labels that cover both.</li>
</ul>
<h2>The One Exception</h2>
<p>The association's legal name keeps its own order, exactly as written:</p>
<p class="callout"><b>Lawrence Township Junior Baseball Softball Association</b></p>
""", toc="Softball Before Baseball")

# ================= EMOJI REFERENCE =================
page(f"""
{head('Brand', 'Emoji Reference', 'Emoji are chosen for what they mean to the league. Use only the emoji on this list, and use each one for its listed meaning.')}
<div class="two" style="gap:.3in;margin-bottom:.05in">
  <div>
    <h2 style="margin-top:.08in">Web Pages</h2>
    <ul class="tight">
      <li>Emoji are allowed in headings and body copy, from this list.</li>
      <li>A card heading takes one emoji, followed by a single space before the title. The exception is the pair 🥎 ⚾ (softball first, baseball second) where a heading covers both sports.</li>
      <li>Status cards carry ⚠️ as their anchor.</li>
    </ul>
  </div>
  <div>
    <h2 style="margin-top:.08in">Emails</h2>
    <ul class="tight">
      <li>No emoji in headings.</li>
      <li>Emoji from this list are allowed in body text. Pair each status emoji with a status word, so the meaning survives if the emoji does not display.</li>
      <li>An emoji that is not on this list is not used.</li>
    </ul>
  </div>
</div>
<div class="two" style="gap:.3in">
  <div><table class="em"><tr class="cat"><td colspan="2">Programs</td></tr><tr><td class="g1">🥎</td><td>Softball program. Not a generic sport anchor.</td></tr><tr><td class="g1">⚾</td><td>Baseball program. Not a generic sport anchor.</td></tr><tr><td class="g1">⚡</td><td>Tee Ball program. Never 'energy', 'fast' or 'power'.</td></tr><tr class="cat"><td colspan="2">Callouts</td></tr><tr><td class="g1">🔴</td><td>Status: Not complete (checklists only). Otherwise a callout.</td></tr><tr><td class="g1">🔵</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟢</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟡</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟣</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">⚪</td><td>Status: Not applicable (checklists only). Otherwise a callout.</td></tr><tr class="cat"><td colspan="2">Status</td></tr><tr><td class="g1">✅</td><td>Status: Complete (checklists).</td></tr><tr><td class="g1">❌</td><td>Not permitted, or cancelled.</td></tr><tr><td class="g1">⚠️</td><td>Alert. The required Status Card anchor on web pages.</td></tr><tr class="cat"><td colspan="2">Documents</td></tr><tr><td class="g1">📄</td><td>A document.</td></tr><tr><td class="g1">📋</td><td>A form or checklist.</td></tr><tr><td class="g1">📝</td><td>Registration or sign-up.</td></tr><tr><td class="g1">📑</td><td>A multi-document archive.</td></tr></table></div>
  <div><table class="em"><tr class="cat"><td colspan="2">Payment</td></tr><tr><td class="g1">💳</td><td>Online payment.</td></tr><tr><td class="g1">💵</td><td>Cash, or a fee amount.</td></tr><tr><td class="g1">🧾</td><td>Receipt or invoice.</td></tr><tr class="cat"><td colspan="2">Volunteers</td></tr><tr><td class="g1">🧢</td><td>Volunteer or coach.</td></tr><tr><td class="g1">🧤</td><td>Equipment. Winter gloves: Unicode has no baseball glove.</td></tr><tr><td class="g1">🤝</td><td>Sponsor or partnership.</td></tr><tr class="cat"><td colspan="2">Snack Shack</td></tr><tr><td class="g1">🌭</td><td>Snack Shack food.</td></tr><tr><td class="g1">🍿</td><td>Snack Shack snacks.</td></tr><tr><td class="g1">🥤</td><td>Snack Shack drinks.</td></tr><tr><td class="g1">🍦</td><td>Snack Shack treats.</td></tr><tr class="cat"><td colspan="2">Places and dates</td></tr><tr><td class="g1">📍</td><td>A specific field or address.</td></tr><tr><td class="g1">🗺️</td><td>Directions or division finder.</td></tr><tr><td class="g1">📅</td><td>A date or schedule.</td></tr><tr><td class="g1">🏟️</td><td>A field or complex.</td></tr><tr><td class="g1">⛳</td><td>An outdoor venue that is not a diamond.</td></tr><tr class="cat"><td colspan="2">Contact</td></tr><tr><td class="g1">📧</td><td>Email contact.</td></tr><tr><td class="g1">📢</td><td>Announcement.</td></tr><tr><td class="g1">🔗</td><td>External link.</td></tr></table></div>
</div>
""", toc="Emoji Reference")


# ================= RENDER =================
CSS = """
@font-face{font-family:'League Spartan';font-weight:400;src:url(../../fonts/league-spartan-latin-400-normal.woff2)}
@font-face{font-family:'League Spartan';font-weight:700;src:url(../../fonts/league-spartan-latin-700-normal.woff2)}
@font-face{font-family:'League Spartan';font-weight:800;src:url(../../fonts/league-spartan-latin-800-normal.woff2)}
@font-face{font-family:'Boucherie Block';src:url(../../fonts/licensed/BoucherieBlock-BoldItalic.otf)}
@font-face{font-family:'Franklin Gothic Heavy';src:url(../../fonts/licensed/FRAHV.TTF)}
@font-face{font-family:'Franklin Gothic Heavy Italic';src:url(../../fonts/licensed/FranklinGothicHeavy-Italic.ttf)}
@font-face{font-family:'Boucherie Block Bold';src:url(../../fonts/licensed/BoucherieBlock-Bold.otf)}
@font-face{font-family:'Open Sans ExtraBold';src:url(../../fonts/open-sans-latin-800-normal.woff2)}
@font-face{font-family:'Boucherie Block Regular';src:url(../../fonts/licensed/BoucherieBlock-Regular.otf)}
@font-face{font-family:'League Gothic';src:url(../../fonts/league-gothic-latin-400-normal.woff2)}
@font-face{font-family:'Brush Script Opti';src:url(../../fonts/licensed/BrushScriptOpti-Regular.otf)}
@font-face{font-family:'Cubano';src:url(../../fonts/licensed/Cubano-Regular.otf)}
@font-face{font-family:'Yellowtail';src:url(../../fonts/yellowtail-latin-400-normal.woff2)}
@font-face{font-family:'Alfa Slab One';src:url(../../fonts/alfa-slab-one-latin-400-normal.woff2)}
@font-face{font-family:'Bahnschrift Logo';src:local('Bahnschrift'),url(../../fonts/licensed/Bahnschrift.ttf)}
@font-face{font-family:'Chomsky';src:url(../../fonts/Chomsky-Regular.otf)}
@font-face{font-family:'Arial Specimen';src:url(../../fonts/LiberationSans-Regular.ttf)}
@font-face{font-family:'Arial Specimen';font-weight:700;font-style:italic;src:url(../../fonts/LiberationSans-BoldItalic.ttf)}
@font-face{font-family:'Lato';font-weight:400;src:url(../../fonts/lato-latin-400-normal.woff2)}
@font-face{font-family:'Lato';font-weight:700;src:url(../../fonts/lato-latin-700-normal.woff2)}
@font-face{font-family:'Lato';font-weight:900;src:url(../../fonts/lato-latin-900-normal.woff2)}
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:'Lato',Arial,sans-serif;color:#333333;font-size:10.5pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:8.5in;height:11in;position:relative;overflow:hidden;page-break-after:always;padding:.6in .7in .75in .7in;background:#fff}
.page:last-child{page-break-after:auto}
.pf{position:absolute;left:.7in;right:.7in;bottom:.35in;display:flex;justify-content:space-between;font-size:8pt;color:#5C5C5C;border-top:1px solid #CCCCCC;padding-top:.08in}
.kick{font-family:'League Spartan';font-weight:700;font-size:10pt;color:#CC0000;letter-spacing:.02em;margin-bottom:.04in}
h1{font-family:'League Spartan';font-weight:800;font-size:27pt;line-height:1.1;color:#000000;border-bottom:3px solid #FF0000;padding-bottom:.08in;margin-bottom:.12in}
h2{font-family:'League Spartan';font-weight:800;font-size:14pt;color:#000000;margin:.18in 0 .07in}
.intro{font-size:11pt;color:#333333;margin-bottom:.1in}
p{margin-bottom:.07in}
ul{padding-left:.2in;margin-bottom:.05in}
li{margin-bottom:.04in}
ul.tight li{margin-bottom:.02in}
.note{font-size:8.5pt;color:#5C5C5C}
.callout{border-left:4px solid #FF0000;background:#F4F6F8;padding:.1in .14in;font-size:11pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:.35in}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:.18in}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:.16in}
.grid5{display:grid;grid-template-columns:repeat(5,1fr);gap:.12in}
.chips{display:flex;align-items:center;gap:.16in;margin:.1in 0 .02in;padding:.07in .12in;background:#F4F6F8;border-radius:6px}
.chl{font-family:'League Spartan';font-weight:700;font-size:8.5pt;color:#CC0000;margin-right:.04in}
.chip{display:flex;align-items:center;gap:.06in;font-size:8pt;line-height:1.15}
.chip i{display:block;width:.3in;height:.3in;border-radius:4px;flex:none}
.chip b{display:block;color:#000000;font-size:8.5pt;white-space:nowrap}
.chip span{display:block;font-family:Consolas,monospace;color:#5C5C5C;font-size:7.5pt}
.lfgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.1in .12in}
.lfc{margin-bottom:0;padding:.06in .13in}
.lfc .fn{font-size:12pt;line-height:1.2}
.lfc .fs{font-size:10.5pt;white-space:nowrap;overflow:hidden;text-overflow:clip}
.lfc .fd{font-size:8.5pt}
.tile{display:flex;align-items:center;justify-content:center;border-radius:6px;position:relative;overflow:hidden}
.tile img{max-width:96%;max-height:96%;object-fit:contain}
.cap{font-size:8.5pt;line-height:1.25;margin-top:.05in}
.cap b{display:block;color:#000000;font-size:9pt}
.cap span{color:#5C5C5C}
.hero{display:flex;justify-content:center;align-items:center;padding:.2in;background:#fff;border:1px solid #CCCCCC;border-radius:6px;margin:.12in 0}
.tbl{width:100%;border-collapse:collapse;font-size:9.5pt}
.tbl th{background:#000000;color:#fff;text-align:left;padding:.06in .1in;font-weight:700}
.tbl td{padding:.06in .1in;border-bottom:1px solid #CCCCCC;vertical-align:middle}
.tbl.sm td,.tbl.sm th{padding:.035in .1in}
.tbl.tk2{font-size:8.2pt}
.tbl.tk2 td{padding:.034in .08in;vertical-align:top}
.tk{white-space:nowrap;font-weight:700;color:#000000}
.tkg td{font-family:'League Spartan';font-weight:700;color:#CC0000;padding-top:.08in;border-bottom:1px solid #CCCCCC}
.hx{font-family:Consolas,monospace;white-space:nowrap}
.dot{display:inline-block;width:.15in;height:.15in;border-radius:50%;vertical-align:-2px;margin-right:.04in}
.mut{color:#5C5C5C;font-size:8.5pt}
.csdemo{padding:.15in 0}
.csbox{display:inline-block;border:1px dashed #CC0000;padding:18px;background:#F4F6F8}
.swgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:.14in}
.swc{height:1.05in;border-radius:6px;padding:.08in;font-weight:700;font-size:9pt;display:flex;align-items:flex-end}
.swt{margin-top:.05in;font-size:8.5pt;line-height:1.25}
.swt b{display:block;font-family:Consolas,monospace;font-size:9.5pt;color:#000000}
.swt span{color:#5C5C5C}
.ct td{font-size:9pt;padding:.045in .1in}
.pv{padding:.05in .1in;border-radius:4px;font-weight:700;font-size:10pt;border:1px solid #CCCCCC}
.g{font-size:8pt;font-weight:700}
.g.ok{color:#2F4A53}.g.lg{color:#5E5C0B}.g.no{color:#CC0000}
.fontcard{border:1px solid #CCCCCC;border-radius:6px;padding:.08in .16in;margin-bottom:.09in}
.fl{font-family:'League Spartan';font-weight:700;color:#CC0000;font-size:9pt}
.fn{font-size:18pt;color:#000000;line-height:1.15}
.fs{font-size:12pt;color:#333333;margin:.03in 0}
.fg{font-size:9pt;color:#5C5C5C;margin-bottom:.04in}
.fd{font-size:9pt;color:#333333}
.pair{font-size:54pt;text-align:center;margin:.3in 0 .05in;font-family:'Noto Color Emoji'}
ul.big2 li{font-size:10.5pt;margin-bottom:.1in}
ul.big li{font-size:13pt;font-weight:700;color:#000000;margin-bottom:.07in}
.together{display:flex;gap:.15in;align-items:center;justify-content:space-between;border:1px solid #CCCCCC;border-radius:6px;padding:.12in .2in}
.tg{flex:1;text-align:center}
.em{width:100%;border-collapse:collapse;font-size:8.3pt}
.em td{padding:.012in .06in;border-bottom:1px solid #EDEDED;vertical-align:middle}
.em .g1{font-family:'Noto Color Emoji';font-size:11.5pt;width:.4in;text-align:center;white-space:nowrap}
.em .cat td{background:#000000;color:#fff;font-weight:700;padding:.03in .08in;font-size:8.3pt}
.dont .x{position:absolute;top:.06in;right:.08in;background:#CC0000;color:#fff;width:.24in;height:.24in;border-radius:50%;font-size:10pt;display:flex;align-items:center;justify-content:center;font-weight:700}
.dont{gap:0}
.who{display:grid;grid-template-columns:1fr 3.3in;gap:.4in;align-items:start;margin-top:.2in}
.whotxt p{font-size:12.5pt;line-height:1.55;margin-bottom:.16in}
.whoimg img{width:100%;display:block}
.photos{display:grid;grid-template-columns:repeat(3,1fr);gap:.12in}
.photos img{width:100%;height:2.3in;object-fit:cover;border-radius:6px;display:block}
.pairlogos{display:flex;justify-content:center;gap:.4in;margin:.2in 0}
.pairlogos img{height:2.3in}
.tocrow{display:flex;align-items:baseline;gap:.06in;margin-bottom:.06in;font-size:10.5pt}
.tocrow i{flex:1;border-bottom:1px dotted #CCCCCC;transform:translateY(-3px)}
.qgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:.1in}
.qs div{height:.5in;border-radius:4px}
.qs b{display:block;font-size:8pt;color:#000000;margin-top:.03in;line-height:1.15}
.qs span{font-family:Consolas,monospace;font-size:8pt;color:#5C5C5C}
.coverpage{padding:0;background:#000000;color:#fff}
.cover{width:100%;height:100%;position:relative}
.cover .bar{position:absolute;top:0;left:0;right:0;height:.35in;background:#FF0000}
.coverlogo{position:absolute;top:1.5in;left:0;right:0;text-align:center}
.covertxt{position:absolute;left:.9in;right:.9in;bottom:1.0in}
.covertitle{font-family:'League Spartan';font-weight:800;font-size:44pt;line-height:1.05;border-bottom:4px solid #FF0000;padding-bottom:.14in;margin-bottom:.14in}
.coversub{font-size:16pt;font-family:'League Spartan';font-weight:400}
.coverorg{margin-top:.3in;font-size:11pt;color:#CCCCCC}
.coverver{margin-top:.04in;font-size:10pt;color:#CCCCCC}
"""

out = ['<!doctype html><html><head><meta charset="utf-8"><title>LTJBSA Brand Guidelines</title><style>' + CSS + "</style></head><body>"]
# Page order. Pages without a Contents title (cover, About) stay first.
# Pages with a title not listed here follow in the order they are defined.
ORDER = [
    "Who We Are", "Brand Colors", "Logo Suite",
    "LTJBSA Primary Logos", "LTJBSA Special Edition Logos",
    "Lawrence Little League Primary Logos", "Lawrence Little League Secondary Logos",
    "Lawrence Little League Uniforms",
    "Using Little League Marks",
    "Competitive Travel Primary Logos", "Competitive Travel Secondary Logos",
    "Competitive Travel Special Edition Logos", "Competitive Travel Uniforms",
    "Snack Shack Primary Logos", "Snack Shack Secondary Logos",
    "Placement, Size, and Clear Space", "Content Standards for Our Marks",
    "Softball Before Baseball", "Logo Misuse",
    "Fonts", "Logo Fonts", "Color Contrast", "Photography", "Web and Email Color System",
    "Social Media Graphics", "Emoji Reference",
]
_titled = {pg[4]: pg for pg in pages if pg[4]}
assert all(t in _titled for t in ORDER), [t for t in ORDER if t not in _titled]
pages = ([pg for pg in pages if not pg[4]] + [_titled[t] for t in ORDER]
         + [pg for pg in pages if pg[4] and pg[4] not in ORDER])

toc = "".join(
    f'<div class="tocrow"><span>{t}</span><i></i><span>{n}</span></div>'
    for n, (_, _, _, _, t) in enumerate(pages, start=1) if t
)
for i, (inner, cls, footer, style, _) in enumerate(pages, start=1):
    inner = inner.replace("%%TOC%%", toc)
    f = ""
    if footer:
        f = f'<div class="pf"><span>Lawrence Township Junior Baseball Softball Association (LTJBSA) &middot; Brand Guidelines</span><span>{i}</span></div>'
    out.append(f'<div class="page {cls}" style="{style}">{inner}{f}</div>')
out.append("</body></html>")
open(B + "/index.html", "w", encoding="utf-8").write("\n".join(out))
print("pages", len(pages))
