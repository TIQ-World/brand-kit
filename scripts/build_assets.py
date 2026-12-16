"""Derive logo variants from the master mark. Run: python3 -I scripts/build_assets.py (from brand-kit/)."""
import re, shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
MASTER_SVG = ROOT / "logos/source/tiqworld-symbol-master.svg"
MASTER_PNG = ROOT / "logos/source/tiqworld-symbol-master.png"
ORANGE, DEEP = "#F38026", "#D77426"

src = MASTER_SVG.read_text()
paths = re.findall(r"<path .*?/>", src, flags=re.S)
body = [p for p in paths if "#F38026" in p or "#D77426" in p]
cut = [p for p in paths if "#FEFEFE" in p]
VB = 'viewBox="0 0 1904 1896"'

def recolor(p, c):
    return re.sub(r'fill="#[0-9A-Fa-f]{6}"', f'fill="{c}"', p)

def svg_flat(color):
    """Single-colour symbol with true transparent cut-outs (mask)."""
    cuts = "\n".join(recolor(p, "#000") for p in cut)
    shape = "\n".join(recolor(p, color) for p in body)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {VB} width="1904" height="1896">\n'
            f'<title>TIQWorld symbol</title>\n<defs><mask id="c" maskUnits="userSpaceOnUse" x="0" y="0" width="1904" height="1896">'
            f'<rect width="1904" height="1896" fill="#fff"/>\n{cuts}\n</mask></defs>\n<g mask="url(#c)">\n{shape}\n</g></svg>\n')

def svg_color():
    cuts = "\n".join(recolor(p, "#000") for p in cut)
    shape = "\n".join(body)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {VB} width="1904" height="1896">\n'
            f'<title>TIQWorld symbol</title>\n<defs><mask id="c" maskUnits="userSpaceOnUse" x="0" y="0" width="1904" height="1896">'
            f'<rect width="1904" height="1896" fill="#fff"/>\n{cuts}\n</mask></defs>\n<g mask="url(#c)">\n{shape}\n</g></svg>\n')

out = ROOT / "logos/svg"
(out / "tiqworld-symbol-color.svg").write_text(svg_color())
(out / "tiqworld-symbol-black.svg").write_text(svg_flat("#1D1D1F"))
(out / "tiqworld-symbol-white.svg").write_text(svg_flat("#FFFFFF"))

# Rasters from the master PNG: white -> alpha, then recolour.
im = Image.open(MASTER_PNG).convert("RGBA")
px = im.load(); w, h = im.size
alpha = Image.new("L", im.size)
ap = alpha.load()
for y in range(h):
    for x in range(w):
        r, g, b, a = px[x, y]
        # orange pixels have low blue; white has high blue
        ap[x, y] = int(a * max(0.0, min(1.0, (255 - b) / 200.0)))
def tint(rgb):
    t = Image.new("RGBA", im.size, rgb + (0,)); t.putalpha(alpha); return t
variants = {"color": tint((0xF3, 0x80, 0x26)), "black": tint((0x1D, 0x1D, 0x1F)), "white": tint((255, 255, 255))}
png = ROOT / "logos/png"
for name, img in variants.items():
    for size in (1024, 512, 256, 128):
        img.resize((size, round(size * h / w)), Image.LANCZOS).save(png / f"tiqworld-symbol-{name}-{size}.png")
# App-icon / favicon: symbol on rounded-free square tiles (platforms apply their own masks)
def tile(bg, fg_img, size, pad=0.18):
    t = Image.new("RGBA", (size, size), bg)
    s = int(size * (1 - 2 * pad)); fg = fg_img.resize((s, round(s * h / w)), Image.LANCZOS)
    t.alpha_composite(fg, ((size - s) // 2, (size - fg.size[1]) // 2)); return t
icons = ROOT / "logos/app-icons"; icons.mkdir(exist_ok=True)
tile((255, 255, 255, 255), variants["color"], 1024).save(icons / "app-icon-light-1024.png")
tile((0x0F, 0x14, 0x1C, 255), variants["color"], 1024).save(icons / "app-icon-dark-1024.png")
tile((0xF3, 0x80, 0x26, 255), variants["white"], 1024).save(icons / "app-icon-orange-1024.png")
fav = tile((0, 0, 0, 0), variants["color"], 256, pad=0.04)
fav.save(icons / "favicon-256.png")
fav.save(icons / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 64), (64, 64)] if False else [(16, 16), (32, 32), (48, 48), (64, 64)])
print("ok")
