# TIQWorld Brand Kit

Logos, colours, typography and rules for everything TIQWorld publishes. Open [the brand site](https://tiq-world.github.io/brand-kit/) (`index.html`) for the visual summary, then read the [guidelines](guidelines/brand-guidelines.md).

> Status: **v1.1 draft.** Values are extracted from the live product and the existing logo master. Open items for the brand owner are listed at the end of the guidelines.

## Contents

| Path | What |
|------|------|
| `guidelines.html` | Designed brand guidelines (also at the site; print to save as PDF) |
| `guidelines/brand-guidelines.md` | Name, voice, logo, colour, type, accessibility rules |
| `index.html` | One-page visual reference |
| `logos/wordmark/` | Wordmark and horizontal lockup (outlined SVG): colour, on-dark, white, black |
| `logos/svg/` | Symbol: colour, white, black (transparent cut-outs) |
| `logos/png/` | The same at 128, 256, 512 and 1024 px |
| `logos/app-icons/` | App icons (light, dark, orange) and favicon |
| `logos/product/` | CareerLink lockup. A product mark, not the TIQWorld logo |
| `logos/source/` | Untouched master files the variants are built from |
| `assets.html` | Searchable asset library: preview, download or copy a link for every file (built by `scripts/build_library.py`) |
| `press.html` | Press kit: boilerplate, fact sheet, logos, colour, naming rules, contacts |
| `voice.html` | Brand voice: traits, tone by situation, vocabulary, rewrites, the claims rule |
| `social.html` | Social media kit: profiles, pillars, caption examples, templates, workflow |
| `social/profile/`, `social/templates/` | Avatars, banners, editable post templates (SVG) |
| `messaging/` | Tagline, boilerplate, bios, "never say" list (verified claims only) |
| `imagery/`, `video/` | Rules, licence log, approved-cut list |
| `templates/` | Email signature |
| `tokens/` | `tokens.json`, `tokens.css`, `tailwind.preset.cjs` |
| `scripts/build_assets.py` | Rebuilds symbol variants from `logos/source/` |
| `scripts/build_guidelines.py` | Regenerates `guidelines.html` |
| `scripts/build_library.py` | Regenerates `assets.html` from the files on disk (run after adding assets) |
| `scripts/build_social.py` | Rebuilds social images, raster lockups and post templates |
| `scripts/build_wordmark.py` | Rebuilds wordmark and lockups (needs fontTools and `fonts/SpaceGrotesk-Bold.ttf`, not committed) |

## Quick start

Brand name: write **TIQWorld**, never "TIQ World" or "Tiqworld".

CSS:

```css
@import url("tokens/tokens.css");
.cta { background: var(--tiq-copper-600); color: var(--tiq-on-primary); }
```

Tailwind: `presets: [require("./brand-kit/tokens/tailwind.preset.cjs")]`

Rebuild logo variants (needs Python 3 and Pillow):

```bash
python3 -I scripts/build_assets.py
```

Do not hand-edit files in `logos/svg`, `logos/png` or `logos/app-icons`; change the script or the source and rebuild.

## How this kit is maintained

This repository is the single source of truth. Change a file by pull request, and update `guidelines/brand-guidelines.md` if a rule changes. Use release tags (`v1.1`, `v1.2`) so teams and agencies can cite a version. No photo or video library exists yet; add approved items with a licence entry.

## Not included on purpose

Third-party logos (clients, partners, IITM, CNDE). We have no usage permission on record.
