# Auréa Dental

**Modern. Human. Exceptional.** — A premium static website for a Berlin-based dental practice.

---

## Overview

Auréa Dental is a showcase website for a fictional but realistically named Berlin dental clinic. Built as a pure static site with zero external dependencies beyond Google Fonts, it is designed to meet production standards for a real clinic or creative-agency case study.

**Live demo:** [GitHub Pages URL — see below]

---

## Design Highlights

| Area | Detail |
|---|---|
| **Brand** | *Auréa Dental* — warm gold, deep ink, and a calm teal palette evoking trust, cleanliness, and premium care |
| **Typography** | Cormorant Garamond (display) + DM Sans (body) — editorial serif paired with a clean geometric sans |
| **Motion** | Scroll-triggered reveal animations, a testimonial auto-carousel with keyboard support, animated counters, sticky navbar with scroll state, mobile hamburger menu |
| **Accessibility** | Semantic HTML5 landmarks, ARIA labels, focus-visible styles, `aria-live` on testimonials, keyboard-operable carousel |
| **Responsiveness** | Full mobile-first layout — 4-column team grid collapses to single column, service grid to 2-col then 1-col, mobile nav drawer |
| **Performance** | No JavaScript frameworks, no images to load (all visual content is inline SVG), minimal CSS, deferred-ready script at DOMContentLoaded |

---

## Structure

```
/
├── index.html        # Main page (single page, full content)
├── favicon.svg       # Auréa Dental mark (SVG)
├── css/
│   └── styles.css    # Complete design system + component styles
├── js/
│   └── script.js     # Navigation, counters, carousel, scroll reveals
└── README.md         # This file
```

**Sections in index.html:**

1. **Navigation** — sticky, transparent-to-frosted on scroll, mobile hamburger
2. **Hero** — editorial headline, CTAs, animated stat counters, scroll hint
3. **Philosophy** — two-column layout with decorative SVG and three value pillars
4. **Services** — six-card grid (General, Cosmetic, Restorative, Paediatric, Emergency, Invisalign)
5. **The Team** — four clinician profiles with hand-drawn SVG avatars
6. **Patient Experiences** — testimonial carousel (5 testimonials, auto-advancing, keyboard navigable)
7. **Your Visit** — four-step onboarding + dark CTA card with contact details
8. **Footer** — brand block, three link columns, social icons

---

## Tech Stack

- Pure HTML5, CSS3, Vanilla JavaScript (ES2015+)
- Google Fonts: Cormorant Garamond, DM Sans
- Zero build step — deployable anywhere static files are served
- Compatible with GitHub Pages out of the box

---

## Deployment

This site is designed for **GitHub Pages**. Push to `main` and enable Pages in the repository settings. No configuration is required.

For any other static host (Netlify, Vercel, Cloudflare Pages), simply upload all files as-is.

---

## Customisation

| What to change | Where |
|---|---|
| Clinic name | `index.html` — search `Auréa Dental` and `Auréa` |
| Colour palette | `css/styles.css` — CSS custom properties in `:root` |
| Team member details | `build_html.py` — `team` list |
| Testimonials | `build_html.py` — `testimonials` list |
| Services | `build_html.py` — `services` list |
| Contact info | `build_html.py` — `VISIT` section + footer |
| Nav links | `build_html.py` — `nav_links` list |

> The site was generated programmatically from `build_html.py` and `build_site.py`. To regenerate after edits, run `python3 build_site.py && python3 build_html.py`.

---

## License

Private — created as a portfolio project. All content is fictional and for demonstration purposes only.
