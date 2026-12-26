# Graphic Design Portfolio

**Faryal Anum — Graphic Designer and Software Engineer**

I design elegant, scroll-stopping social media graphics for brands that want to look premium online. This repository is my design showcase: services, category concepts, complete social media design kits, and the design system behind the work.

![Design](https://img.shields.io/badge/Design-Social%20Media%20%7C%20Branding-C99A3C)
![Tools](https://img.shields.io/badge/Tools-Canva%20%7C%20Photoshop%20%7C%20CSS-17121F)
![Kits](https://img.shields.io/badge/Kits-Liquid%20Glass%20%7C%20Noir%20Gold-6A4AE0)

## Premium social media design kits

Two complete, ready to post kits built on the visual language brands are shipping right now: liquid glass and aurora gradients with bento layouts for product launches, and premium dark editorial design with gold hairlines for luxury hospitality. Each kit has six original boards (feed posts, a story, and a carousel cover) as self-contained SVG files with live text and no external assets, plus its own palette, type scale and layout rules.

### Liquid Glass Fintech Launch

A launch kit for LumenPay, an invented fintech brand: glass panels over an aurora gradient, bento feature grids, and one glowing call to action per board.

| Board | Format | Purpose |
|---|---|---|
| [Launch hero](kits/liquid-glass-fintech-launch/01-launch-hero.svg) | 1080 x 1080 | Launch announcement with glass balance card |
| [Feature bento](kits/liquid-glass-fintech-launch/02-feature-bento.svg) | 1080 x 1080 | Bento grid of features with spending chart |
| [Pricing](kits/liquid-glass-fintech-launch/03-pricing.svg) | 1080 x 1080 | Three glass pricing tiers |
| [Testimonial](kits/liquid-glass-fintech-launch/04-testimonial.svg) | 1080 x 1080 | Oversized customer quote |
| [Story CTA](kits/liquid-glass-fintech-launch/05-story-cta.svg) | 1080 x 1920 | Story hook with swipe up call to action |
| [Carousel cover](kits/liquid-glass-fintech-launch/06-carousel-cover.svg) | 1080 x 1350 | Numbered teaser rows, progress dots |

Palette, type scale and usage: [kits/liquid-glass-fintech-launch/README.md](kits/liquid-glass-fintech-launch/README.md)

### Noir Gold Hospitality

A kit for Maison Noir, an invented premium hotel and restaurant brand: near-black noir, brushed gold, arched window geometry, and editorial serif type.

| Board | Format | Purpose |
|---|---|---|
| [Signature menu](kits/noir-gold-hospitality/01-signature-menu.svg) | 1080 x 1080 | Dishes with dotted price leaders |
| [Suite room](kits/noir-gold-hospitality/02-suite-room.svg) | 1080 x 1080 | Suite showcase with amenity figures |
| [Private event](kits/noir-gold-hospitality/03-private-event.svg) | 1080 x 1080 | Centred private salon invitation |
| [Reservation](kits/noir-gold-hospitality/04-reservation.svg) | 1080 x 1080 | Friday time slots and booking CTA |
| [Story evening](kits/noir-gold-hospitality/05-story-evening.svg) | 1080 x 1920 | Golden hour story with reserve link |
| [Carousel tasting](kits/noir-gold-hospitality/06-carousel-tasting.svg) | 1080 x 1350 | Tasting journey in roman numerals |

Palette, type scale and usage: [kits/noir-gold-hospitality/README.md](kits/noir-gold-hospitality/README.md)

The shared system behind both kits (tokens, spacing, computed WCAG contrast ratios, accessibility and export specs) is documented in [docs/social-kit-system-2027.md](docs/social-kit-system-2027.md). Boards are validated with a small standard library script:

```bash
python3 tools/validate_kits.py
```

## Design services

| Service | What it includes |
|---|---|
| Social media posts | Feed posts and carousels built around one clear message and strong hierarchy |
| Instagram stories | Vertical story sets for offers, launches, menus, and announcements |
| Branding | Colour palettes, typography pairing, and visual identity direction |
| Marketing creatives | Promotional graphics for campaigns, sales, and seasonal offers |

## Design categories

Concept portfolio pieces across nine brand categories, each with its own palette, typography mood, and layout system:

- Real estate
- Skincare
- Restaurants
- Bakery
- Coffee shops
- Gyms
- Salons
- Jewelry
- Candles

The two kits above extend the portfolio into fintech product launches and luxury hospitality, the two categories where premium dark and glassmorphism design is most in demand.

## Preview gallery

Open `index.html` in any browser to see the portfolio gallery. The design cards are rendered purely with CSS gradients and typography, with no external images, so the page loads instantly and every palette is visible at a glance.

```bash
python -m http.server 8000
# then visit http://localhost:8000
```

## Design system

```mermaid
flowchart LR
    Brand[Brand understanding] --> System[Palette, typography, layout rules]
    System --> Posts[Feed posts and carousels]
    System --> Stories[Stories and highlights]
    System --> Campaigns[Marketing creatives]
    Posts --> Feed[One consistent premium feed]
    Stories --> Feed
    Campaigns --> Feed
```

Full palettes per category, typography pairing rules, layout rules, and deliverable sizes are documented in [docs/design-system.md](docs/design-system.md). The kit tokens, contrast values and export specs are in [docs/social-kit-system-2027.md](docs/social-kit-system-2027.md).

## Project structure

```
index.html                              portfolio gallery page
styles.css                              design system in CSS, category card palettes
docs/
  design-system.md                      category palettes, typography, layout rules, sizes
  social-kit-system-2027.md             kit tokens, contrast, accessibility, export specs
kits/
  liquid-glass-fintech-launch/          six SVG boards plus kit guide
  noir-gold-hospitality/                six SVG boards plus kit guide
tools/
  validate_kits.py                      board validation, standard library only
```

## Tools

Canva · Adobe Photoshop · HTML/CSS · SVG

## Author

Faryal Anum, Software Engineer and Graphic Designer. More work at [github.com/faryal-anum](https://github.com/faryal-anum).
