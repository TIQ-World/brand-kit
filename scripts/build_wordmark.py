"""Build the TIQWorld wordmark and horizontal lockup as outlined SVG (no font needed to display).
Needs fontTools and fonts/SpaceGrotesk-Bold.ttf (get it from Google Fonts, SIL OFL; not committed).
Run from brand-kit/:  python3 scripts/build_wordmark.py
"""
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
FONT = TTFont(ROOT / "fonts/SpaceGrotesk-Bold.ttf")
GS, CMAP, HMTX = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["hmtx"]
UPM = FONT["head"].unitsPerEm
CAP = FONT["OS/2"].sCapHeight
TRACK = -0.01 * UPM          # tighten 1%
ORANGE, INK, WHITE = "#F38026", "#1D1D1F", "#FFFFFF"

def outline(text, x0=0):
    """Return list of (char, svg path d) in font units, y flipped, baseline y=0."""
    out, x = [], x0
    for ch in text:
        g = CMAP[ord(ch)]
        pen = SVGPathPen(GS)
        GS[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        out.append((ch, pen.getCommands()))
        x += HMTX[g][0] + TRACK
    return out, x - TRACK

glyphs, width = outline("TIQWorld")
# left side bearing of T and right of d for tight bounds
lsb = HMTX[CMAP[ord("T")]][1]
bounds_x0 = lsb
bounds_x1 = width - (HMTX[CMAP[ord("d")]][0] - FONT["glyf"]["d"].xMax)
desc = -FONT["glyf"]["Q"].yMin  # Q tail below baseline
top, bottom = -CAP, desc

def word_group(c_tiq, c_world):
    ps = []
    for i, (ch, d) in enumerate(glyphs):
        c = c_tiq if i < 3 else c_world
        ps.append(f'<path fill="{c}" d="{d}"/>')
    return "\n".join(ps)

PAD = 0.0
def wordmark_svg(c1, c2):
    vb = f"{bounds_x0:.0f} {top:.0f} {bounds_x1 - bounds_x0:.0f} {bottom - top:.0f}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="TIQWorld">\n'
            f'<title>TIQWorld</title>\n{word_group(c1, c2)}\n</svg>\n')

# symbol
msrc = (ROOT / "logos/source/tiqworld-symbol-master.svg").read_text()
paths = re.findall(r"<path .*?/>", msrc, flags=re.S)
body = [p for p in paths if "#F38026" in p or "#D77426" in p]
cut = [re.sub(r'fill="#[0-9A-Fa-f]{6}"', 'fill="#000"', p) for p in paths if "#FEFEFE" in p]

def symbol_group(color, uid):
    shape = "\n".join(re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{color}"', p) for p in body) if color else "\n".join(body)
    return (f'<mask id="{uid}" maskUnits="userSpaceOnUse" x="0" y="0" width="1904" height="1896">'
            f'<rect width="1904" height="1896" fill="#fff"/>{"".join(cut)}</mask>'
            f'<g mask="url(#{uid})">{shape}</g>')

def lockup_svg(c_sym, c1, c2):
    # symbol height = 2.6 x cap height, vertically centred on the cap-height band
    sh = 2.6 * CAP; s = sh / 1896; sw = 1904 * s
    gap = 0.55 * CAP
    cy = top + CAP / 2
    sy = cy - sh / 2
    wx = sw + gap - bounds_x0
    x1 = sw + gap + (bounds_x1 - bounds_x0)
    y0 = min(sy, top); y1 = max(sy + sh, bottom)
    vb = f"0 {y0:.0f} {x1:.0f} {y1 - y0:.0f}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="TIQWorld">\n<title>TIQWorld</title>\n'
            f'<g transform="translate(0,{sy:.1f}) scale({s:.5f})">{symbol_group(c_sym, "m")}</g>\n'
            f'<g transform="translate({wx:.1f},0)">\n{word_group(c1, c2)}\n</g>\n</svg>\n')

d = ROOT / "logos/wordmark"
V = {  # name: (symbol, TIQ, World)
    "color":    (None,  INK,   ORANGE),   # light backgrounds
    "on-dark":  (None,  WHITE, ORANGE),   # dark backgrounds
    "white":    (WHITE, WHITE, WHITE),
    "black":    (INK,   INK,   INK),
}
for n, (cs, c1, c2) in V.items():
    (d / f"tiqworld-wordmark-{n}.svg").write_text(wordmark_svg(c1, c2))
    (d / f"tiqworld-lockup-horizontal-{n}.svg").write_text(lockup_svg(cs, c1, c2))
print("ok", len(glyphs))
