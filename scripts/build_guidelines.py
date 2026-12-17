"""Generate guidelines.html (designed brand guidelines). Run from brand-kit/: python3 -I scripts/build_guidelines.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def cmyk(h):
    r, g, b = [v / 255 for v in rgb(h)]; k = 1 - max(r, g, b)
    if k == 1: return (0, 0, 0, 100)
    return tuple(round(v * 100) for v in ((1-r-k)/(1-k), (1-g-k)/(1-k), (1-b-k)/(1-k), k))
def lum(h):
    c = [v / 255 for v in rgb(h)]; c = [v/12.92 if v <= .03928 else ((v+.055)/1.055)**2.4 for v in c]
    return .2126*c[0] + .7152*c[1] + .0722*c[2]
def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)

PRIMARY = [("Brand Orange", "#F38026", "Logo and large graphic accents"),
           ("Copper 600", "#E06824", "Primary UI accent, buttons, focus"),
           ("Copper 700", "#C95616", "Hover and pressed"),
           ("Orange Text", "#B84A10", "Orange text on light surfaces")]
NEUTRAL = [("Ink", "#1D1D1F", "Text on light"), ("Canvas", "#F5F5F7", "Light page"), ("Surface", "#FFFFFF", "Cards"),
           ("Slate 950", "#101319", "Dark page"), ("Slate 900", "#181D25", "Dark cards"), ("Teal", "#0D9488", "Secondary accent")]

def swatch(n, h, use):
    r = rgb(h); c = cmyk(h); fg = "#1D1D1F" if cr(h, "#1D1D1F") > cr(h, "#FFFFFF") else "#FFFFFF"
    return (f'<div class="sw"><div class="chip" style="background:{h};color:{fg}"><b>{n}</b></div>'
            f'<dl><dt>HEX</dt><dd>{h}</dd><dt>RGB</dt><dd>{r[0]} {r[1]} {r[2]}</dd><dt>CMYK*</dt><dd>{c[0]} {c[1]} {c[2]} {c[3]}</dd></dl><p>{use}</p></div>')

pairs = [("Ink on Brand Orange", "#1D1D1F", "#F38026", "Use for orange buttons"),
         ("White on Brand Orange", "#FFFFFF", "#F38026", "Never"),
         ("White on Copper 600", "#FFFFFF", "#E06824", "Never for text"),
         ("Orange Text on white", "#B84A10", "#FFFFFF", "Body text OK"),
         ("Ink on Canvas", "#1D1D1F", "#F5F5F7", "Body text OK"),
         ("Brand Orange on Slate 950", "#F38026", "#101319", "Body text OK")]
def pair(n, fg, bg, note):
    v = cr(fg, bg); lvl = "AAA" if v >= 7 else "AA" if v >= 4.5 else "Large text only" if v >= 3 else "Fail"
    cls = "ok" if v >= 4.5 else "warn" if v >= 3 else "bad"
    return (f'<tr><td><span class="pp" style="background:{bg};color:{fg}">Aa</span> {n}</td><td>{v:.2f}:1</td>'
            f'<td class="{cls}">{lvl}</td><td>{note}</td></tr>')

L = "logos/wordmark/tiqworld-lockup-horizontal-color.svg"
LD = "logos/wordmark/tiqworld-lockup-horizontal-on-dark.svg"
SY = "logos/svg/tiqworld-symbol-color.svg"
html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TIQWorld Brand Guidelines</title>
<meta name="description" content="How to use the TIQWorld name, logo, colour, type, voice and imagery.">
<link rel="icon" href="logos/app-icons/favicon.ico"><link rel="stylesheet" href="tokens/tokens.css">
<style>
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--tiq-surface);color:var(--tiq-text);font:16px/26px var(--tiq-font-sans)}}
a{{color:var(--tiq-orange-text)}}
nav{{position:sticky;top:0;z-index:5;background:rgb(255 255 255/.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--tiq-border)}}
nav div{{max-width:1040px;margin:0 auto;padding:10px 16px;display:flex;gap:18px;align-items:center;overflow-x:auto;white-space:nowrap;font-size:14px}}
nav img{{height:28px}}nav a{{text-decoration:none;color:var(--tiq-text-secondary)}}nav a:hover{{color:var(--tiq-text)}}
.cover{{background:#101319;color:#E9EAEC;padding:96px 16px 80px}}.cover>div{{max-width:1040px;margin:0 auto}}
.cover img{{height:84px}}.cover h1{{font-size:56px;line-height:60px;margin:48px 0 12px;letter-spacing:-.01em}}
.cover p{{color:#949CA8;max-width:560px;margin:0}}.cover .bar{{width:120px;height:8px;background:#F38026;margin-top:40px}}
section{{max-width:1040px;margin:0 auto;padding:72px 16px 0}}
.num{{font:500 13px var(--tiq-font-mono);color:var(--tiq-orange-text)}}h2{{font-size:34px;line-height:40px;margin:4px 0 12px}}
h3{{font-size:20px;line-height:28px;margin:36px 0 8px}}p{{margin:0 0 14px}}.lead{{font-size:19px;line-height:30px;color:var(--tiq-text-secondary);max-width:720px}}
.g{{display:grid;gap:16px}}.g2{{grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}}.g4{{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}}
.box{{border:1px solid var(--tiq-border);border-radius:12px;overflow:hidden;background:var(--tiq-canvas)}}
.stage{{display:grid;place-items:center;padding:36px 20px;min-height:170px}}.cap{{padding:10px 14px;font-size:13px;line-height:18px;background:var(--tiq-surface);color:var(--tiq-text-secondary);border-top:1px solid var(--tiq-border)}}
.cap b{{color:var(--tiq-text)}}.dark{{background:#101319}}.org{{background:#F38026}}.white{{background:#fff}}
.clear{{position:relative;display:inline-block;border:1px dashed #E06824;background:repeating-linear-gradient(45deg,rgb(243 128 38/.10) 0 6px,transparent 6px 12px)}}
.clear .in{{background:#fff;outline:1px solid #E06824}}.clear img{{display:block;height:80px}}
.bad{{position:relative}}.bad .stage{{min-height:150px}}.bad .x{{position:absolute;top:8px;left:8px;background:#DD1313;color:#fff;border-radius:99px;font:700 13px/22px var(--tiq-font-sans);width:22px;height:22px;text-align:center}}
.sw .chip{{height:96px;border-radius:12px 12px 0 0;padding:12px;display:flex;align-items:flex-end}}
.sw{{border:1px solid var(--tiq-border);border-radius:12px;background:var(--tiq-surface)}}.sw dl{{display:grid;grid-template-columns:auto 1fr;gap:2px 12px;margin:10px 12px 4px;font:13px/20px var(--tiq-font-mono)}}
.sw dt{{color:var(--tiq-text-muted)}}.sw dd{{margin:0}}.sw p{{margin:0 12px 12px;font-size:13px;line-height:18px;color:var(--tiq-text-secondary)}}
table{{width:100%;border-collapse:collapse;font-size:14px;line-height:20px}}th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--tiq-border)}}th{{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--tiq-text-secondary)}}
.pp{{display:inline-block;width:34px;text-align:center;border-radius:6px;font-weight:700;margin-right:8px;border:1px solid var(--tiq-border)}}.ok{{color:#157E3C;font-weight:600}}.warn{{color:#986206;font-weight:600}}td.bad{{color:#DD1313;font-weight:600}}
.ratio{{display:flex;height:48px;border-radius:10px;overflow:hidden;font:600 13px/48px var(--tiq-font-mono)}}
.btn{{display:inline-block;padding:11px 20px;border-radius:8px;background:#E06824;color:#1D1D1F;font-weight:600;border:0;font-family:inherit;font-size:16px}}.btn.s{{background:transparent;border:1px solid rgb(0 0 0/.2);color:#1D1D1F}}
.type1{{font-size:64px;line-height:68px;font-weight:700;letter-spacing:-.01em}}
.dd{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.dd>div{{border-radius:12px;padding:18px;border:1px solid var(--tiq-border)}}.dd .y{{background:#F0FAF4}}.dd .n{{background:#FDF2F2}}
.dd h4{{margin:0 0 8px;font-size:13px;text-transform:uppercase;letter-spacing:.06em}}.dd ul{{margin:0;padding-left:18px}}.dd li{{margin-bottom:6px}}
footer{{max-width:1040px;margin:96px auto 0;padding:24px 16px 64px;border-top:1px solid var(--tiq-border);color:var(--tiq-text-secondary);font-size:14px}}
@media(max-width:640px){{.cover h1{{font-size:38px;line-height:42px}}.dd{{grid-template-columns:1fr}}.type1{{font-size:44px;line-height:48px}}}}
@media print{{nav{{display:none}}.cover{{-webkit-print-color-adjust:exact;print-color-adjust:exact;padding:48px 16px}}*{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}section{{break-inside:avoid-page;padding-top:40px}}}}
</style></head><body>
<nav><div><img src="{SY}" alt="TIQWorld"><a href="#brand">Brand</a><a href="#logo">Logo</a><a href="#colour">Colour</a><a href="#type">Typography</a><a href="#voice">Voice</a><a href="#imagery">Imagery</a><a href="#ui">Interface</a><a href="#status">Status</a><a href="voice.html">Voice</a><a href="social.html">Social kit</a><a href="assets.html">Asset library</a><a href="press.html">Press kit</a><a href="index.html">Overview</a></div></nav>
<header class="cover"><div><img src="{LD}" alt="TIQWorld"><h1>Brand Guidelines</h1>
<p>How to use the TIQWorld name, logo, colour, type, voice and imagery so everything we publish looks and sounds like one company.</p><div class="bar"></div>
<p style="margin-top:24px;font-size:14px">Version 1.1 · December 2026 · Draft for brand-owner approval</p></div></header>

<section id="brand"><div class="num">01</div><h2>Brand</h2>
<p class="lead">TIQWorld is a talent intelligence platform for manufacturing quality. It connects NDT professionals, training providers, manufacturers and recruiters.</p>
<div class="g g2"><div><h3>Tagline</h3><p style="font-size:26px;line-height:34px;font-weight:600;margin:0">The Digital Layer for Manufacturing Quality</p></div>
<div><h3>Mission</h3><p>Bridge the gap between skilled QA/QC talent and the organisations that need them.</p></div></div>
<h3>The name</h3><div class="dd"><div class="y"><h4 class="ok">Write</h4><ul><li><b>TIQWorld</b> in running text</li><li><b>tiqworld.com</b>, lowercase, for domain and email</li></ul></div>
<div class="n"><h4 style="color:#DD1313">Never write</h4><ul><li>Tiqworld, TiqWorld</li><li>TIQ World, TIQ-World</li><li>TIQWORLD</li></ul></div></div>
<p style="margin-top:14px;color:var(--tiq-text-secondary);font-size:14px">Exception: a logo file that contains lettering is used as supplied.</p></section>

<section id="logo"><div class="num">02</div><h2>Logo</h2>
<p class="lead">The symbol is a globe with an orbit, a node and a forward arrow: talent moving across a connected world. The primary logo pairs it with the wordmark.</p>
<h3>Primary logo: horizontal lockup</h3><div class="g g2">
<div class="box"><div class="stage white"><img src="{L}" height="72" alt="TIQWorld"></div><div class="cap"><b>Colour</b> · white or light grey backgrounds</div></div>
<div class="box"><div class="stage dark"><img src="{LD}" height="72" alt="TIQWorld"></div><div class="cap"><b>On dark</b> · Slate 950 or other dark backgrounds</div></div>
<div class="box"><div class="stage org"><img src="logos/wordmark/tiqworld-lockup-horizontal-white.svg" height="72" alt="TIQWorld"></div><div class="cap"><b>White</b> · Brand Orange, photos with a dark overlay</div></div>
<div class="box"><div class="stage white"><img src="logos/wordmark/tiqworld-lockup-horizontal-black.svg" height="72" alt="TIQWorld"></div><div class="cap"><b>Black</b> · one-colour print only</div></div></div>
<h3>Symbol and wordmark</h3><div class="g g4">
<div class="box"><div class="stage white"><img src="{SY}" height="80" alt=""></div><div class="cap"><b>Symbol</b> · avatars, favicons, tight square spaces</div></div>
<div class="box"><div class="stage white"><img src="logos/wordmark/tiqworld-wordmark-color.svg" height="34" alt=""></div><div class="cap"><b>Wordmark</b> · lettering only, where the symbol already appears</div></div>
<div class="box"><div class="stage" style="background:#fff"><img src="logos/app-icons/app-icon-dark-1024.png" height="84" style="border-radius:20px" alt=""></div><div class="cap"><b>App icon</b> · platforms apply their own mask</div></div></div>
<h3>Clear space</h3><p>Keep a margin on every side equal to the height of the capital "T" in the wordmark. Nothing else enters this zone.</p>
<div class="box"><div class="stage white"><div class="clear" style="padding:31px"><div class="in"><img src="{L}" alt="TIQWorld"></div></div></div><div class="cap"><b>x</b> = cap height of "T". For the symbol alone, x = 25% of its width.</div></div>
<h3>Minimum size</h3><p>Lockup: <b>96 px</b> wide on screen, <b>25 mm</b> in print. Symbol: <b>24 px</b>, <b>8 mm</b>. Below that, use the favicon.</p>
<h3>Misuse</h3><div class="g g4">
<div class="box bad"><span class="x">✕</span><div class="stage white"><img src="{L}" height="38" style="transform:scaleX(1.35)" alt=""></div><div class="cap">Don't stretch or squash</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage white"><img src="{L}" height="50" style="transform:rotate(-12deg)" alt=""></div><div class="cap">Don't rotate</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage white"><img src="{L}" height="50" style="filter:hue-rotate(200deg)" alt=""></div><div class="cap">Don't recolour</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage white"><img src="{L}" height="50" style="filter:drop-shadow(4px 6px 3px rgb(0 0 0/.5))" alt=""></div><div class="cap">Don't add shadows or effects</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage org"><img src="{L}" height="50" alt=""></div><div class="cap">Don't put the colour logo on orange</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage" style="background:linear-gradient(135deg,#E06824,#DD1313)"><img src="{SY}" height="60" alt=""></div><div class="cap">Don't use busy or clashing backgrounds</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage white"><span style="font:700 34px var(--tiq-font-sans);letter-spacing:.04em">TIQ WORLD</span></div><div class="cap">Don't retype the name as a logo</div></div>
<div class="box bad"><span class="x">✕</span><div class="stage white"><img src="logos/product/careerlink-by-tiqworld.png" height="40" style="background:#101319;padding:6px 10px;border-radius:6px" alt=""></div><div class="cap">Don't use the CareerLink lockup as the TIQWorld logo</div></div></div>
</section>

<section id="colour"><div class="num">03</div><h2>Colour</h2>
<p class="lead">Two oranges, on purpose. Brand Orange identifies the company in the logo. Copper carries the interface, because it is tuned for screens and states.</p>
<h3>Primary</h3><div class="g g4">{"".join(swatch(*s) for s in PRIMARY)}</div>
<h3>Neutrals and secondary</h3><div class="g g4">{"".join(swatch(*s) for s in NEUTRAL)}</div>
<p style="font-size:13px;color:var(--tiq-text-secondary);margin-top:10px">*CMYK values are a simple conversion for reference. Orange is out of gamut in some print processes: proof it, and use Pantone or your printer's match for brand-critical work.</p>
<h3>Proportion</h3><div class="ratio"><div style="flex:60;background:#F5F5F7;color:#1D1D1F;padding-left:12px">60% surface</div><div style="flex:30;background:#1D1D1F;color:#fff;padding-left:12px">30% text and borders</div><div style="flex:10;background:#F38026;color:#1D1D1F;padding-left:6px">&lt;10%</div></div>
<p style="margin-top:10px">Orange is for the one thing you want noticed.</p>
<h3>Accessibility</h3><p>Measured WCAG 2.x contrast. Body text needs 4.5:1; large text and UI shapes need 3:1.</p>
<table><thead><tr><th>Pair</th><th>Ratio</th><th>Level</th><th>Rule</th></tr></thead><tbody>{"".join(pair(*p) for p in pairs)}</tbody></table>
<p style="margin-top:12px"><b>The key rule:</b> text on orange is dark, never white.</p></section>

<section id="type"><div class="num">04</div><h2>Typography</h2>
<p class="lead">One family for everything, plus a monospace for data. Both are free, open-source Google Fonts.</p>
<div class="box"><div class="stage white" style="place-items:start;padding:32px"><div class="type1">Space Grotesk</div><div style="font-size:26px;line-height:34px;color:var(--tiq-text-secondary)">Aa Bb Cc Dd Ee Ff Gg 0123456789</div></div><div class="cap"><b>Space Grotesk</b> · 400 Regular, 500 Medium, 600 Semibold, 700 Bold · headings, body, UI</div></div>
<div class="box" style="margin-top:16px"><div class="stage white" style="place-items:start;padding:24px 32px"><div class="mono" style="font-size:24px">JetBrains Mono · TIQ-2026-0042 · 1,250.00</div></div><div class="cap"><b>JetBrains Mono</b> · code, IDs, numeric tables</div></div>
<h3>Scale</h3><table><thead><tr><th>Style</th><th>Size / line</th><th>Weight</th><th>Sample</th></tr></thead><tbody>
<tr><td>Display</td><td>48 / 52</td><td>700</td><td style="font:700 48px/52px var(--tiq-font-sans)">Verified talent</td></tr>
<tr><td>H1</td><td>36 / 40</td><td>700</td><td style="font:700 36px/40px var(--tiq-font-sans)">Jobs for NDT</td></tr>
<tr><td>H2</td><td>28 / 34</td><td>600</td><td style="font:600 28px/34px var(--tiq-font-sans)">Training programmes</td></tr>
<tr><td>H3</td><td>20 / 28</td><td>600</td><td style="font:600 20px/28px var(--tiq-font-sans)">Assessment results</td></tr>
<tr><td>Body</td><td>16 / 24</td><td>400</td><td>Create and publish a job posting.</td></tr>
<tr><td>Small</td><td>14 / 20</td><td>400–500</td><td style="font-size:14px">Updated 2 hours ago</td></tr>
<tr><td>Caption</td><td>12 / 16</td><td>500</td><td style="font:500 12px/16px var(--tiq-font-sans)">Beta</td></tr></tbody></table>
<p style="margin-top:12px">Fallback: <span class="mono">system-ui, sans-serif</span>. Headings in sentence case. Left-align text. Keep lines under about 75 characters.</p></section>

<section id="voice"><div class="num">05</div><h2>Voice</h2>
<p class="lead">Precise, plain, honest about stage. We write for engineers and inspectors who distrust hype.</p>
<div class="dd"><div class="y"><h4 class="ok">We</h4><ul><li>State what the product does today</li><li>Use short sentences and plain words</li><li>Label beta features as beta</li><li>Use only verified claims</li></ul></div>
<div class="n"><h4 style="color:#DD1313">We don't</h4><ul><li>Promise features that are not live</li><li>Use buzzwords or superlatives ("premier", "the only")</li><li>Invent statistics, clients, testimonials or prices</li><li>Call AI autonomous or infallible</li></ul></div></div>
<h3>Example</h3><div class="dd"><div class="y"><h4 class="ok">On brand</h4>Create a job posting, review applicants and hire. Complete your organisation verification first.</div>
<div class="n"><h4 style="color:#DD1313">Off brand</h4>Revolutionise your hiring with the world's most trusted AI-powered talent platform!</div></div>
<p style="margin-top:14px">Taglines, boilerplate and the full "never say" list: <a href="https://github.com/TIQ-World/brand-kit/blob/main/messaging/messaging.md">messaging.md</a>.</p></section>

<section id="imagery"><div class="num">06</div><h2>Imagery</h2>
<p class="lead">Show the real work and the real product.</p>
<div class="dd"><div class="y"><h4 class="ok">Use</h4><ul><li>Product screenshots with demo data only</li><li>Photos of NDT and QA/QC work that we own or hold a licence for</li><li>Graphics built from the symbol and colour tokens</li><li>Natural light, true colour, tight crops on hands and equipment</li></ul></div>
<div class="n"><h4 style="color:#DD1313">Avoid</h4><ul><li>AI-generated images that contain text or documents</li><li>Invented dashboards or numbers</li><li>Client, partner, IITM or CNDE logos without written permission</li><li>Stock clichés and heavy filters; orange overlays</li></ul></div></div>
<p style="margin-top:14px">Text over photos: Slate 950 overlay at up to 60%. Screenshots: light theme, 12 px corners, soft shadow.</p></section>

<section id="ui"><div class="num">07</div><h2>Interface</h2>
<p class="lead">Calm and structured. Neutral surfaces, hairline borders, one clear action per view.</p>
<div class="g g2"><div class="box"><div class="stage" style="background:#F5F5F7;gap:14px;display:flex;flex-wrap:wrap"><span class="btn">Post a job</span><span class="btn s">Save draft</span></div><div class="cap"><b>Buttons</b> · fill Copper 600, text Ink, radius 8 px. One primary per view.</div></div>
<div class="box"><div class="stage" style="background:#F5F5F7"><div style="background:#fff;border:1px solid rgb(0 0 0/.06);border-radius:12px;padding:18px;box-shadow:0 1px 3px rgb(0 0 0/.06);width:100%"><b>UT Level II Inspector</b><div style="color:#6E6E73;font-size:14px">Chennai · Full time</div><div style="margin-top:8px"><span style="background:rgb(13 148 136/.12);color:#0E7C6F;border-radius:99px;padding:2px 10px;font-size:12px;font-weight:600">Active</span></div></div></div><div class="cap"><b>Cards</b> · white on Canvas, hairline border, soft shadow</div></div></div>
<p style="margin-top:14px">Light and dark themes share one layout. Never hard-code colours in code: use <a href="tokens/tokens.css">tokens.css</a> or the Tailwind preset.</p></section>

<section id="status"><div class="num">08</div><h2>Status and open items</h2>
<p class="lead">This is a draft built from the live product and the existing logo master. These need the brand owner.</p>
<table><tbody>
<tr><td><b>1</b></td><td>Approve the logo set. Variants are derived from the existing master mark.</td></tr>
<tr><td><b>2</b></td><td>Review the wordmark and lockup (kerning, symbol size) before first print use.</td></tr>
<tr><td><b>3</b></td><td>Confirm the default marketing theme. The product has light and dark themes.</td></tr>
<tr><td><b>4</b></td><td>Confirm the Brand Orange / Copper split is intentional.</td></tr>
<tr><td><b>5</b></td><td>Confirm the tagline; "Human Intelligence + AI" also appears on the site.</td></tr>
<tr><td><b>6</b></td><td>Get written permission for any IITM or CNDE mark, then add the incubation lockup rules.</td></tr></tbody></table></section>

<footer>TIQWorld Brand Guidelines v1.1 · <a href="index.html">Download assets</a> · <a href="https://github.com/TIQ-World/brand-kit">Source</a> · <span class="mono">support@tiqworld.com</span><br>To save as PDF, use your browser's Print command.</footer>
</body></html>'''
(ROOT / "guidelines.html").write_text(html)
print("ok", len(html))
