# TIQWorld Brand Kit

Logos, colours, typography and rules for everything TIQWorld publishes. Open [`brand-sheet.html`](brand-sheet.html) for the visual summary, then read the [guidelines](guidelines/brand-guidelines.md).

> Status: **v1.0 draft.** Values are extracted from the live product and the existing logo master. Open items for the brand owner are listed at the end of the guidelines.

## Contents

| Path | What |
|------|------|
| `guidelines/brand-guidelines.md` | Name, voice, logo, colour, type, accessibility rules |
| `brand-sheet.html` | One-page visual reference |
| `logos/svg/` | Symbol: colour, white, black (transparent cut-outs) |
| `logos/png/` | The same at 128, 256, 512 and 1024 px |
| `logos/app-icons/` | App icons (light, dark, orange) and favicon |
| `logos/product/` | CareerLink lockup. A product mark, not the TIQWorld logo |
| `logos/source/` | Untouched master files the variants are built from |
| `tokens/` | `tokens.json`, `tokens.css`, `tailwind.preset.cjs` |
| `scripts/build_assets.py` | Rebuilds logo variants from `logos/source/` |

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

## Not included on purpose

Third-party logos (clients, partners, IITM, CNDE). We have no usage permission on record.
