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


# ---------- design system digital tokens (REF-SHARED section 2, exact) ----------
TOK = [
    ("--red", "#FF0000", "H2 rule, masthead stripe, red status edge, red divider"),
    ("--red-deep", "#CC0000", "prose links, primary button fill (white text)"),
    ("--red-press", "#A60000", "primary button hover (white text), Track WEB only"),
    ("--red-tint", "#FFF1F1", "red status card and notice background"),
    ("--red-line", "#FFD1D1", "red notice border"),
    ("--ice", "#66CCFF", "open accordion edge, info edge, nav chip hover fill (charcoal text only); masthead eyebrow"),
    ("--ice-deep", "#006699", "ice pill, badge and toast text"),
    ("--ice-tint", "#EAF7FF", "info notice background, ice button fill"),
    ("--ice-line", "#B8E5FF", "info notice border"),
    ("--charcoal-900", "#16181B", "headings, numerals' fill, dark button fill (white text), focus ring"),
    ("--charcoal-800", "#1F2328", "masthead gradient, Track WEB only"),
    ("--charcoal-700", "#2A2E33", "body text"),
    ("--charcoal-500", "#5A616B", "muted text: meta lines, captions, footers"),
    ("--charcoal-300", "#B9C0C8", "masthead intro, Track WEB only"),
    ("--black", "#000000", "masthead gradient end, dark button hover, Track WEB only"),
    ("--white", "#FFFFFF", "cards and page; text on red-deep, red-press, charcoal, green and navy fills"),
    ("--surface", "#F4F6F8", "page and footer band, neutral notice, meta block"),
    ("--line", "#D9DEE4", "card and table borders"),
    ("--line-soft", "#EDF0F3", "heading underlines, row rules"),
    ("--green", "#15803D", "complete or confirmed: green status edge, pill, badge, toast"),
    ("--green-tint", "#ECFDF5", "green status card and notice background"),
    ("--yellow", "#EAB308", "action required: yellow status edge and borders (charcoal text only as a fill)"),
    ("--yellow-deep", "#854D0E", "yellow pill, badge, toast and email status badge text"),
    ("--yellow-tint", "#FEF9C3", "yellow status card, notice and badge background"),
    ("--navy", "#1E3A8A", "data: table headers (white text), data pills and stat numbers"),
    ("--navy-tint", "#EFF6FF", "navy pill and badge background"),
]

pages = []


def page(inner, cls="", footer=True, style=""):
    pages.append((inner, cls, footer, style))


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
    b = "border:1px solid #D9DEE4;" if border else ""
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
contents = [
    ("Who We Are", 3),
    ("Logo Suite", 4),
    ("LTJBSA Logo", 5),
    ("Lawrence Little League Logos", 6),
    ("Little League Est. 1952 Logos", 7),
    ("Using Little League Marks", 8),
    ("Snack Shack Logos", 9),
    ("Competitive Travel Logos", 10),
    ("Competitive Travel Alternate Logos", 11),
    ("Using Competitive Travel Marks", 12),
    ("Special Logos", 13),
    ("LTJBSA Colors and Fonts", 14),
    ("Lawrence Little League Colors and Fonts", 15),
    ("Lawrence Storm Colors and Fonts", 16),
    ("Lawrence Thunder Colors and Fonts", 17),
    ("Mercer Baseball Club Colors and Fonts", 18),
    ("Snack Shack Colors and Fonts", 19),
    ("Placement, Size, and Clear Space", 20),
    ("Logo Misuse", 21),
    ("Content Standards for Our Marks", 22),
    ("Photography", 23),
    ("Social Media Graphics", 24),
    ("Brand Colors", 25),
    ("Color Contrast", 26),
    ("Web and Email Color System", 27),
    ("Typography", 28),
    ("Softball Before Baseball", 29),
    ("Emoji Reference", 30),
]
toc = "".join(
    f'<div class="tocrow"><span>{t}</span><i></i><span>{n}</span></div>' for t, n in contents
)
page(f"""
{head('About This Guide', 'Brand Guidelines for Designers',
      'This guide covers the three things a designer needs to produce LTJBSA material that looks right: logos, colors, and fonts.')}
<div class="two">
  <div>
    <h2>Contents</h2>
    {toc}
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
      <li>Lawrence Thunder</li>
      <li>Lawrence Storm</li>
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
""")

# ================= PAGE 3: LOGO SUITE =================
def mini(img, label, sub, bg="#FFFFFF", border=True, h="1.15in"):
    return tile(logo(img, h="1.0in"), bg=bg, label=label, sub=sub, h=h, border=border)


page(f"""
{head('Logos', 'The Logo Suite', 'The main logos and key alternates, grouped by who they represent. Every version is on the pages that follow. Use only approved logos, exactly as supplied.')}
<h2>LTJBSA</h2>
<div class="grid4">
  {mini('lcity','LTJBSA','The Lawrence L. The default.')}
</div>
<h2>Lawrence Little League</h2>
<div class="grid4">
  {mini('lll1952','Main Logo','Lawrence Little League, est. 1952')}
  {tile('<img src="logos/lllscript.png" style="width:100%;height:auto;max-height:none">', bg='#FF0000', label='Alternate: Script', sub='On red field', h='1.15in', border=False)}
  {tile('<img src="logos/script_thin.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='Alternate: Script', sub='Black', h='1.15in')}
  {tile('<img src="logos/script_allstars.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='Alternate: All-Stars', sub='Black', h='1.15in')}
</div>
<h2>Competitive Travel Family</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr);gap:.15in">
  {tile(logo('storm_main', h='.95in'), bg='#FFFFFF', label='Lawrence Storm', sub='Main', h='1.1in')}
  {tile(logo('thunder_main_l', h='1.0in'), bg='#FFFFFF', label='Lawrence Thunder', sub='Main', h='1.1in')}
  {tile(logo('mbc_full', h='.95in'), bg='#FFFFFF', label='Mercer Baseball Club', sub='Main', h='1.1in')}
</div>
<h2>Snack Shack</h2>
<div class="grid3" style="gap:.15in">
      {tile(logo('snack_wf_rw', h='.8in'), bg='#FFFFFF', label='World-Famous', sub='White on red', h='1.0in')}
      {tile(logo('snack_wf_black', h='.8in'), bg='#FFFFFF', label='World-Famous', sub='Black', h='1.0in')}
      {tile(logo('snack_word', w='90%'), bg='#FFFFFF', label='Word Logo', h='1.0in')}
    </div>
""")

# ================= PAGE 4: LTJBSA LOGO =================
page(f"""
{head('Logos', 'The LTJBSA Logo', 'The LTJBSA logo, also called "The Lawrence L," is the default for anything from the league as a whole, and it is the logo in every email header.')}
<div class="hero">{logo('lcity', h='3.1in')}</div>
<h2>Approved Backgrounds</h2>
<p>The LTJBSA logo sits only on these three backgrounds.</p>
<div class="grid3">
  {tile(logo('lcity', h='1.3in'), bg='#FFFFFF', label='White', sub='#FFFFFF', h='1.6in')}
  {tile(logo('lcity', h='1.3in'), bg='#F4F6F8', label='Aluminum Grey', sub='#F4F6F8', h='1.6in')}
  {tile(logo('lcity', h='1.3in'), bg='#000000', label='Black', sub='#000000', h='1.6in', border=False)}
</div>
<h2>Rules</h2>
<ul>
  <li>The LTJBSA logo may appear with any other LTJBSA logo, as long as the logos are the same size. Sponsor logos never appear with it.</li>
  <li>Never recolor or alter it. Set the width and let the height scale to keep proportions.</li>
  <li>The logo artwork has its own colors. Do not change them to match a palette color.</li>
</ul>
""")

# ================= PAGE 5: LITTLE LEAGUE =================
page(f"""
{head('Logos', 'Lawrence Little League Logos', 'Use these logos for Little League program content. See the next page for the rules on Little League marks.')}
<div class="hero" style="margin:.05in 0">{logo('lll1952', h='2.0in')}</div>
<div class="cap" style="text-align:center"><b>Main logo (LLL1952)</b><span>The primary Lawrence Little League logo.</span></div>
<h2>Approved Alternates</h2>
<div class="grid4">
  {tile('<img src="logos/lllscript.png" style="width:100%;height:auto;max-height:none">', bg='#FF0000', label='Script, red field', sub='Red field, white lettering', h='1.55in', border=False)}
  {tile('<img src="logos/script_thin.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='Script, black', sub='For white backgrounds', h='1.55in')}
  {tile('<img src="logos/script_allstars.png" style="width:100%;height:auto;max-height:none">', bg='#FFFFFF', label='All-Stars script, black', sub='For white backgrounds', h='1.55in')}
  {tile(logo('teeball', h='1.4in'), bg='#FFFFFF', label='Tee Ball', sub='White and red. Keep it intact.', h='1.55in')}
</div>
<h2>Approved Backgrounds for the Main Logo</h2>
<div class="grid4">
  {tile(logo('lll1952', h='1.0in'), bg='#FFFFFF', label='White', sub='#FFFFFF', h='1.25in')}
  {tile(logo('lll1952', h='1.0in'), bg='#F4F6F8', label='Aluminum Grey', sub='#F4F6F8', h='1.25in')}
  {tile(logo('lll1952', h='1.0in'), bg='#000000', label='Black', sub='#000000', h='1.25in', border=False)}
  {tile(logo('lll1952', h='1.0in'), bg='#FF0000', label='Lawrence Red', sub='#FF0000', h='1.25in', border=False)}
</div>
<h2>Rules</h2>
<ul>
  <li>Lawrence Little League logos may appear with any other LTJBSA logo, as long as the logos are the same size. Sponsor logos never appear with them.</li>
  <li>The ring text must stay legible, so the main logo is never smaller than 80 px wide.</li>
</ul>
""")

# ================= LL EST 1952 =================
page(f"""
{head('Logos', 'Little League Est. 1952 Logos', 'The Established 1952 version of the Lawrence Little League logo comes in three colorways.')}
<div class="grid3" style="margin-top:.2in">
  {tile(logo('ll52_red', w='92%'), bg='#FFFFFF', label='Red', sub='For white backgrounds', h='1.7in')}
  {tile(logo('ll52_black', w='92%'), bg='#FFFFFF', label='Black', sub='For white backgrounds', h='1.7in')}
  {tile(logo('ll52_white', w='92%'), bg='#000000', label='White', sub='For dark backgrounds', h='1.7in', border=False)}
</div>
<h2>Rules</h2>
<ul>
  <li>Lawrence Little League logos may appear with any other LTJBSA logo, as long as the logos are the same size. Sponsor logos never appear with them.</li>
  <li>Use these three colorways as supplied. Never recolor them.</li>
</ul>
""")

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
""")

# ================= SNACK SHACK LOGOS =================
page(f"""
{head('Logos', 'Snack Shack Logos', 'The Snack Shack logos, for Snack Shack signs, menus, and communications.')}
<div class="grid3" style="margin-top:.2in">
  {tile(logo('snack_wf_rw', h='2.0in'), bg='#FFFFFF', label='World-Famous Snack Shack', sub='White on red', h='2.2in')}
  {tile(logo('snack_wf_kw', h='2.0in'), bg='#FFFFFF', label='World-Famous Snack Shack', sub='White on black', h='2.2in')}
  {tile(logo('snack_wf_black', h='2.0in'), bg='#FFFFFF', label='World-Famous Snack Shack', sub='Black. For white backgrounds.', h='2.2in')}
</div>
<h2>Word Logo</h2>
<div class="grid3" style="grid-template-columns:repeat(2,1fr)">
  {tile(logo('snack_word', w='88%'), bg='#FFFFFF', label='Snack Shack Word Logo', sub='For white backgrounds', h='1.2in')}
</div>
<h2>Rules</h2>
<ul>
  <li>Snack Shack logos may appear with any other LTJBSA logo, as long as the logos are the same size. Sponsor logos never appear with them.</li>
</ul>
""")

# ================= COMPETITIVE TRAVEL =================
TEAMNOTE = "Each team logo is for that team's content."
page(f"""
{head('Logos', 'Competitive Travel Logos', 'Lawrence Thunder, Lawrence Storm, and Mercer Baseball Club form the competitive travel family. ' + TEAMNOTE)}
<h2>Main Logos</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr)">
  {tile(logo('storm_main', h='1.2in'), bg='#FFFFFF', label='Lawrence Storm', sub='Main logo', h='1.4in')}
  {tile(logo('thunder_main_l', h='1.3in'), bg='#FFFFFF', label='Lawrence Thunder', sub='Main logo', h='1.4in')}
  {tile(logo('mbc_full', h='1.3in'), bg='#FFFFFF', label='Mercer Baseball Club', sub='Main logo', h='1.4in')}
</div>
<h2>Alternate Logos</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr)">
  {tile(logo('storm_alt', h='.9in'), bg='#FFFFFF', label='Lawrence Storm', sub='Alternate, no text', h='1.1in')}
  {tile(logo('thunder_alt_l', h='1.1in'), bg='#FFFFFF', label='Lawrence Thunder', sub='Alternate, no text', h='1.1in')}
  {tile(logo('mbc_glove', h='1.1in'), bg='#FFFFFF', label='Mercer Baseball Club', sub='Alternate, glove only', h='1.1in')}
</div>
<h2>Reverse Logos (Black Field)</h2>
<div class="grid4" style="grid-template-columns:repeat(3,1fr)">
  {tile(logo('thunder_main', h='1.1in', extra='display:block;margin:0 auto;'), bg='#000000', label='Lawrence Thunder', sub='Reverse, main logo', h='1.1in', border=False)}
  {tile(logo('thunder_alt', h='1.1in', extra='display:block;margin:0 auto;'), bg='#000000', label='Lawrence Thunder', sub='Reverse, no text', h='1.1in', border=False)}
  {tile(logo('mbc_reverse', h='1.1in', extra='display:block;margin:0 auto;'), bg='#000000', label='Mercer Baseball Club', sub='Reverse, white tagline', h='1.1in', border=False)}
</div>
<h2>Rules</h2>
<ul>
  <li><b>Together:</b> any logo may appear with the others, as long as the logos are the same size.</li>
  <li><b>Backgrounds:</b> Lawrence Thunder and Lawrence Storm sit on White #FFFFFF, Aluminum Grey #F4F6F8, or Black #000000.</li>
  <li><b>Mercer Baseball Club:</b> the version with the black tagline goes on White #FFFFFF. The reverse version, with the white tagline, is supplied on a black field.</li>
  <li><b>Lettering:</b> Thunder uses Boucherie Block Bold Italic and Franklin Gothic Heavy Italic. Mercer Baseball Club uses Boucherie Block and League Gothic. See each brand's Colors and Fonts page.</li>
</ul>
""")

# ================= COMPETITIVE TRAVEL ALTERNATE LOGOS =================
page(f"""
{head('Logos', 'Competitive Travel Alternate Logos', 'Wordmark alternates for the competitive travel program. ' + TEAMNOTE)}
<h2>Lawrence Storm</h2>
<div class="grid3">
  {tile(logo('storm_script_red', w='85%'), bg='#FFFFFF', label='Storm Script', sub='Red', h='.85in')}
  {tile(logo('storm_script_black', w='85%'), bg='#FFFFFF', label='Storm Script', sub='Black', h='.85in')}
  {tile(logo('storm_script_purple', w='85%'), bg='#FFFFFF', label='Storm Script', sub='Light Purple #898293', h='.85in')}
</div>
<h2>Lawrence Thunder</h2>
<div class="grid3">
  {tile(logo('thunder_wm2', w='92%'), bg='#FFFFFF', label='Thunder Wordmark', sub='Black and red. Grey shadow', h='.95in')}
  {tile(logo('thunder_wm5_c', w='92%'), bg='#000000', border=False, label='Thunder Wordmark', sub='Red. Black field', h='.95in')}
  {tile(logo('thunder_wm9_c', w='92%'), bg='#FF0000', border=False, label='Thunder Wordmark', sub='Black and red. Red field', h='.95in')}
</div>
<h2>Mercer Baseball Club</h2>
<div class="grid3">
  {tile(logo('mbc_lg_r', w='92%'), bg='#FFFFFF', label='MBC Letters and Glove', sub='Red', h='.85in')}
  {tile(logo('mbc_lg_k', w='92%'), bg='#FFFFFF', label='MBC Letters and Glove', sub='Black', h='.85in')}
  {tile(logo('mbc_lg_w', w='92%'), bg='#000000', label='MBC Letters and Glove', sub='White', h='.85in', border=False)}
</div>
""")

# ================= COMPETITIVE TRAVEL MARKS =================
page(f"""
{head('Logos', 'Using Competitive Travel Marks', 'As a non-profit, LTJBSA may use the Lawrence Thunder, Lawrence Storm, and Mercer Baseball Club (MBC) names and logos, even though professional entities own them. These rules keep that use safe.')}
<div class="grid4" style="grid-template-columns:repeat(3,1fr);margin:.1in 0">
  {tile(logo('storm_main', h='1.3in'), bg='#FFFFFF', label='Lawrence Storm', h='1.6in')}
  {tile(logo('thunder_main_l', h='1.4in'), bg='#FFFFFF', label='Lawrence Thunder', h='1.6in')}
  {tile(logo('mbc_full', h='1.4in'), bg='#FFFFFF', label='Mercer Baseball Club', h='1.6in')}
</div>
<h2>Usage Guidelines</h2>
<ul class="big2">
  <li><b>No paid services or sponsorships.</b> Never use the marks in connection with any paid service or sponsorship, whether actual or implied. In practice, that means no sponsor logos, ads, or offers on or beside these logos.</li>
  <li><b>Never use the owners' colors.</b> Do not use the marks in the colors of their for-profit trademark owners. Use the approved artwork exactly as supplied.</li>
  <li><b>Do not claim the marks.</b> Do not claim trademark rights over the words or graphics, including with trademark symbols.</li>
</ul>
<h2>Where This Applies</h2>
<p>These rules cover every use of the Lawrence Thunder, Lawrence Storm, and Mercer Baseball Club names and logos, including uniforms, gear, graphics, and social media.</p>
""")

# ================= SUMMERTIME LOGOS =================
page(f"""
{head('Logos', 'Special Logos', 'Special edition logos for a themed tournament or special event. They are alternates, not replacements for the main logos.')}
<p class="note">Logos are grouped by type: Flag, Beach, Pink, and Wave. Logos with a white outline are shown on navy so the outline is visible.</p>
<div class="grid4" style="margin-top:.08in">
  {tile(logo('flag_ltjbsa', h='1.0in'), bg='#0A2340', label='LTJBSA Flag', sub='The Lawrence L', h='1.1in', border=False)}
  {tile(logo('flag_hat', w='90%'), bg='#0A2340', label='Lawrence Thunder Flag Hat', h='1.1in', border=False)}
  {tile(logo('flag_mbc', h='1.0in'), bg='#0A2340', label='Mercer Baseball Club Flag', h='1.1in', border=False)}
  {tile(logo('flag_mbc_outline', h='1.0in'), bg='#FFFFFF', label='Mercer Baseball Club Flag', sub='Outline version', h='1.1in')}
</div>
<div class="grid4" style="margin-top:.12in">
  {tile(logo('beach_main', w='88%'), bg='#FFFFFF', label='Thunder Beach', sub='Main', h='1.1in')}
  {tile(logo('beach_script', w='92%'), bg='#FFFFFF', label='Thunder Beach', sub='Script', h='1.1in')}
  {tile(logo('storm_pink_main', w='88%'), bg='#FFFFFF', label='Storm Pink', sub='Main', h='1.1in')}
  {tile(logo('storm_pink_alt', w='80%'), bg='#FFFFFF', label='Storm Pink', sub='Alternate, no text', h='1.1in')}
</div>
<div class="grid4" style="margin-top:.12in">
  {tile(logo('wave_blue', h='1.0in'), bg='#0A2340', label='Mercer Baseball Club Wave', sub='Blue', h='1.1in', border=False)}
  {tile(logo('wave_pink', h='1.0in'), bg='#0A2340', label='Mercer Baseball Club Wave', sub='Pink', h='1.1in', border=False)}
</div>
<h2>Rules</h2>
<ul>
  <li><b>LTJBSA approval is required.</b> Get approval before using any Special Logo.</li>
  <li>Use a Special Logo for a themed tournament or special event, one time only. It never replaces a team's main logo.</li>
  <li>Use only the versions shown here, as supplied. Never recolor them.</li>
  <li>Each team's Special Logo is for that team's content. Logos shown together must be the same size, and sponsor logos never appear with them.</li>
  <li>The Usage Guidelines for Lawrence Thunder, Lawrence Storm, and Mercer Baseball Club marks on page 12 apply to their Special Logos.</li>
</ul>
""")

def sw(name, hx, grp):
    r, g, b = rgb(hx)
    ic = ink(hx)
    bd = "border:1px solid #D9DEE4;" if hx.upper() in ("#FFFFFF",) else ""
    cm = f'<span style="display:block">CMYK {cmyk(hx)}</span>'
    return f"""<div class="sw"><div class="swc" style="background:{hx};color:{ic};{bd}"><span>{name}</span></div>
    <div class="swt"><b>{hx}</b><span>RGB {r}, {g}, {b}</span>{cm}</div></div>"""


# ================= LTJBSA COLORS =================
page(f"""
{head('Logos', 'LTJBSA Colors and Fonts', 'The colors in the LTJBSA logo, also called The Lawrence L, and the fonts used for its lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(4,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Charcoal', '#333333', '')}
  {sw('LTJBSA Grey', '#B2B3B2', '')}
  {sw('White', '#FFFFFF', '')}
</div>
<h2>Logos</h2>
<div class="hero" style="margin:.1in 0">{logo('lcity', h='1.9in')}</div>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">THE LAWRENCE L</div>
  <div class="fn" style="font-family:'Chomsky'">Chomsky Regular</div>
  <div class="fs" style="font-family:'Chomsky';font-size:40pt;line-height:1.1">L</div>
  <div class="fd">The L in the LTJBSA logo is based on Chomsky Regular.</div>
</div>
<div class="fontcard">
  <div class="fl">RIBBON LETTERING</div>
  <div class="fn" style="font-family:'Arial Specimen'">Arial</div>
  <div class="fs" style="font-family:'Arial Specimen'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The LAWRENCE lettering on the ribbon.</div>
</div>
""")

# ================= LAWRENCE LITTLE LEAGUE COLORS AND FONTS =================
page(f"""
{head('Logos', 'Lawrence Little League Colors and Fonts', 'The colors in the Lawrence Little League logos and the fonts used for their lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(5,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Charcoal', '#333333', '')}
  {sw('Black', '#000000', '')}
  {sw('Dugout Grey', '#CCCCCC', '')}
  {sw('White', '#FFFFFF', '')}
</div>
<h2>Logos</h2>
<div class="grid3" style="grid-template-columns:repeat(2,1fr)">
  {tile(logo('lll1952', h='1.2in'), bg='#FFFFFF', label='Main logo', h='1.4in')}
  {tile(logo('ll52_red', w='80%'), bg='#FFFFFF', label='Est. 1952 logo', h='1.4in')}
</div>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">RING AND EST. 1952 LETTERING</div>
  <div class="fn" style="font-family:'Boucherie Block Bold'">Boucherie Block Bold</div>
  <div class="fs" style="font-family:'Boucherie Block Bold'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The lettering in the main logo and the Est. 1952 logos.</div>
</div>
<div class="fontcard">
  <div class="fl">LAWRENCE SCRIPT</div>
  <div class="fn" style="font-family:'Brush Script Opti'">Brush Script Opti Regular</div>
  <div class="fs" style="font-family:'Brush Script Opti'">ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz 1234567890</div>
  <div class="fd">The Lawrence lettering in the script logos.</div>
</div>
<div class="fontcard">
  <div class="fl">ALL-STARS LETTERING</div>
  <div class="fn" style="font-family:'Arial Specimen';font-weight:700;font-style:italic">Arial Bold Italic</div>
  <div class="fs" style="font-family:'Arial Specimen';font-weight:700;font-style:italic">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The ALL-STARS lettering in the All-Stars script logo.</div>
</div>
""")

# ================= LAWRENCE STORM COLORS AND FONTS =================
page(f"""
{head('Logos', 'Lawrence Storm Colors and Fonts', 'The colors in the Lawrence Storm logos and the font used for their lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(5,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Black', '#000000', '')}
  {sw('Dugout Grey', '#CCCCCC', '')}
  {sw('White', '#FFFFFF', '')}
  {sw('Storm Pink', '#FF1493', '')}
</div>
<h2>Logos</h2>
<div class="grid4" style="grid-template-columns:repeat(2,1fr)">
  {tile(logo('storm_main', h='1.2in'), bg='#FFFFFF', label='Main', h='1.5in')}
  {tile(logo('storm_alt', h='1.2in'), bg='#FFFFFF', label='Alternate', sub='No text', h='1.5in')}
</div>
<p class="note">Storm Pink #FF1493 appears only in the pink Special Logos on page 13.</p>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">LAWRENCE</div>
  <div class="fn" style="font-family:'Open Sans ExtraBold'">Open Sans ExtraBold</div>
  <div class="fs" style="font-family:'Open Sans ExtraBold'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The LAWRENCE text in the Lawrence Storm logo artwork.</div>
</div>
<p class="note">The word STORM in the logo is custom art and not a font.</p>
""")

# ================= LAWRENCE THUNDER COLORS AND FONTS =================
page(f"""
{head('Logos', 'Lawrence Thunder Colors and Fonts', 'The three colors in the Lawrence Thunder logo and the fonts used for its lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(3,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Black', '#000000', '')}
  {sw('Dugout Grey', '#CCCCCC', '')}
</div>
<h2>Logos</h2>
<div class="grid4" style="grid-template-columns:repeat(2,1fr)">
  {tile(logo('thunder_main_l', h='1.2in'), bg='#FFFFFF', label='Main', h='1.5in')}
  {tile(logo('thunder_alt_l', h='1.2in'), bg='#FFFFFF', label='Alternate', sub='No text', h='1.5in')}
</div>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">THUNDER</div>
  <div class="fn" style="font-family:'Boucherie Block';letter-spacing:-.025em">Boucherie Block Bold Italic</div>
  <div class="fs" style="font-family:'Boucherie Block';letter-spacing:-.025em">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">Tracking -25. No stroke.</div>
</div>
<div class="fontcard">
  <div class="fl">LAWRENCE</div>
  <div class="fn" style="font-family:'Franklin Gothic Heavy Italic'">Franklin Gothic Heavy Italic</div>
  <div class="fs" style="font-family:'Franklin Gothic Heavy Italic';letter-spacing:.1em">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">Tracking +100. Stroke 1 pt.</div>
</div>
""")

# ================= MERCER BASEBALL CLUB COLORS =================
page(f"""
{head('Logos', 'Mercer Baseball Club Colors and Fonts', 'The colors in the Mercer Baseball Club logos and the fonts used for their lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(3,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Black', '#000000', '')}
  {sw('White', '#FFFFFF', '')}
</div>
<h2>Logos</h2>
<div class="grid3">
  {tile(logo('mbc_full', h='1.7in'), bg='#FFFFFF', label='Main', h='2.0in')}
  {tile(logo('mbc_glove', h='1.7in'), bg='#FFFFFF', label='Alternate', sub='Glove only', h='2.0in')}
  {tile(logo('mbc_reverse', h='1.7in', extra='display:block;margin:0 auto;'), bg='#000000', label='Reverse', sub='Black field', h='2.0in', border=False)}
</div>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">MERCER</div>
  <div class="fn" style="font-family:'Boucherie Block Regular'">Boucherie Block Regular</div>
  <div class="fs" style="font-family:'Boucherie Block Regular'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">Not italic.</div>
</div>
<div class="fontcard">
  <div class="fl">BASEBALL CLUB</div>
  <div class="fn" style="font-family:'League Gothic'">League Gothic Regular</div>
  <div class="fs" style="font-family:'League Gothic';letter-spacing:.115em">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">Tracking +115.</div>
</div>
""")

# ================= SNACK SHACK COLORS AND FONTS =================
page(f"""
{head('Logos', 'Snack Shack Colors and Fonts', 'The colors in the Snack Shack logos and the fonts used for their lettering.')}
<h2>Colors</h2>
<div class="swgrid" style="grid-template-columns:repeat(4,1fr)">
  {sw('Red', '#FF0000', '')}
  {sw('Charcoal', '#333333', '')}
  {sw('Black', '#000000', '')}
  {sw('White', '#FFFFFF', '')}
</div>
<h2>Logos</h2>
<div class="grid3">
  {tile(logo('snack_wf_rw', h='1.6in'), bg='#FFFFFF', label='World-Famous', sub='White on red', h='1.8in')}
  {tile(logo('snack_wf_black', h='1.6in'), bg='#FFFFFF', label='World-Famous', sub='Black', h='1.8in')}
  {tile(logo('snack_word', w='90%'), bg='#FFFFFF', label='Word Logo', h='1.8in')}
</div>
<h2>Fonts</h2>
<div class="fontcard">
  <div class="fl">WORLD-FAMOUS</div>
  <div class="fn" style="font-family:'Cubano'">Cubano Regular</div>
  <div class="fs" style="font-family:'Cubano'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The lettering in the World-Famous Snack Shack logo.</div>
</div>
<div class="fontcard">
  <div class="fl">WORD LOGO</div>
  <div class="fn" style="font-family:'Varsity Team'">Varsity Team Bold</div>
  <div class="fs" style="font-family:'Varsity Team'">ABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890</div>
  <div class="fd">The block lettering in the Snack Shack Word Logo.</div>
</div>
""")

# ================= PAGE 7: PLACEMENT / SIZE / CLEAR SPACE =================
page(f"""
{head('Logos', 'Placement, Size, and Clear Space', 'Digital dimensions below are in pixels and shown at actual size on screen.')}
<div class="two">
  <div>
    <h2>Clear Space</h2>
    <p>Keep text and other elements at least 16 px away from the edge of the logo image.</p>
    <div class="csdemo"><div class="csbox"><img src="logos/lcity.png" style="width:140px;display:block"></div></div>
    <p class="note">Shown at 140 px wide with 16 px of clear space (dashed).</p>
  </div>
  <div>
    <h2>Size</h2>
    <ul>
      <li><b>Email headers:</b> the LTJBSA logo is 140 px wide on every email.</li>
      <li><b>Minimum:</b> never under 80 px wide anywhere, so the Little League ring text stays legible.</li>
      <li><b>Scaling:</b> set the width and let the height scale automatically.</li>
    </ul>
    <h2>Which Logo to Use</h2>
    <table class="tbl">
      <tr><th>Content</th><th>Logo</th></tr>
      <tr><td>The league as a whole; every email header</td><td>LTJBSA</td></tr>
      <tr><td>Little League program content</td><td>Lawrence Little League</td></tr>
      <tr><td>Thunder team content</td><td>Lawrence Thunder</td></tr>
      <tr><td>Storm team content</td><td>Lawrence Storm</td></tr>
      <tr><td>Mercer Baseball Club content</td><td>Mercer Baseball Club</td></tr>
      <tr><td>Snack Shack content</td><td>Snack Shack</td></tr>
    </table>
  </div>
</div>
<h2>Logos Together</h2>
<p>Any LTJBSA logo may appear with any other LTJBSA logo. Sponsor logos never appear with them. Logos shown together must be the same size.</p>
<div class="together">
  <div class="tg"><img src="logos/lcity.png" style="height:.7in"></div>
  <div class="tg"><img src="logos/lll1952.png" style="height:.7in"></div>
  <div class="tg"><img src="logos/storm_main.png" style="height:.7in"></div>
  <div class="tg"><img src="logos/thunder_main_l.png" style="height:.7in"></div>
</div>
<p class="note">Four logos at the same size.</p>
<h2>Logo Files</h2>
<ul>
  <li>Use only the logos shown in this guide. A logo that is not in this guide is not used.</li>
  <li>Never recolor, rotate, crop, stretch, add shadows to, or change the opacity of any logo.</li>
</ul>
""")

# ================= PAGE 8: MISUSE =================
def dont(inner, label, bg="#FFFFFF", border=True):
    b = "border:1px solid #D9DEE4;" if border else ""
    return f'<div class="tilewrap"><div class="tile dont" style="background:{bg};height:1.75in;{b}overflow:hidden">{inner}<div class="x">&#10005;</div></div><div class="cap"><b>{label}</b></div></div>'


def M(img, extra="", h="1.3in"):
    return f'<img src="logos/{img}.png" style="height:{h};{extra}">'
page(f"""
{head('Logos', 'Logo Misuse', 'Never alter a logo. These examples use the LTJBSA, Lawrence Little League, Lawrence Storm, and Snack Shack logos, and the same rules apply to every logo in this guide.')}
<div class="grid4">
  {dont(M('lll1952', 'width:1.9in;height:1.0in'), "Don't stretch or squash")}
  {dont(M('storm_main', 'filter:hue-rotate(200deg)'), "Don't recolor")}
  {dont(M('snack_wf_rw', 'transform:rotate(-22deg)', h='1.2in'), "Don't rotate")}
  {dont(M('storm_main', 'filter:drop-shadow(7px 7px 5px rgba(0,0,0,.65))'), "Don't add shadows or effects")}
</div>
<div class="grid4" style="margin-top:.15in">
  {dont(M('lll1952', 'opacity:.3'), "Don't change opacity")}
  {dont('<img src="logos/lcity.png" style="height:2.1in;margin:-.35in 0 0 -.55in">', "Don't crop")}
  {dont(M('lll1952'), "Don't use unapproved backgrounds", bg="#66CCFF", border=False)}
  {dont('<img src="logos/lll1952.png" style="height:1.15in;max-width:60%"><img src="logos/storm_alt.png" style="height:.5in;max-width:30%;margin-left:.08in">', "Don't mix logo sizes")}
</div>
<h2>Quick Checks Before You Export</h2>
<ul>
  <li>Is the logo one of the approved files, unmodified?</li>
  <li>Is it on an approved background for that logo?</li>
  <li>Is there at least 16 px of clear space, and is it at least 80 px wide?</li>
  <li>If it appears with other logos, are they all the same size?</li>
</ul>
""")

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
  <li>This applies to any piece that carries an LTJBSA, Lawrence Little League, Lawrence Thunder, Lawrence Storm, or Mercer Baseball Club logo.</li>
  <li>If you are unsure whether a message or image fits, ask before using it with a logo.</li>
</ul>
""")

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
""")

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
""")

# ================= PAGE 9: BRAND COLORS =================
def group(title, g, cols=5):
    return f'<h2>{title}</h2><div class="swgrid" style="grid-template-columns:repeat({cols},1fr)">' + "".join(sw(n, h, gg) for n, h, gg in PAL if gg == g) + "</div>"


page(f"""
{head('Color', 'Brand Colors', 'The LTJBSA palette. Lawrence Red, White, and Black carry the brand, and the neutrals and accents support them.')}
{group('Core', 'Core')}
{group('Neutrals', 'Neutral', 4)}
{group('Accents', 'Accent', 6)}
""")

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
<p class="note" style="margin-top:.12in">Lawrence Red #FF0000 measures 4.00:1 against white, so it is a mark color (rules, stripes, edges, dividers), not a text color on white. For red text or red button fills on white, use the web and email red #CC0000 on the next page.</p>
""")

# ================= PAGE 11: DIGITAL COLOR SYSTEM =================
def trow(t):
    n, hx, use = t
    bd = "border:1px solid #B9C0C8;" if hx.upper() in ("#FFFFFF", "#F4F6F8", "#EDF0F3", "#FFF1F1", "#EAF7FF", "#ECFDF5", "#FEF9C3", "#EFF6FF", "#D9DEE4", "#FFD1D1", "#B8E5FF") else ""
    return f'<tr><td class="tk"><span class="dot" style="background:{hx};{bd}"></span> {n}</td><td class="hx">{hx}</td><td>{use}</td></tr>'


half = 13
page(f"""
{head('Color', 'Web and Email Color System', 'Web pages and emails are built from the LTJBSA Design System, which uses exactly these 26 values: three core families (red, ice, charcoal) and three secondary families (green, yellow, navy). The secondary families are for status, data, and alert components only.')}
<table class="tbl tk2">
<tr><th>Token</th><th>Hex</th><th>Used For</th></tr>
{''.join(trow(t) for t in TOK)}
</table>
""")

# ================= PAGE 12: TYPOGRAPHY =================
page(f"""
{head('Type', 'Typography', 'Headlines, body text, and logo lettering each have an assigned font.')}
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
<div class="fontcard">
  <div class="fl">Thunder Logo</div>
  <div class="fn" style="font-family:'Boucherie Block'">Boucherie Block Bold Italic</div>
  <div class="fs" style="font-family:'Boucherie Block'">Lawrence Thunder</div>
  <div class="fg" style="font-family:'Boucherie Block'">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz 0123456789</div>
  <div class="fd">The THUNDER lettering in the Lawrence Thunder logo. The other logo fonts are on each brand's Colors and Fonts page.</div>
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
""")

# ================= SOFTBALL BEFORE BASEBALL =================
page(f"""
{head('Brand', 'Softball Before Baseball', 'Whenever something covers both sports, softball comes first and baseball comes second.')}
<div class="pairlogos"><img src="logos/sb_softball.png" alt=""><img src="logos/sb_baseball.png" alt=""></div>
<p class="cap" style="text-align:center;font-size:10pt"><b>Softball first, baseball second</b><span>Shown at the same size.</span></p>
<h2>How to Apply It</h2>
<ul>
  <li>Use the softball glove emoji first and the baseball second when a heading covers both sports.</li>
  <li>Name softball before baseball in headings and labels that cover both.</li>
</ul>
<h2>The One Exception</h2>
<p>The association's legal name keeps its own order, exactly as written:</p>
<p class="callout"><b>Lawrence Township Junior Baseball Softball Association</b></p>
""")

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
  <div><table class="em"><tr class="cat"><td colspan="2">Programs</td></tr><tr><td class="g1">⚾</td><td>Baseball program. Not a generic sport anchor.</td></tr><tr><td class="g1">🥎</td><td>Softball program. Not a generic sport anchor.</td></tr><tr><td class="g1">⚡</td><td>Tee Ball program. Never 'energy', 'fast' or 'power'.</td></tr><tr class="cat"><td colspan="2">Callouts</td></tr><tr><td class="g1">🔴</td><td>Status: Not complete (checklists only). Otherwise a callout.</td></tr><tr><td class="g1">🔵</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟢</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟡</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">🟣</td><td>Callout. Not a status glyph.</td></tr><tr><td class="g1">⚪</td><td>Status: Not applicable (checklists only). Otherwise a callout.</td></tr><tr class="cat"><td colspan="2">Status</td></tr><tr><td class="g1">✅</td><td>Status: Complete (checklists).</td></tr><tr><td class="g1">❌</td><td>Not permitted, or cancelled.</td></tr><tr><td class="g1">⚠️</td><td>Alert. The required Status Card anchor on web pages.</td></tr><tr class="cat"><td colspan="2">Documents</td></tr><tr><td class="g1">📄</td><td>A document.</td></tr><tr><td class="g1">📋</td><td>A form or checklist.</td></tr><tr><td class="g1">📝</td><td>Registration or sign-up.</td></tr><tr><td class="g1">📑</td><td>A multi-document archive.</td></tr></table></div>
  <div><table class="em"><tr class="cat"><td colspan="2">Payment</td></tr><tr><td class="g1">💳</td><td>Online payment.</td></tr><tr><td class="g1">💵</td><td>Cash, or a fee amount.</td></tr><tr><td class="g1">🧾</td><td>Receipt or invoice.</td></tr><tr class="cat"><td colspan="2">Volunteers</td></tr><tr><td class="g1">🧢</td><td>Volunteer or coach.</td></tr><tr><td class="g1">🧤</td><td>Equipment. Winter gloves: Unicode has no baseball glove.</td></tr><tr><td class="g1">🤝</td><td>Sponsor or partnership.</td></tr><tr class="cat"><td colspan="2">Snack Shack</td></tr><tr><td class="g1">🌭</td><td>Snack Shack food.</td></tr><tr><td class="g1">🍿</td><td>Snack Shack snacks.</td></tr><tr><td class="g1">🥤</td><td>Snack Shack drinks.</td></tr><tr><td class="g1">🍦</td><td>Snack Shack treats.</td></tr><tr class="cat"><td colspan="2">Places and dates</td></tr><tr><td class="g1">📍</td><td>A specific field or address.</td></tr><tr><td class="g1">🗺️</td><td>Directions or division finder.</td></tr><tr><td class="g1">📅</td><td>A date or schedule.</td></tr><tr><td class="g1">🏟️</td><td>A field or complex.</td></tr><tr><td class="g1">⛳</td><td>An outdoor venue that is not a diamond.</td></tr><tr class="cat"><td colspan="2">Contact</td></tr><tr><td class="g1">📧</td><td>Email contact.</td></tr><tr><td class="g1">📢</td><td>Announcement.</td></tr><tr><td class="g1">🔗</td><td>External link.</td></tr></table></div>
</div>
""")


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
@font-face{font-family:'Varsity Team';src:url(../../fonts/licensed/VarsityTeam-Bold.otf)}
@font-face{font-family:'Cubano';src:url(../../fonts/licensed/Cubano-Regular.otf)}
@font-face{font-family:'Chomsky';src:url(../../fonts/Chomsky-Regular.otf)}
@font-face{font-family:'Arial Specimen';src:url(../../fonts/LiberationSans-Regular.ttf)}
@font-face{font-family:'Arial Specimen';font-weight:700;font-style:italic;src:url(../../fonts/LiberationSans-BoldItalic.ttf)}
@font-face{font-family:'Lato';font-weight:400;src:url(../../fonts/lato-latin-400-normal.woff2)}
@font-face{font-family:'Lato';font-weight:700;src:url(../../fonts/lato-latin-700-normal.woff2)}
@font-face{font-family:'Lato';font-weight:900;src:url(../../fonts/lato-latin-900-normal.woff2)}
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:'Lato',Arial,sans-serif;color:#2A2E33;font-size:10.5pt;line-height:1.45;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:8.5in;height:11in;position:relative;overflow:hidden;page-break-after:always;padding:.6in .7in .75in .7in;background:#fff}
.page:last-child{page-break-after:auto}
.pf{position:absolute;left:.7in;right:.7in;bottom:.35in;display:flex;justify-content:space-between;font-size:8pt;color:#5A616B;border-top:1px solid #D9DEE4;padding-top:.08in}
.kick{font-family:'League Spartan';font-weight:700;font-size:10pt;color:#CC0000;letter-spacing:.02em;margin-bottom:.04in}
h1{font-family:'League Spartan';font-weight:800;font-size:27pt;line-height:1.1;color:#000000;border-bottom:3px solid #FF0000;padding-bottom:.08in;margin-bottom:.12in}
h2{font-family:'League Spartan';font-weight:800;font-size:14pt;color:#000000;margin:.18in 0 .07in}
.intro{font-size:11pt;color:#2A2E33;margin-bottom:.1in}
p{margin-bottom:.07in}
ul{padding-left:.2in;margin-bottom:.05in}
li{margin-bottom:.04in}
ul.tight li{margin-bottom:.02in}
.note{font-size:8.5pt;color:#5A616B}
.callout{border-left:4px solid #FF0000;background:#F4F6F8;padding:.1in .14in;font-size:11pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:.35in}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:.18in}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:.16in}
.tile{display:flex;align-items:center;justify-content:center;border-radius:6px;position:relative;overflow:hidden}
.tile img{max-width:96%;max-height:96%;object-fit:contain}
.cap{font-size:8.5pt;line-height:1.25;margin-top:.05in}
.cap b{display:block;color:#000000;font-size:9pt}
.cap span{color:#5A616B}
.hero{display:flex;justify-content:center;align-items:center;padding:.2in;background:#fff;border:1px solid #D9DEE4;border-radius:6px;margin:.12in 0}
.tbl{width:100%;border-collapse:collapse;font-size:9.5pt}
.tbl th{background:#000000;color:#fff;text-align:left;padding:.06in .1in;font-weight:700}
.tbl td{padding:.06in .1in;border-bottom:1px solid #D9DEE4;vertical-align:middle}
.tbl.sm td,.tbl.sm th{padding:.035in .1in}
.tbl.tk2{font-size:8.2pt}
.tbl.tk2 td{padding:.034in .08in;vertical-align:top}
.tk{white-space:nowrap;font-weight:700;color:#000000}
.hx{font-family:Consolas,monospace;white-space:nowrap}
.dot{display:inline-block;width:.15in;height:.15in;border-radius:50%;vertical-align:-2px;margin-right:.04in}
.mut{color:#5A616B;font-size:8.5pt}
.csdemo{padding:.15in 0}
.csbox{display:inline-block;border:1px dashed #CC0000;padding:16px;background:#F4F6F8}
.swgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:.14in}
.swc{height:1.05in;border-radius:6px;padding:.08in;font-weight:700;font-size:9pt;display:flex;align-items:flex-end}
.swt{margin-top:.05in;font-size:8.5pt;line-height:1.25}
.swt b{display:block;font-family:Consolas,monospace;font-size:9.5pt;color:#000000}
.swt span{color:#5A616B}
.ct td{font-size:9pt;padding:.045in .1in}
.pv{padding:.05in .1in;border-radius:4px;font-weight:700;font-size:10pt;border:1px solid #D9DEE4}
.g{font-size:8pt;font-weight:700}
.g.ok{color:#15803D}.g.lg{color:#854D0E}.g.no{color:#CC0000}
.fontcard{border:1px solid #D9DEE4;border-radius:6px;padding:.08in .16in;margin-bottom:.09in}
.fl{font-family:'League Spartan';font-weight:700;color:#CC0000;font-size:9pt}
.fn{font-size:18pt;color:#000000;line-height:1.15}
.fs{font-size:12pt;color:#2A2E33;margin:.03in 0}
.fg{font-size:9pt;color:#5A616B;margin-bottom:.04in}
.fd{font-size:9pt;color:#2A2E33}
.pair{font-size:54pt;text-align:center;margin:.3in 0 .05in;font-family:'Noto Color Emoji'}
ul.big2 li{font-size:10.5pt;margin-bottom:.1in}
ul.big li{font-size:13pt;font-weight:700;color:#000000;margin-bottom:.07in}
.together{display:flex;gap:.15in;align-items:center;justify-content:space-between;border:1px solid #D9DEE4;border-radius:6px;padding:.12in .2in}
.tg{flex:1;text-align:center}
.em{width:100%;border-collapse:collapse;font-size:8.3pt}
.em td{padding:.012in .06in;border-bottom:1px solid #EDF0F3;vertical-align:middle}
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
.tocrow i{flex:1;border-bottom:1px dotted #B9C0C8;transform:translateY(-3px)}
.qgrid{display:grid;grid-template-columns:repeat(6,1fr);gap:.1in}
.qs div{height:.5in;border-radius:4px}
.qs b{display:block;font-size:8pt;color:#000000;margin-top:.03in;line-height:1.15}
.qs span{font-family:Consolas,monospace;font-size:8pt;color:#5A616B}
.coverpage{padding:0;background:#000000;color:#fff}
.cover{width:100%;height:100%;position:relative}
.cover .bar{position:absolute;top:0;left:0;right:0;height:.35in;background:#FF0000}
.coverlogo{position:absolute;top:1.5in;left:0;right:0;text-align:center}
.covertxt{position:absolute;left:.9in;right:.9in;bottom:1.0in}
.covertitle{font-family:'League Spartan';font-weight:800;font-size:44pt;line-height:1.05;border-bottom:4px solid #FF0000;padding-bottom:.14in;margin-bottom:.14in}
.coversub{font-size:16pt;font-family:'League Spartan';font-weight:400}
.coverorg{margin-top:.3in;font-size:11pt;color:#B9C0C8}
.coverver{margin-top:.04in;font-size:10pt;color:#B9C0C8}
"""

out = ['<!doctype html><html><head><meta charset="utf-8"><title>LTJBSA Brand Guidelines</title><style>' + CSS + "</style></head><body>"]
for i, (inner, cls, footer, style) in enumerate(pages, start=1):
    f = ""
    if footer:
        f = f'<div class="pf"><span>Lawrence Township Junior Baseball Softball Association (LTJBSA) &middot; Brand Guidelines</span><span>{i}</span></div>'
    out.append(f'<div class="page {cls}" style="{style}">{inner}{f}</div>')
out.append("</body></html>")
open(B + "/index.html", "w").write("\n".join(out))
print("pages", len(pages))
