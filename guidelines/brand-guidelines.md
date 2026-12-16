# TIQWorld Brand Guidelines

Version 1.1 · 2026-12-16 · Status: **draft for brand-owner approval** (see "Open items").

## 1. Who we are

TIQWorld (`tiqworld.com`) is a talent intelligence platform. Enterprises use it for job posting, training and contracts. Freelancers and professionals use it for jobs, training, assessments and certificates. TIQWorld is incubated at IIT Madras (CNDE). Confirm any incubation claim with the lead before publishing.

### Name

- Write it exactly **TIQWorld**.
- Never "Tiqworld", "TiqWorld", "TIQ World" or "TIQWORLD".
- Domain and email are lowercase: `tiqworld.com`.
- Exception: a logo image that contains lettering is used as supplied, never retyped.

### Voice

Precise, plain, honest about stage.

| Do | Don't |
|----|-------|
| State what the product does today | Promise features that are not live |
| Use plain words and short sentences | Use buzzwords ("revolutionary", "game-changing") |
| Use only verified claims (see `marketing and Branding/TIQWorld_Enablement/12_Approved_Claims/`) | Invent statistics, client logos, prices or guarantees |
| Say "Human Intelligence + AI" where the site already does | Describe AI as autonomous or infallible |

## 2. Logo

The symbol is a globe with an orbit ring, a node and a forward arrow: talent moving across a connected world.

### Files

| Use | File |
|-----|------|
| Primary logo, on light or white | `logos/wordmark/tiqworld-lockup-horizontal-color.svg` |
| Primary logo, on dark | `logos/wordmark/tiqworld-lockup-horizontal-on-dark.svg` |
| One-colour lockup | `logos/wordmark/tiqworld-lockup-horizontal-white.svg` / `-black.svg` |
| Wordmark only (very wide, narrow spaces) | `logos/wordmark/tiqworld-wordmark-*.svg` |
| Symbol, on light or white | `logos/svg/tiqworld-symbol-color.svg` |
| Dark backgrounds, or one-colour print | `logos/svg/tiqworld-symbol-white.svg` |
| Single-colour on light (fax, stamp, emboss) | `logos/svg/tiqworld-symbol-black.svg` |
| App icon, social avatar | `logos/app-icons/` |
| Raster (slides, docs) | `logos/png/` |

Cut-outs in the SVG and PNG files are transparent, so the symbol works on any solid background that meets the contrast rules below.

### Wordmark and lockup

- Lettering: "TIQWorld" in Space Grotesk Bold, converted to outlines, tracking -1%. In colour versions "TIQ" is Ink (or white on dark) and "World" is Brand Orange.
- The horizontal lockup puts the symbol left of the wordmark. Symbol height is 2.6 times the capital height; the gap is 0.55 times the capital height. Do not change these proportions.
- Use the lockup by default. Use the symbol alone where space is square or tiny (avatar, favicon, app icon).
- Minimum lockup width: **96 px** on screen, **25 mm** in print.
- Never retype the name in another font to make a logo. Use the files.

### Clear space and size

- Keep clear space equal to **25% of the symbol's width** on every side. For the lockup, use the height of the capital "T".
- Minimum size: **24 px** on screen, **8 mm** in print. Below that, use the favicon.

### Backgrounds

- Colour symbol: on white, `#F5F5F7`, or dark slate `#101319`–`#181D25`. Do not place it on mid-tone orange, red or photos.
- White symbol: on dark slate, black, or the brand orange.
- Black symbol: on white or very light backgrounds only.

### Don't

- Don't recolour outside the supplied variants, add effects, outlines, shadows or gradients.
- Don't stretch, rotate, crop or redraw it.
- Don't retype or add lettering to the supplied files.
- Don't use the CareerLink lockup (`logos/product/careerlink-by-tiqworld.png`) as the TIQWorld logo. It is a separate product mark.
- Don't use third-party logos (partners, clients, IITM, CNDE) without written permission.

## 3. Colour

Two roles: the **logo orange** identifies the brand, **copper** carries the interface.

| Name | Hex | Role |
|------|-----|------|
| Brand Orange | `#F38026` | Logo only; large graphic accents |
| Copper 600 | `#E06824` | Primary UI accent: buttons, links on light, focus ring |
| Copper 700 | `#C95616` | Hover and pressed states |
| Orange Text | `#B84A10` | Orange text at body size on light surfaces |
| Teal | `#0D9488` (light) / `#13AEAE` (dark) | Secondary accent, active-work states |
| Ink | `#1D1D1F` | Primary text, light theme |
| Canvas | `#F5F5F7` | Page background, light theme |
| Surface | `#FFFFFF` | Cards, modals |
| Slate 950 | `#101319` | Page background, dark theme |
| Slate 900 | `#181D25` | Cards, dark theme |

Full scales, status colours and dark-theme values are in `tokens/tokens.json`.

### Accessibility (measured WCAG contrast ratios)

| Pair | Ratio | Rule |
|------|-------|------|
| Ink `#1D1D1F` on Brand Orange `#F38026` | 6.35 | **Use dark text on orange buttons.** |
| White on Brand Orange | 2.65 | Fails. Never use white text on orange. |
| White on Copper 600 | 3.40 | Fails for text. Do not use. |
| Copper 700 on white | 4.35 | Large text only |
| Orange Text `#B84A10` on white / canvas | 5.22 / 4.79 | Passes AA for body text |
| Secondary text `#6E6E73` on canvas | 4.66 | Passes AA |
| Muted `#86868B` on canvas | 3.33 | Large or non-essential text only |
| Brand Orange on Slate 950 | 6.97 | Passes AA on dark |

### Proportion

About 60% neutral surfaces, 30% text and borders, under 10% orange. Orange is for the one thing you want noticed.

## 4. Typography

| Role | Font | Weights |
|------|------|---------|
| Everything (headings, body, UI) | **Space Grotesk** | 400, 500, 600, 700 |
| Code, IDs, numeric tables | **JetBrains Mono** | 400–700 |

Both are open source (SIL OFL) on Google Fonts. Fallback: `system-ui, sans-serif`.

| Style | Size / line | Weight |
|-------|-------------|--------|
| Display | 48 / 52 | 700 |
| H1 | 36 / 40 | 700 |
| H2 | 28 / 34 | 600 |
| H3 | 20 / 28 | 600 |
| Body | 16 / 24 | 400 |
| Small | 14 / 20 | 400–500 |
| Caption | 12 / 16 | 500 |

These sizes are a starting scale for new collateral. The product's own scale lives in the consumer-app Tailwind config.

## 5. Interface principles

- Light theme: Apple-style neutral canvas, white cards, hairline borders, soft shadow. See `light_design.md` in the monorepo.
- Dark theme: slate surfaces, copper accent. Same layout, different values.
- One primary button per view. Fill: Copper 600. Text: Ink.
- Never hard-code colours in code; use the tokens.

## 6. Messaging, imagery, video and templates

- Taglines, boilerplate, bios and the "never say" list: `messaging/messaging.md`
- Imagery rules and licence log: `imagery/`
- Video rules and approved cuts: `video/`
- Email signature and social template: `templates/`

## 7. Imagery (summary)

- Real product screenshots only. No invented dashboards or mock data.
- No AI-generated images that contain text.
- Photography: people at work, plain light, no stock clichés.

## Open items (need the brand owner)

1. **Approve the logo set.** Variants here are derived from the existing master mark (recoloured and given transparent cut-outs). The master has no official wordmark file for TIQWorld alone.
2. **Wordmark and horizontal lockup.** Drafted in v1.1 from Space Grotesk Bold. A designer should review kerning and the symbol-to-text proportion before first print use.
3. **Theme.** The product has both a light and a dark theme in code; an earlier enablement note says "dark only since v1.24.0". Confirm which is the default for marketing.
4. **Orange in UI.** The logo orange (`#F38026`) differs from the UI copper (`#E06824`). Confirm this split is intentional.
5. **Tagline.** The claims register lists "The Digital Layer for Manufacturing Quality" as usable (live About Us page). "Human Intelligence + AI" also appears on the site; confirm whether it is a second line or retired.
6. **Legacy copper `#c97d4e`** appears in older marketing notes. Treated as superseded.
