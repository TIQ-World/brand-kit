"""Build social profile images, raster lockups and editable post templates.
Needs Pillow, fontTools and fonts/SpaceGrotesk-{Regular,SemiBold,Bold}.ttf (Google Fonts, SIL OFL; not committed).
Run from brand-kit/: python3 scripts/build_social.py
"""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FB = ROOT / "fonts/SpaceGrotesk-Bold.ttf"
FR = ROOT / "fonts/SpaceGrotesk-Regular.ttf"
FS = ROOT / "fonts/SpaceGrotesk-SemiBold.ttf"
INK, WHITE, ORANGE, SLATE = (0x1D, 0x1D, 0x1F), (255, 255, 255), (0xF3, 0x80, 0x26), (0x10, 0x13, 0x19)

tt = TTFont(FB); UPM = tt["head"].unitsPerEm; CAP = tt["OS/2"].sCapHeight
CM, HM = tt.getBestCmap(), tt["hmtx"]; GL = tt["glyf"]
TRACK = -0.01 * UPM

def _word_metrics():
    x, pos = 0, []
    for ch in "TIQWorld":
        g = CM[ord(ch)]; pos.append((ch, x)); x += HM[g][0] + TRACK
    width = x - TRACK
    x0 = HM[CM[ord("T")]][1]
    x1 = width - (HM[CM[ord("d")]][0] - GL["d"].xMax)
    return pos, x0, x1, -GL["Q"].yMin
POS, BX0, BX1, DESC = _word_metrics()

def symbol(color, h):
    im = Image.open(ROOT / f"logos/png/tiqworld-symbol-{color}-1024.png")
    return im.resize((round(h * im.width / im.height), h), Image.LANCZOS)

def lockup(mode, px_per_unit=0.4, symbol_only_word=False):
    """mode: color | on-dark | white | black. Mirrors scripts/build_wordmark.py geometry."""
    c1, c2, sym = {"color": (INK, ORANGE, "color"), "on-dark": (WHITE, ORANGE, "color"),
                   "white": (WHITE, WHITE, "white"), "black": (INK, INK, "black")}[mode]
    sh = 2.6 * CAP; sw = sh * 1904 / 1896; gap = 0.55 * CAP
    top, bottom = -CAP, DESC
    cy = top + CAP / 2; sy = cy - sh / 2
    y0, y1 = min(sy, top), max(sy + sh, bottom)
    x1 = sw + gap + (BX1 - BX0)
    W, H = round(x1 * px_per_unit), round((y1 - y0) * px_per_unit)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.alpha_composite(symbol(sym, round(sh * px_per_unit)), (0, round((sy - y0) * px_per_unit)))
    font = ImageFont.truetype(str(FB), round(UPM * px_per_unit)); d = ImageDraw.Draw(im)
    base = round((0 - y0) * px_per_unit); ox = (sw + gap - BX0) * px_per_unit
    for i, (ch, x) in enumerate(POS):
        d.text((ox + x * px_per_unit, base), ch, font=font, fill=(c1 if i < 3 else c2) + (255,), anchor="ls")
    return im

def fit_h(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
def fit_w(im, w): return im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)

# 1. Raster lockups
out = ROOT / "logos/wordmark/png"
for m in ("color", "on-dark", "white", "black"):
    big = lockup(m, 0.4)
    fit_w(big, 2400).save(out / f"tiqworld-lockup-horizontal-{m}-2400.png")
    fit_w(big, 800).save(out / f"tiqworld-lockup-horizontal-{m}-800.png")

# 2. Avatars (centre-safe for circular crops)
prof = ROOT / "social/profile"
def avatar(bg, sym, name, pad=0.2, size=1080):
    t = Image.new("RGBA", (size, size), bg + (255,)); s = round(size * (1 - 2 * pad)); fg = symbol(sym, s)
    t.alpha_composite(fg, ((size - fg.width) // 2, (size - fg.height) // 2)); t.convert("RGB").save(prof / name)
avatar(SLATE, "color", "avatar-dark-1080.png"); avatar(WHITE, "color", "avatar-light-1080.png"); avatar(ORANGE, "white", "avatar-orange-1080.png")

# 3. Banners
def banner(w, h, name, lock_h, tag_size, tag_x_ratio, show_tag=True, lock_x=None):
    im = Image.new("RGB", (w, h), SLATE); d = ImageDraw.Draw(im)
    d.rectangle([0, h - round(h * 0.035), w, h], fill=ORANGE)
    lk = fit_h(lockup("on-dark", 0.4), lock_h)
    lx = lock_x if lock_x is not None else round(w * tag_x_ratio)
    ly = (h - lk.height) // 2 - (round(tag_size * 0.9) if show_tag else 0)
    im.paste(lk, (lx, ly), lk)
    if show_tag:
        f = ImageFont.truetype(str(FR), tag_size)
        d.text((lx, ly + lk.height + round(tag_size * 0.7)), "The Digital Layer for Manufacturing Quality", font=f, fill=(0x94, 0x9C, 0xA8), anchor="lt")
    im.save(prof / name)
banner(1584, 396, "linkedin-personal-banner-1584x396.png", 96, 30, 0.30)       # left 25% is covered by the profile photo
banner(1128, 191, "linkedin-company-cover-1128x191.png", 56, 17, 0.0, lock_x=60)
banner(1500, 500, "x-header-1500x500.png", 110, 32, 0.25)

# 4. Editable SVG templates (use Space Grotesk; install it or the browser falls back to system-ui)
lk = (ROOT / "logos/wordmark/tiqworld-lockup-horizontal-color.svg").read_text()
lkd = (ROOT / "logos/wordmark/tiqworld-lockup-horizontal-on-dark.svg").read_text()
def inner(svg, x, y, w):
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1).split(); vw, vh = float(vb[2]), float(vb[3])
    body = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg.strip())
    body = re.sub(r"<title>.*?</title>", "", body, flags=re.S)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{w * vh / vw:.0f}" viewBox="{" ".join(vb)}">{body}</svg>'
FONT = 'font-family="Space Grotesk, system-ui, sans-serif"'
def card(name, w, h, dark, kind, margin=96):
    bg, fg, sub = ("#101319", "#E9EAEC", "#949CA8") if dark else ("#F5F5F7", "#1D1D1F", "#6E6E73")
    L = lkd if dark else lk; lw = 300 if w < 1100 else 280
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">', f"<title>TIQWorld {kind}, {w}x{h}</title>",
         f'<!-- Placeholders in [brackets]. Margin {margin}px. Font: Space Grotesk. Verified claims only (messaging/messaging.md). -->',
         f'<rect width="{w}" height="{h}" fill="{bg}"/>', f'<rect x="{margin}" y="{margin}" width="120" height="8" fill="#F38026"/>']
    if kind == "headline":
        s += [f'<text x="{margin}" y="{round(h*.36)}" {FONT} font-weight="700" font-size="{round(w*.088)}" fill="{fg}"><tspan x="{margin}">[Headline in two</tspan><tspan x="{margin}" dy="{round(w*.1)}">or three short lines]</tspan></text>',
              f'<text x="{margin}" y="{round(h*.74)}" {FONT} font-size="{round(w*.033)}" fill="{sub}">[One supporting line. Verified facts only.]</text>']
    elif kind == "cover":
        s += [f'<text x="{margin}" y="{round(h*.42)}" {FONT} font-weight="700" font-size="{round(w*.092)}" fill="{fg}"><tspan x="{margin}">[Carousel title</tspan><tspan x="{margin}" dy="{round(w*.105)}">in three lines]</tspan></text>',
              f'<text x="{margin}" y="{round(h*.75)}" {FONT} font-size="{round(w*.034)}" fill="{sub}">[Subtitle] · Swipe →</text>']
    elif kind == "content":
        s += [f'<text x="{margin}" y="{margin+130}" {FONT} font-weight="500" font-size="40" fill="#F38026">[01 / 05]</text>',
              f'<text x="{margin}" y="{margin+240}" {FONT} font-weight="700" font-size="76" fill="{fg}"><tspan x="{margin}">[Point in one</tspan><tspan x="{margin}" dy="90">short sentence]</tspan></text>',
              f'<text x="{margin}" y="{margin+520}" {FONT} font-size="42" fill="{sub}"><tspan x="{margin}">[Two or three lines of support.</tspan><tspan x="{margin}" dy="58">Plain words. No jargon for its own sake.]</tspan></text>']
    elif kind == "closing":
        s += [f'<text x="{margin}" y="{round(h*.40)}" {FONT} font-weight="700" font-size="84" fill="{fg}"><tspan x="{margin}">[One clear next step]</tspan></text>',
              f'<text x="{margin}" y="{round(h*.40)+90}" {FONT} font-size="42" fill="{sub}">[Where to go or who to contact]</text>',
              f'<text x="{margin}" y="{round(h*.40)+190}" {FONT} font-weight="600" font-size="44" fill="#F38026">tiqworld.com</text>']
    elif kind == "story":
        s += [f'<text x="{margin}" y="{round(h*.40)}" {FONT} font-weight="700" font-size="104" fill="{fg}"><tspan x="{margin}">[Headline,</tspan><tspan x="{margin}" dy="120">three lines</tspan><tspan x="{margin}" dy="120">at most]</tspan></text>',
              f'<text x="{margin}" y="{round(h*.68)}" {FONT} font-size="44" fill="{sub}">[Supporting line]</text>']
        lw = 340
    lh = lw * 0.285
    s.append(inner(L, w - margin - lw, h - margin - round(lh), lw))
    s.append("</svg>\n"); return "\n".join(s)
T = ROOT / "social/templates"
for f in list(T.glob("*.svg")): f.unlink()
(T / "post-square-dark.svg").write_text(card("a", 1080, 1080, True, "headline"))
(T / "post-square-light.svg").write_text(card("a", 1080, 1080, False, "headline"))
(T / "post-linkedin-landscape-light.svg").write_text(card("a", 1200, 627, False, "headline", margin=64))
(T / "post-linkedin-landscape-dark.svg").write_text(card("a", 1200, 627, True, "headline", margin=64))
(T / "carousel-1-cover.svg").write_text(card("a", 1080, 1350, True, "cover"))
(T / "carousel-2-content.svg").write_text(card("a", 1080, 1350, False, "content"))
(T / "carousel-3-closing.svg").write_text(card("a", 1080, 1350, True, "closing"))
(T / "story-dark.svg").write_text(card("a", 1080, 1920, True, "story", margin=96))
print("ok")
