# Graphic Design Portfolio

**Faryal Anum — Graphic Designer and Software Engineer**

I design elegant, scroll-stopping social media graphics for brands that want to look premium online. This repository is my design showcase: services, category concepts, and the design system behind the work.

![Design](https://img.shields.io/badge/Design-Social%20Media%20%7C%20Branding-C99A3C)
![Tools](https://img.shields.io/badge/Tools-Canva%20%7C%20Photoshop%20%7C%20CSS-17121F)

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

Full palettes per category, typography pairing rules, layout rules, and deliverable sizes are documented in [docs/design-system.md](docs/design-system.md).

## Project structure

```
index.html            portfolio gallery page
styles.css            design system in CSS, category card palettes
docs/
  design-system.md    palettes, typography, layout rules, sizes
```

## Tools

Canva · Adobe Photoshop · HTML/CSS

## Author

Faryal Anum, Software Engineer and Graphic Designer. More work at [github.com/faryal-anum](https://github.com/faryal-anum).
