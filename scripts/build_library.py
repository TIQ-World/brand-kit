#!/usr/bin/env python3
"""Generate assets.html, the searchable brand asset library, from the files on disk.

Run from anywhere:  python3 scripts/build_library.py
Needs Pillow (dimensions of PNGs). SVG sizes come from the viewBox.
"""
import html
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PAGES = "https://tiq-world.github.io/brand-kit/"

# (category id, label, blurb, glob patterns, preview background)
CATS = [
    ("logo", "Logos", "Symbol and horizontal lockup. Use the colour set on light and the on-dark set on dark.",
     ["logos/svg/*.svg", "logos/wordmark/*.svg", "logos/png/*.png", "logos/wordmark/png/*.png", "logos/source/*"], None),
    ("icon", "App icons", "Square icons for apps, favicons and store listings.", ["logos/app-icons/*"], None),
    ("social", "Social profiles", "Avatars, banners and covers at platform sizes.", ["social/profile/*"], None),
    ("template", "Post templates", "Editable SVG templates. Replace the placeholder text and export to PNG.", ["social/templates/*.svg"], None),
    ("token", "Design tokens", "Colour, type and spacing as JSON, CSS and a Tailwind preset.", ["tokens/*"], "doc"),
    ("doc", "Documents", "Guidelines, messaging and rules for imagery and video.",
     ["guidelines/*.md", "messaging/*.md", "imagery/*.md", "video/*.md", "templates/*.html"], "doc"),
    ("product", "Product marks", "Marks for products. These are not the TIQWorld logo.", ["logos/product/*"], None),
]

NAMES = {
    "tiqworld-symbol-color": "Symbol, full colour", "tiqworld-symbol-white": "Symbol, white",
    "tiqworld-symbol-black": "Symbol, black", "tiqworld-symbol-master": "Symbol master (source)",
    "tiqworld-lockup-horizontal-color": "Horizontal lockup, colour", "tiqworld-lockup-horizontal-on-dark": "Horizontal lockup, on dark",
    "tiqworld-lockup-horizontal-white": "Horizontal lockup, white", "tiqworld-lockup-horizontal-black": "Horizontal lockup, black",
    "tiqworld-wordmark-color": "Wordmark, colour", "tiqworld-wordmark-on-dark": "Wordmark, on dark",
    "tiqworld-wordmark-white": "Wordmark, white", "tiqworld-wordmark-black": "Wordmark, black",
    "app-icon-dark-1024": "App icon, dark", "app-icon-light-1024": "App icon, light", "app-icon-orange-1024": "App icon, orange",
    "favicon-256": "Favicon PNG", "favicon": "Favicon ICO",
    "avatar-dark-1080": "Avatar, dark", "avatar-light-1080": "Avatar, light", "avatar-orange-1080": "Avatar, orange",
    "linkedin-company-cover-1128x191": "LinkedIn company cover", "linkedin-personal-banner-1584x396": "LinkedIn personal banner",
    "x-header-1500x500": "X header", "careerlink-by-tiqworld": "CareerLink by TIQWorld",
    "post-square-dark": "Square post, dark", "post-square-light": "Square post, light",
    "post-linkedin-landscape-dark": "LinkedIn landscape post, dark", "post-linkedin-landscape-light": "LinkedIn landscape post, light",
    "carousel-1-cover": "Carousel 1, cover", "carousel-2-content": "Carousel 2, content", "carousel-3-closing": "Carousel 3, closing",
    "story-dark": "Story, dark",
    "tokens": "Design tokens", "tailwind.preset": "Tailwind preset", "brand-guidelines": "Brand guidelines (markdown)",
    "messaging": "Messaging", "README": "README", "email-signature": "Email signature",
}


def human(n):
    return f"{n/1024:.0f} KB" if n < 1024 * 1024 else f"{n/1024/1024:.1f} MB"


def dims(p):
    if p.suffix == ".png":
        w, h = Image.open(p).size
        return f"{w} × {h}"
    if p.suffix == ".svg":
        m = re.search(r'viewBox="[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)"', p.read_text(encoding="utf-8")[:1500])
        if m:
            return f"{float(m.group(1)):g} × {float(m.group(2)):g} (vector)"
        return "vector"
    return ""


def title(p):
    s = p.stem
    base = re.sub(r"-(\d+)$", "", s) if p.suffix == ".png" and re.search(r"-\d+$", s) and s not in NAMES else s
    t = NAMES.get(s) or NAMES.get(base) or s.replace("-", " ")
    if p.suffix == ".png" and re.search(r"-(\d+)$", s) and s not in NAMES:
        t += f", {re.search(r'-(\d+)$', s).group(1)} px"
    if p.parent.name == "tokens":
        t = {"tokens.json": "Tokens, JSON", "tokens.css": "Tokens, CSS", "tailwind.preset.cjs": "Tailwind preset"}.get(p.name, t)
    if p.parent.name in ("imagery", "video") and p.name == "README.md":
        t = f"{p.parent.name.title()} rules"
    return t


def card(cat, p, bg):
    rel = p.relative_to(ROOT).as_posix()
    ext = p.suffix.lstrip(".").upper()
    info = " · ".join(x for x in (ext, dims(p), human(p.stat().st_size)) if x)
    if p.suffix in (".png", ".svg", ".ico"):
        # dark artwork gets a dark stage so white logos stay visible
        dark = any(k in p.name for k in ("white", "on-dark", "-dark"))
        stage = "dk" if dark else "lt"
        prev = f'<img src="{rel}" alt="{html.escape(title(p))}" loading="lazy">'
    else:
        stage, prev = "dc", f'<span class="ext">{ext}</span>'
    key = html.escape(f"{title(p)} {rel} {cat} {ext}".lower())
    return (
        f'<article class="asset" data-cat="{cat}" data-k="{key}"><div class="pv {stage}">{prev}</div>'
        f'<div class="meta"><b>{html.escape(title(p))}</b><span class="path">{rel}</span><span class="info">{info}</span>'
        f'<div class="act"><a class="dl" href="{rel}" download>Download</a>'
        f'<button type="button" data-url="{PAGES}{rel}">Copy link</button></div></div></article>'
    )


def main():
    seen, sections, total = set(), [], 0
    for cid, label, blurb, pats, bg in CATS:
        files = []
        for pat in pats:
            for p in sorted(ROOT.glob(pat)):
                if p.is_file() and p not in seen and "node_modules" not in p.parts:
                    seen.add(p)
                    files.append(p)
        if not files:
            continue
        total += len(files)
        cards = "".join(card(cid, p, bg) for p in files)
        sections.append(
            f'<section class="cat" data-cat="{cid}" id="{cid}"><h2>{label} <span class="n">{len(files)}</span></h2>'
            f'<p class="lead">{blurb}</p><div class="grid">{cards}</div></section>'
        )
    chips = '<button class="chip on" data-f="all">All</button>' + "".join(
        f'<button class="chip" data-f="{c[0]}">{c[1]}</button>' for c in CATS if any(s.startswith(f'<section class="cat" data-cat="{c[0]}"') for s in sections)
    )
    page = PAGE.replace("{{CHIPS}}", chips).replace("{{SECTIONS}}", "\n".join(sections)).replace("{{TOTAL}}", str(total))
    (ROOT / "assets.html").write_text(page, encoding="utf-8")
    print(f"assets.html: {total} assets in {len(sections)} categories")


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TIQWorld Brand Asset Library</title><meta name="description" content="Every TIQWorld brand file in one place: logos, app icons, social profiles, post templates, tokens and documents. Preview, download or copy a link.">
<link rel="icon" href="logos/app-icons/favicon.ico"><link rel="stylesheet" href="tokens/tokens.css"><link rel="stylesheet" href="site.css">
<style>
[hidden]{display:none!important}
.tools{position:sticky;top:49px;z-index:4;background:rgb(255 255 255/.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--tiq-border)}
.tools>div{max-width:1040px;margin:0 auto;padding:12px 16px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.tools input{flex:1 1 220px;min-width:0;font:inherit;font-size:15px;padding:9px 12px;border:1px solid var(--tiq-border);border-radius:10px;background:#fff;color:var(--tiq-text)}
.chips{display:flex;gap:6px;flex-wrap:wrap}.chip{font:inherit;font-size:13px;line-height:20px;padding:5px 12px;border-radius:999px;border:1px solid var(--tiq-border);background:#fff;color:var(--tiq-text-secondary);cursor:pointer}
.chip.on{background:#1D1D1F;border-color:#1D1D1F;color:#fff}.chip:focus-visible,button:focus-visible,.dl:focus-visible,.tools input:focus-visible{outline:2px solid #B84A10;outline-offset:2px}
.count{font-size:13px;color:var(--tiq-text-secondary);margin-left:auto}
.cat h2 .n{font:500 13px var(--tiq-font-mono);color:var(--tiq-text-muted);vertical-align:middle;margin-left:6px}
.cat{padding-top:44px}.cat .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}
.asset{border:1px solid var(--tiq-border);border-radius:12px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.pv{height:160px;display:grid;place-items:center;padding:16px}.pv img{max-width:100%;max-height:100%;object-fit:contain;display:block}
.pv.lt{background:#fff;background-image:linear-gradient(45deg,#f3f3f5 25%,transparent 25%,transparent 75%,#f3f3f5 75%),linear-gradient(45deg,#f3f3f5 25%,transparent 25%,transparent 75%,#f3f3f5 75%);background-size:16px 16px;background-position:0 0,8px 8px}
.pv.dk{background:#101319}.pv.dc{background:var(--tiq-canvas)}.ext{font:600 22px var(--tiq-font-mono);color:var(--tiq-text-secondary);letter-spacing:.04em}
.meta{padding:12px 14px 14px;display:flex;flex-direction:column;gap:2px;border-top:1px solid var(--tiq-border);flex:1}
.meta b{font-size:15px;line-height:22px}.path{font:12px/16px var(--tiq-font-mono);color:var(--tiq-text-muted);word-break:break-all}.info{font-size:12px;line-height:18px;color:var(--tiq-text-secondary)}
.act{display:flex;gap:8px;margin-top:auto;padding-top:10px}.act>*{flex:1;text-align:center;font:inherit;font-size:13px;line-height:20px;padding:6px 8px;border-radius:8px;cursor:pointer;text-decoration:none}
.dl{background:#F38026;color:#1D1D1F;font-weight:600;border:1px solid #F38026}.act button{background:#fff;color:var(--tiq-text);border:1px solid var(--tiq-border)}
.none{display:none;padding:56px 16px 0;max-width:1040px;margin:0 auto;color:var(--tiq-text-secondary)}
.bulk{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}.bulk a{display:inline-block;padding:9px 16px;border-radius:10px;text-decoration:none;font-weight:600;font-size:14px}
.bulk .p{background:#F38026;color:#1D1D1F}.bulk .s{border:1px solid #5b616c;color:#E9EAEC}
.rules{max-width:1040px;margin:44px auto 0;padding:0 16px}.rules div{background:var(--tiq-canvas);border-radius:12px;padding:16px 20px;font-size:14px;line-height:22px}
@media(max-width:640px){.tools{top:49px}.count{margin-left:0;width:100%}}
</style></head><body>
<nav><div><img src="logos/svg/tiqworld-symbol-color.svg" alt="TIQWorld"><a href="index.html">Overview</a><a href="assets.html">Asset library</a><a href="press.html">Press kit</a><a href="guidelines.html">Guidelines</a><a href="voice.html">Voice</a><a href="social.html">Social kit</a></div></nav>
<header class="cover"><div><img src="logos/wordmark/png/tiqworld-lockup-horizontal-on-dark-800.png" alt="TIQWorld"><h1>Asset Library</h1>
<p>Every brand file in one place. Preview it, download it, or copy a link to paste into a doc, slide or email.</p>
<div class="bulk"><a class="p" href="https://github.com/TIQ-World/brand-kit/archive/refs/heads/main.zip">Download everything (.zip)</a><a class="s" href="https://github.com/TIQ-World/brand-kit">View on GitHub</a></div>
<p style="margin-top:24px;font-size:14px">{{TOTAL}} files · v1.2 · December 2026</p></div></header>
<div class="tools"><div><input id="q" type="search" placeholder="Search by name, format or path" aria-label="Search assets"><div class="chips" role="group" aria-label="Filter by type">{{CHIPS}}</div><span class="count" id="count" aria-live="polite"></span></div></div>
<main id="lib">
{{SECTIONS}}
<p class="none" id="none">No assets match. Try a different word, or clear the filter.</p>
</main>
<div class="rules"><div><b>Before you use a file.</b> Use the colour logo on light backgrounds and the on-dark logo on dark ones. Do not recolour, stretch or add effects; the <a href="guidelines.html#logo">logo rules</a> cover clear space and minimum size. For SVG files, open the link in a new tab and save, or use Download. Fonts are not bundled: load Space Grotesk from Google Fonts or use <a href="tokens/tokens.css">tokens.css</a>. The product mark is not the TIQWorld logo.</div></div>
<footer>TIQWorld Brand Asset Library · generated by <code>scripts/build_library.py</code> · <a href="guidelines.html">Brand guidelines</a> · <a href="voice.html">Brand voice</a> · <a href="social.html">Social kit</a> · <a href="index.html">Overview</a></footer>
<script>
(function(){
var q=document.getElementById('q'),cards=[].slice.call(document.querySelectorAll('.asset')),secs=[].slice.call(document.querySelectorAll('.cat')),chips=[].slice.call(document.querySelectorAll('.chip')),none=document.getElementById('none'),count=document.getElementById('count'),f='all';
function apply(){var t=q.value.trim().toLowerCase(),shown=0;
cards.forEach(function(c){var ok=(f==='all'||c.dataset.cat===f)&&(!t||c.dataset.k.indexOf(t)>-1);c.hidden=!ok;if(ok)shown++;});
secs.forEach(function(s){s.hidden=!s.querySelector('.asset:not([hidden])');});
none.style.display=shown?'none':'block';count.textContent=shown+' of '+cards.length+' files';}
q.addEventListener('input',apply);
chips.forEach(function(b){b.addEventListener('click',function(){f=b.dataset.f;chips.forEach(function(x){x.classList.toggle('on',x===b)});apply();});});
document.addEventListener('click',function(e){var b=e.target.closest('button[data-url]');if(!b)return;var u=b.dataset.url,old=b.textContent;
function done(m){b.textContent=m;setTimeout(function(){b.textContent=old},1400);}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(function(){done('Copied')},function(){done('Copy failed')});}
else{var t=document.createElement('textarea');t.value=u;document.body.appendChild(t);t.select();try{document.execCommand('copy');done('Copied')}catch(x){done('Copy failed')}t.remove();}});
if(location.hash){var h=location.hash.slice(1);chips.forEach(function(b){if(b.dataset.f===h){b.click();}});}
apply();
})();
</script></body></html>
"""

if __name__ == "__main__":
    main()
