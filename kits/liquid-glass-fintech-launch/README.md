# Liquid Glass Fintech Launch Kit

A complete social media launch kit for **LumenPay**, an invented fintech brand created for this portfolio. It follows the visual language product teams are shipping right now: liquid glass panels floating over aurora gradients, bento grid feature layouts, oversized confident type, and one glowing call to action per board.

Every board is a self-contained SVG: pure vector shapes and live text, no external fonts, no images, nothing to break when the file moves. Open any board in a browser, or export it to PNG at the sizes below for posting.

## Boards

| Board | Format | Purpose |
|---|---|---|
| [01-launch-hero.svg](01-launch-hero.svg) | 1080 x 1080 | Launch announcement: headline, glass balance card, early access CTA |
| [02-feature-bento.svg](02-feature-bento.svg) | 1080 x 1080 | Feature story in a bento grid with a weekly spending chart |
| [03-pricing.svg](03-pricing.svg) | 1080 x 1080 | Three glass pricing tiers, middle plan highlighted |
| [04-testimonial.svg](04-testimonial.svg) | 1080 x 1080 | Oversized customer quote with a glass attribution bar |
| [05-story-cta.svg](05-story-cta.svg) | 1080 x 1920 | Story: three-word hook, glass card, swipe up CTA in the safe zone |
| [06-carousel-cover.svg](06-carousel-cover.svg) | 1080 x 1350 | Carousel cover with numbered teaser rows and progress dots |

## Palette

| Token | Hex | Role |
|---|---|---|
| Ink | `#070B1E` | Base background, text on bright fills |
| Panel | `#111736` | Raised surface tint behind glass |
| Violet | `#6A4AE0` | Primary brand, badges and secondary buttons |
| Violet light | `#A78BFA` | Decorative accents on ink |
| Cyan | `#22D3EE` | Eyebrows, chart series, gradient end |
| Mint | `#34F5C5` | Highlights, positive figures, gradient start |
| Text | `#F4F7FF` | Headlines and primary copy |
| Muted | `#B9C4E6` | Supporting copy |

The aurora is built from blurred violet, cyan, pink (`#EC4899`, decorative only, never behind small text) and mint orbs over ink, finished with a diagonal white sheen. Glass panels are white at 9 to 18 percent opacity with a 38 percent white hairline border and a brighter top edge, which is what sells the liquid glass refraction.

## Type scale

One geometric sans family throughout (`Inter, Helvetica Neue, Arial, sans-serif` fallback stack, so the boards render cleanly anywhere).

| Level | Size at 1080 wide | Weight | Use |
|---|---|---|---|
| Display | 104 to 150 | 800 | Hero and story hooks, tight leading |
| Headline | 66 to 76 | 800 | Section headlines |
| Card title | 34 to 42 | 800 | Bento and pricing card titles |
| Body | 27 to 38 | 500 | Supporting lines, 1.4 line height |
| Eyebrow | 24 to 27 | 700 | Letter spaced +5 to +6, uppercase, cyan |
| Footer | 24 | 500 to 600 | Handle and campaign note |

## Layout rules

1. One message and one call to action per board. The CTA is always a mint to cyan gradient pill with ink text.
2. 72 px safe margin on square and portrait boards; story content stays between y=150 and y=1830, clear of profile and reply areas.
3. Bento grids use a 32 px gutter and 36 to 40 px corner radius; the largest cell carries the hero feature.
4. Glass never stacks more than two layers deep, and body text never sits on the pink aurora orb.
5. Numbers are the decoration: balances, medians and percentages are set large instead of stock imagery.

## Usage

- Post as exported PNG at 1080 x 1080, 1080 x 1350 or 1080 x 1920, or embed the SVG directly on a landing page.
- Swap copy inside the `<text>` elements; keep headline lines under roughly 14 characters at display size.
- Recolour by replacing the palette hex values; the aurora orbs and gradient stops update with them.
- Run `python3 tools/validate_kits.py` from the repository root after editing any board.

Design system, contrast values and export guidance: [docs/social-kit-system-2027.md](../../docs/social-kit-system-2027.md).
