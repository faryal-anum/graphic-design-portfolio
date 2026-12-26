# Noir Gold Hospitality Kit

A complete social media kit for **Maison Noir**, an invented premium hotel and restaurant brand created for this portfolio. Where the fintech kit is glass and aurora, this one is editorial restraint: near-black noir, a single gold, arched window geometry, hairline frames, and serif type with generous letter spacing. Premium dark plus gold is the look luxury hospitality feeds are converging on, and it photographs a brand as expensive before a single dish appears.

Every board is a self-contained SVG: pure vector shapes and live text, no external fonts, no images. Open any board in a browser, or export it to PNG at the sizes below for posting.

## Boards

| Board | Format | Purpose |
|---|---|---|
| [01-signature-menu.svg](01-signature-menu.svg) | 1080 x 1080 | Signature dishes with dotted price leaders, menu-card style |
| [02-suite-room.svg](02-suite-room.svg) | 1080 x 1080 | Suite showcase with arched window motif and amenity figures |
| [03-private-event.svg](03-private-event.svg) | 1080 x 1080 | Centred invitation for the private dining salon |
| [04-reservation.svg](04-reservation.svg) | 1080 x 1080 | Friday time slots in gold outlined cells, booking CTA |
| [05-story-evening.svg](05-story-evening.svg) | 1080 x 1920 | Story: golden hour at the bar, hours, reserve link CTA |
| [06-carousel-tasting.svg](06-carousel-tasting.svg) | 1080 x 1350 | Carousel cover tracing the tasting journey in roman numerals |

## Palette

| Token | Hex | Role |
|---|---|---|
| Noir | `#0A0908` | Base background, text on gold |
| Charcoal | `#171310` | Arch fill and raised surfaces |
| Gold | `#C9A24B` | Rules, eyebrows, prices, CTA fill |
| Champagne | `#E8D5A8` | Large figures and gradient start |
| Cream | `#F5EEDD` | Headlines and primary copy |
| Muted gold-grey | `#CBBFA3` | Supporting copy and footers |

Gold is used as a three-stop gradient (`#E8D5A8` to `#C9A24B` to `#8C6D2F`) for rules, the monogram and the arch outline, which reads as brushed metal rather than flat yellow. A soft radial gold glow sits behind the arch so the black never feels empty.

## Type scale

Editorial serif for display (`Georgia, Times New Roman, serif` fallback stack), clean sans for labels and prices. The contrast between the two is the brand.

| Level | Size at 1080 wide | Style | Use |
|---|---|---|---|
| Display | 104 | Serif, regular | Story hook |
| Headline | 66 to 76 | Serif, regular | Board headlines, 1.15 leading |
| Dish / figure | 36 to 54 | Serif, semibold | Menu items, amenity figures, hours |
| Body | 25 to 34 | Sans, regular | Supporting lines, 1.45 line height |
| Eyebrow | 24 to 25 | Sans, semibold, +7 letter spacing | Uppercase section labels in gold |
| Footer | 23 | Sans, +2 letter spacing | Hours, handle, booking notes |

## Layout rules

1. A 40 px inset hairline gold frame on every board; nothing crosses it. This one device makes the whole feed read as a set.
2. The arch and sunburst always sit on the right; copy anchors left at an 84 px margin, except the centred invitation board.
3. One gold rule with a terminal dot separates headline from detail. Never more than one per board.
4. Prices and hours are set in serif like menu type, never in a button font.
5. Negative space is the luxury signal: at least a third of every board stays empty noir.

## Usage

- Post as exported PNG at 1080 x 1080, 1080 x 1350 or 1080 x 1920, or print the menu board as a table card.
- Swap copy inside the `<text>` elements; keep serif headline lines under roughly 20 characters.
- For a sister property, change only the monogram letters and the gold gradient stops; keep the frame and arch.
- Run `python3 tools/validate_kits.py` from the repository root after editing any board.

Design system, contrast values and export guidance: [docs/social-kit-system-2027.md](../../docs/social-kit-system-2027.md).
