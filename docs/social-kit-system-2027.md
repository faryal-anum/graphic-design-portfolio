# Social Kit Design System 2027

The system behind the two premium social media kits in this repository: **Liquid Glass Fintech Launch** (glassmorphism, aurora gradients, bento grids) and **Noir Gold Hospitality** (premium dark, editorial serif, gold hairlines). Two opposite moods, one set of rules, so either kit can be extended board by board without drifting.

```mermaid
flowchart LR
    Tokens[Colour and type tokens] --> Layout[Grid, margins, safe zones]
    Layout --> Glass[Liquid glass fintech kit]
    Layout --> Noir[Noir gold hospitality kit]
    Glass --> Feed[One consistent premium feed]
    Noir --> Feed
```

## Design tokens

### Liquid Glass Fintech (LumenPay)

| Token | Hex | Role |
|---|---|---|
| `ink` | `#070B1E` | Base background |
| `panel` | `#111736` | Raised surface tint |
| `violet` | `#6A4AE0` | Primary brand, badges |
| `violet-light` | `#A78BFA` | Accents on ink |
| `cyan` | `#22D3EE` | Eyebrows, chart series |
| `mint` | `#34F5C5` | Highlights, positive figures |
| `text` | `#F4F7FF` | Primary copy |
| `muted` | `#B9C4E6` | Supporting copy |
| `aurora-pink` | `#EC4899` | Decorative orb only, never behind small text |
| `glass` | white 9-18% + 38% hairline | Liquid glass panels |

### Noir Gold Hospitality (Maison Noir)

| Token | Hex | Role |
|---|---|---|
| `noir` | `#0A0908` | Base background |
| `charcoal` | `#171310` | Arch and raised surfaces |
| `gold` | `#C9A24B` | Rules, eyebrows, prices, CTA |
| `champagne` | `#E8D5A8` | Large figures, gradient start |
| `cream` | `#F5EEDD` | Primary copy |
| `muted` | `#CBBFA3` | Supporting copy |

## Spacing and layout

| Rule | Fintech kit | Noir kit |
|---|---|---|
| Safe margin | 72 px | 84 px copy, 40 px hairline frame |
| Grid gutter | 32 px (bento) | 118-132 px row rhythm (menus, journey) |
| Corner radius | 28-48 px, larger on larger panels | Square cells; the arch carries the curve |
| Story safe zone | Content y=150 to y=1830 of 1920 | Same |
| Carousel | 1080 x 1350, progress dots bottom right | Same |
| Hierarchy | Eyebrow, display headline, support, one CTA | Eyebrow, serif headline, gold rule, detail |

Both kits: one message per board, one call to action, headline first and action last, and at least a quarter of the board left as breathing room.

## Typography

- Fintech: one geometric sans stack (`Inter, Helvetica Neue, Arial, sans-serif`), weight 800 display at 104-150, body 27-38 at weight 500, eyebrows letter spaced +5 to +6.
- Noir: editorial serif stack (`Georgia, Times New Roman, serif`) for display at 66-104, sans for labels and prices, eyebrows letter spaced +7.
- Generic font stacks are deliberate: the SVG boards are self-contained with no external font files, so they render identically in a browser, in design tools, and on GitHub. For final campaign exports, swap in the brand's licensed display font at the same sizes.

## Contrast (computed, WCAG 2.1 relative luminance)

Ratios below were computed from the hex values with the standard WCAG formula, not estimated. AA requires 4.5:1 for body text and 3:1 for large display text.

| Foreground | Background | Ratio | Verdict |
|---|---|---|---|
| `#F4F7FF` text | `#070B1E` ink | 18.22:1 | AAA |
| `#B9C4E6` muted | `#070B1E` ink | 11.25:1 | AAA |
| `#B9C4E6` muted | `#111736` panel | 10.09:1 | AAA |
| `#22D3EE` cyan eyebrow | `#070B1E` ink | 10.80:1 | AAA |
| `#A78BFA` violet light | `#070B1E` ink | 7.17:1 | AAA |
| `#FFFFFF` on `#6A4AE0` violet badge | violet | 5.72:1 | AA |
| `#070B1E` ink on `#34F5C5` mint CTA | mint | 13.96:1 | AAA |
| `#F5EEDD` cream | `#0A0908` noir | 17.20:1 | AAA |
| `#CBBFA3` muted | `#0A0908` noir | 10.91:1 | AAA |
| `#C9A24B` gold eyebrow | `#0A0908` noir | 8.29:1 | AAA |
| `#E8D5A8` champagne | `#171310` charcoal | 12.76:1 | AAA |
| `#0A0908` noir on `#C9A24B` gold CTA | gold | 8.29:1 | AAA |

Notes: glass panels lighten the ink beneath them, so body copy on glass uses the full-strength text and muted tokens, never reduced opacity. The pink aurora orb is decorative and is kept away from small text. Gold gradient text is reserved for large figures; small gold labels use flat `#C9A24B` so the ratio above holds.

## Accessibility

- Every board carries an SVG `<title>` and `<desc>`, so screen readers and search indexing get a real description, and `role="img"` marks the board as one image.
- Copy is live text, not outlined paths: it stays selectable, translatable and editable.
- Colour is never the only signal: pricing tiers are labelled, time slots say "Waitlist" in words, chart peaks are also the tallest bar.
- Minimum body size is 23 px at 1080 wide, which stays legible when a feed renders the board at phone width.
- Alt text for posting: reuse each board's `<desc>` sentence.

## Export specifications

| Format | Board size | Export | Use |
|---|---|---|---|
| Square post | 1080 x 1080 | PNG at 1x, or SVG on web | Feed posts |
| Portrait / carousel | 1080 x 1350 | PNG at 1x | Maximum feed space, carousel covers |
| Story | 1080 x 1920 | PNG at 1x | Stories, reel covers |

Export PNG with sRGB colour; keep the SVG as the editable master. Because boards contain no raster images, they also export cleanly at 2x for print table cards or pitch decks.

## Validation

`python3 tools/validate_kits.py` checks every board for well-formed XML, a viewBox, no external references, real copy, palette token usage, and title/description presence. Run it after any edit.
