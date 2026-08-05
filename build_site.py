#!/usr/bin/env python3
"""
Auréa Dental — site builder.
Builds index.html, css/styles.css, js/script.js, README.md
"""
import os

OUT = "/home/user"
os.makedirs(os.path.join(OUT, "css"), exist_ok=True)
os.makedirs(os.path.join(OUT, "js"), exist_ok=True)

def w(p, c):
    fp = os.path.join(OUT, p)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print(f"  ✓ {p}")

# ─────────────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────────────
CSS = r"""
/* ==================================================
   AURÉA DENTAL — DESIGN SYSTEM
   Fonts: Cormorant Garamond (display), DM Sans (body)
   ================================================== */

/* ── CUSTOM PROPERTIES ─────────────────────────── */
:root {
  --color-bg:         #FAFBFC;
  --color-surface:    #FFFFFF;
  --color-ink:        #1A1D23;
  --color-ink-soft:   #4B5563;
  --color-muted:      #9CA3AF;
  --color-gold:       #C9A962;
  --color-gold-light: #E8D9B0;
  --color-teal:       #5A8F8C;
  --color-sand:       #F5F0E8;
  --color-sand-border:#E8E3DB;
  --color-border:     #E5E7EB;
  --color-white:      #FFFFFF;

  --font-display: 'Cormorant Garamond', Georgia, serif;
  --font-body:    'DM Sans', -apple-system, sans-serif;

  --radius-sm:  4px;
  --radius-md:  8px;
  --radius-lg:  16px;
  --radius-xl:  24px;
  --radius-full: 9999px;

  --shadow-sm:  0 1px 3px rgba(0,0,0,0.06), 0 1px 2px rgba(0,0,0,0.04);
  --shadow-md:  0 4px 16px rgba(0,0,0,0.07), 0 2px 6px rgba(0,0,0,0.04);
  --shadow-lg:  0 12px 40px rgba(0,0,0,0.10), 0 4px 12px rgba(0,0,0,0.05);
  --shadow-xl:  0 24px 60px rgba(0,0,0,0.12), 0 8px 24px rgba(0,0,0,0.06);

  --transition: 0.28s cubic-bezier(0.25, 0.46, 0.45, 0.94);

  --nav-height: 76px;
}

/* ── RESET & BASE ──────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html {
  scroll-behavior: smooth;
  scroll-padding-top: var(--nav-height);
  -webkit-text-size-adjust: 100%;
}

body {
  font-family: var(--font-body);
  font-size: 16px;
  font-weight: 400;
  line-height: 1.7;
  color: var(--color-ink);
  background: var(--color-bg);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow-x: hidden;
}

img, svg { display: block; max-width: 100%; }
a { color: inherit; text-decoration: none; }
ul, ol { list-style: none; }
button { font: inherit; cursor: pointer; border: none; background: none; }

::selection {
  background: rgba(201, 169, 98, 0.25);
  color: var(--color-ink);
}

:focus-visible {
  outline: 2px solid var(--color-gold);
  outline-offset: 3px;
  border-radius: var(--radius-sm);
}

/* ── SCROLLBAR ─────────────────────────────────── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--color-bg); }
::-webkit-scrollbar-thumb { background: var(--color-sand-border); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: var(--color-muted); }

/* ── UTILITY ───────────────────────────────────── */
.container {
  width: 100%;
  max-width: 1280px;
  margin: 0 auto;
  padding: 0 28px;
}

@media (max-width: 640px) {
  .container { padding: 0 20px; }
}

/* ── TYPOGRAPHY HELPERS ────────────────────────── */
.section-eyebrow {
  font-family: var(--font-body);
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--color-gold);
  margin-bottom: 16px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.section-eyebrow::before {
  content: '';
  display: block;
  width: 24px;
  height: 1px;
  background: var(--color-gold);
}

.section-heading {
  font-family: var(--font-display);
  font-size: clamp(2rem, 4vw, 3rem);
  font-weight: 600;
  line-height: 1.2;
  color: var(--color-ink);
  letter-spacing: -0.01em;
}

.section-body {
  font-size: 1.0625rem;
  color: var(--color-ink-soft);
  max-width: 560px;
  line-height: 1.8;
}

/* ── BUTTONS ────────────────────────────────────── */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 14px 32px;
  font-family: var(--font-body);
  font-size: 0.9375rem;
  font-weight: 500;
  border-radius: var(--radius-full);
  transition: all var(--transition);
  white-space: nowrap;
  cursor: pointer;
  position: relative;
  overflow: hidden;
}

.btn-primary {
  background: var(--color-ink);
  color: var(--color-white);
  border: 2px solid var(--color-ink);
}
.btn-primary:hover {
  background: var(--color-gold);
  border-color: var(--color-gold);
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(201,169,98,0.3);
}
.btn-primary::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgba(255,255,255,0.1), transparent);
  opacity: 0;
  transition: opacity var(--transition);
}
.btn-primary:hover::after { opacity: 1; }

.btn-ghost {
  background: transparent;
  color: var(--color-ink);
  border: 2px solid var(--color-border);
}
.btn-ghost:hover {
  border-color: var(--color-gold);
  color: var(--color-gold);
  transform: translateY(-2px);
}

.btn-outline {
  background: transparent;
  color: var(--color-ink);
  border: 1.5px solid var(--color-ink);
  padding: 11px 24px;
  font-size: 0.875rem;
  font-weight: 500;
  border-radius: var(--radius-full);
  transition: all var(--transition);
  white-space: nowrap;
}
.btn-outline:hover {
  background: var(--color-ink);
  color: var(--color-white);
  transform: translateY(-1px);
}

/* ── NAVIGATION ─────────────────────────────────── */
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  height: var(--nav-height);
  transition: background var(--transition), box-shadow var(--transition), backdrop-filter var(--transition);
}

.navbar.scrolled {
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  box-shadow: 0 1px 0 rgba(0,0,0,0.06);
}

.nav-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
  gap: 32px;
}

.nav-logo {
  display: flex;
  align-items: center;
  gap: 10px;
  font-family: var(--font-display);
  font-size: 1.375rem;
  font-weight: 600;
  color: var(--color-ink);
  letter-spacing: -0.02em;
  flex-shrink: 0;
  transition: color var(--transition);
}
.nav-logo:hover { color: var(--color-gold); }

.logo-mark {
  width: 34px;
  height: 34px;
  color: var(--color-gold);
  transition: transform var(--transition);
}
.nav-logo:hover .logo-mark { transform: rotate(-8deg) scale(1.05); }

.logo-text span {
  color: var(--color-gold);
  font-weight: 500;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 4px;
}

.nav-links a {
  position: relative;
  padding: 6px 14px;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--color-ink-soft);
  border-radius: var(--radius-full);
  transition: color var(--transition), background var(--transition);
}
.nav-links a:hover {
  color: var(--color-ink);
  background: var(--color-sand);
}

.nav-links a.active {
  color: var(--color-ink);
  background: var(--color-sand);
}

.nav-actions {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-shrink: 0;
}

.nav-cta {
  display: none;
}

.nav-toggle {
  display: none;
  flex-direction: column;
  gap: 5px;
  width: 36px;
  height: 36px;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: background var(--transition);
}
.nav-toggle:hover { background: var(--color-sand); }
.nav-toggle span {
  display: block;
  width: 20px;
  height: 2px;
  background: var(--color-ink);
  border-radius: 2px;
  transition: all var(--transition);
  transform-origin: center;
}
.nav-toggle.open span:nth-child(1) { transform: translateY(7px) rotate(45deg); }
.nav-toggle.open span:nth-child(2) { opacity: 0; transform: scaleX(0); }
.nav-toggle.open span:nth-child(3) { transform: translateY(-7px) rotate(-45deg); }

/* Mobile nav */
@media (max-width: 900px) {
  .nav-links {
    position: fixed;
    top: var(--nav-height);
    left: 0;
    right: 0;
    background: rgba(255,255,255,0.97);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    flex-direction: column;
    padding: 16px 28px 32px;
    gap: 4px;
    border-bottom: 1px solid var(--color-border);
    box-shadow: var(--shadow-lg);
    transform: translateY(-120%);
    opacity: 0;
    transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.25s ease;
    pointer-events: none;
  }
  .nav-links.open {
    transform: translateY(0);
    opacity: 1;
    pointer-events: all;
  }
  .nav-links a {
    display: block;
    padding: 12px 16px;
    font-size: 1rem;
    border-radius: var(--radius-md);
    width: 100%;
  }
  .nav-toggle { display: flex; }
  .nav-cta {
    display: none;
  }
}

/* ── HERO ───────────────────────────────────────── */
.hero {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  padding: 120px 0 80px;
  overflow: hidden;
  background: linear-gradient(160deg, #FAFBFC 0%, #F5F0E8 50%, #F0F4F4 100%);
}

.hero-media {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
}

.hero-gradient {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse 60% 50% at 75% 20%, rgba(201,169,98,0.06) 0%, transparent 70%),
    radial-gradient(ellipse 40% 40% at 20% 80%, rgba(90,143,140,0.05) 0%, transparent 70%);
}

.hero-pattern {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
}

.hero-content {
  position: relative;
  z-index: 2;
  max-width: 720px;
}

.hero-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 7px 16px 7px 10px;
  background: rgba(255,255,255,0.8);
  backdrop-filter: blur(8px);
  border: 1px solid rgba(201,169,98,0.2);
  border-radius: var(--radius-full);
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--color-ink-soft);
  margin-bottom: 28px;
  animation: fadeUp 0.8s ease both;
}

.badge-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--color-teal);
  animation: pulse-dot 2.5s ease-in-out infinite;
  flex-shrink: 0;
}

@keyframes pulse-dot {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.5; transform: scale(0.8); }
}

.hero-eyebrow {
  font-family: var(--font-body);
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--color-gold);
  margin-bottom: 20px;
  animation: fadeUp 0.8s 0.1s ease both;
}

.hero-headline {
  font-family: var(--font-display);
  font-size: clamp(3rem, 7vw, 5.5rem);
  font-weight: 600;
  line-height: 1.05;
  letter-spacing: -0.025em;
  color: var(--color-ink);
  margin-bottom: 24px;
  animation: fadeUp 0.8s 0.2s ease both;
}

.hero-headline em {
  font-style: italic;
  color: var(--color-gold);
  font-weight: 500;
}

.hero-body {
  font-size: 1.125rem;
  color: var(--color-ink-soft);
  max-width: 520px;
  line-height: 1.8;
  margin-bottom: 40px;
  animation: fadeUp 0.8s 0.3s ease both;
}

.hero-cta {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-bottom: 64px;
  animation: fadeUp 0.8s 0.4s ease both;
}

.hero-stats {
  display: flex;
  align-items: center;
  gap: 32px;
  padding-top: 40px;
  border-top: 1px solid var(--color-border);
  animation: fadeUp 0.8s 0.5s ease both;
}

.stat {
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.stat-value {
  font-family: var(--font-display);
  font-size: 2.25rem;
  font-weight: 700;
  color: var(--color-ink);
  line-height: 1;
  letter-spacing: -0.02em;
}

.stat-label {
  font-size: 0.8125rem;
  font-weight: 500;
  color: var(--color-muted);
  letter-spacing: 0.03em;
}

.stat-divider {
  width: 1px;
  height: 40px;
  background: var(--color-border);
  flex-shrink: 0;
}

.hero-scroll-hint {
  position: absolute;
  bottom: 36px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  color: var(--color-muted);
  font-size: 0.6875rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  z-index: 2;
  animation: fadeUp 1s 0.8s ease both;
}
.hero-scroll-hint span { writing-mode: bt-lr; }

.scroll-line {
  width: 1px;
  height: 40px;
  background: linear-gradient(to bottom, var(--color-gold), transparent);
  animation: scrollPulse 2s ease-in-out infinite;
}

@keyframes scrollPulse {
  0%, 100% { transform: scaleY(1); opacity: 0.6; }
  50% { transform: scaleY(0.6); opacity: 0.3; }
}

@keyframes fadeUp {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* ── PHILOSOPHY ─────────────────────────────────── */
.philosophy {
  padding: 100px 0;
  background: var(--color-surface);
}

.philosophy-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 80px;
  align-items: center;
}

@media (max-width: 900px) {
  .philosophy-grid {
    grid-template-columns: 1fr;
    gap: 48px;
  }
}

.philosophy-visual {
  display: flex;
  justify-content: center;
  align-items: center;
}

.pill-illustration svg {
  width: 100%;
  max-width: 360px;
  height: auto;
  filter: drop-shadow(0 8px 24px rgba(201,169,98,0.10));
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-8px); }
}

.philosophy-values {
  display: flex;
  flex-direction: column;
  gap: 28px;
  margin-top: 40px;
}

.value {
  display: flex;
  gap: 16px;
  align-items: flex-start;
  padding: 20px 24px;
  background: var(--color-bg);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
  transition: border-color var(--transition), box-shadow var(--transition), transform var(--transition);
}
.value:hover {
  border-color: var(--color-gold-light);
  box-shadow: var(--shadow-sm);
  transform: translateX(4px);
}

.value-icon {
  width: 40px;
  height: 40px;
  flex-shrink: 0;
  color: var(--color-gold);
  display: flex;
  align-items: center;
  justify-content: center;
}
.value-icon svg { width: 22px; height: 22px; }

.value-title {
  font-size: 0.9375rem;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: 3px;
}

.value-desc {
  font-size: 0.875rem;
  color: var(--color-ink-soft);
  line-height: 1.5;
}

/* ── SERVICES ───────────────────────────────────── */
.services {
  padding: 100px 0;
  background: var(--color-bg);
}

.section-header {
  text-align: center;
  margin-bottom: 64px;
}

.section-header .section-body {
  margin: 16px auto 0;
  text-align: center;
}

.services-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

@media (max-width: 1100px) {
  .services-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 640px) {
  .services-grid { grid-template-columns: 1fr; }
}

.service-card {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: 32px 28px 28px;
  transition: all var(--transition);
  position: relative;
  overflow: hidden;
}
.service-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 3px;
  background: var(--color-gold);
  transform: scaleX(0);
  transform-origin: left;
  transition: transform var(--transition);
}
.service-card:hover {
  border-color: var(--color-gold-light);
  box-shadow: var(--shadow-md);
  transform: translateY(-4px);
}
.service-card:hover::before { transform: scaleX(1); }

.service-icon {
  width: 52px;
  height: 52px;
  color: var(--color-gold);
  margin-bottom: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-sand);
  border-radius: var(--radius-lg);
  transition: background var(--transition), transform var(--transition);
}
.service-card:hover .service-icon {
  background: var(--color-gold-light);
  transform: scale(1.05);
}
.service-icon svg { width: 26px; height: 26px; }

.service-title {
  font-family: var(--font-display);
  font-size: 1.3125rem;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: 10px;
  letter-spacing: -0.01em;
}

.service-desc {
  font-size: 0.9375rem;
  color: var(--color-ink-soft);
  line-height: 1.7;
  margin-bottom: 20px;
}

.service-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.service-list li {
  font-size: 0.875rem;
  color: var(--color-ink-soft);
  padding-left: 20px;
  position: relative;
  line-height: 1.5;
}

.service-list li::before {
  content: '';
  position: absolute;
  left: 0;
  top: 9px;
  width: 10px;
  height: 10px;
  background: var(--color-gold);
  border-radius: 50%;
  opacity: 0.5;
}

/* ── TEAM ───────────────────────────────────────── */
.team {
  padding: 100px 0;
  background: var(--color-surface);
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
}

@media (max-width: 1100px) {
  .team-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 640px) {
  .team-grid { grid-template-columns: 1fr; }
}

.team-card {
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  padding: 28px 24px 24px;
  transition: all var(--transition);
  display: flex;
  flex-direction: column;
}
.team-card:hover {
  border-color: var(--color-gold-light);
  box-shadow: var(--shadow-md);
  transform: translateY(-4px);
}

.team-avatar {
  width: 100%;
  aspect-ratio: 1;
  border-radius: var(--radius-lg);
  overflow: hidden;
  margin-bottom: 20px;
  background: var(--color-sand);
}
.team-avatar svg {
  width: 100%;
  height: 100%;
  display: block;
  transition: transform 0.4s ease;
}
.team-card:hover .team-avatar svg {
  transform: scale(1.04);
}

.team-role-badge {
  display: inline-block;
  padding: 4px 12px;
  background: var(--color-sand);
  border: 1px solid var(--color-sand-border);
  border-radius: var(--radius-full);
  font-size: 0.6875rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--color-gold);
  margin-bottom: 12px;
  width: fit-content;
}

.team-name {
  font-family: var(--font-display);
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: 4px;
  letter-spacing: -0.01em;
}

.team-title {
  font-size: 0.8125rem;
  color: var(--color-teal);
  font-weight: 500;
  margin-bottom: 12px;
}

.team-bio {
  font-size: 0.875rem;
  color: var(--color-ink-soft);
  line-height: 1.7;
  margin-bottom: 16px;
  flex-grow: 1;
}

.team-specialties {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  padding-top: 16px;
  border-top: 1px solid var(--color-border);
}

.team-specialties span {
  font-size: 0.75rem;
  color: var(--color-muted);
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-full);
  padding: 3px 10px;
  font-weight: 500;
}

/* ── TESTIMONIALS ───────────────────────────────── */
.experiences {
  padding: 100px 0;
  background: var(--color-bg);
}

.testimonials {
  position: relative;
  max-width: 720px;
  margin: 0 auto;
  min-height: 380px;
}

.testimonial-card {
  text-align: center;
  padding: 48px 40px;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-sm);
  display: none;
  animation: testimonialIn 0.5s ease both;
}

.testimonial-card.active {
  display: block;
}

@keyframes testimonialIn {
  from { opacity: 0; transform: translateY(16px) scale(0.98); }
  to   { opacity: 1; transform: translateY(0) scale(1); }
}

.testimonial-stars {
  display: flex;
  justify-content: center;
  gap: 4px;
  margin-bottom: 28px;
  color: var(--color-gold);
}
.testimonial-stars svg { width: 18px; height: 18px; }

.testimonial-quote {
  font-family: var(--font-display);
  font-size: clamp(1.125rem, 2vw, 1.375rem);
  font-weight: 500;
  font-style: italic;
  color: var(--color-ink);
  line-height: 1.65;
  margin-bottom: 32px;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.testimonial-author {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
}

.testimonial-name {
  font-size: 0.9375rem;
  font-weight: 600;
  color: var(--color-ink);
}

.testimonial-detail {
  font-size: 0.8125rem;
  color: var(--color-muted);
}

.testimonial-nav {
  display: flex;
  justify-content: center;
  gap: 8px;
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid var(--color-border);
}

.testimonial-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--color-border);
  border: none;
  cursor: pointer;
  padding: 0;
  transition: all var(--transition);
}
.testimonial-dot.active {
  background: var(--color-gold);
  width: 28px;
  border-radius: var(--radius-full);
}
.testimonial-dot:hover:not(.active) {
  background: var(--color-gold-light);
}

/* ── YOUR VISIT ─────────────────────────────────── */
#visit {
  scroll-margin-top: calc(var(--nav-height) + 16px);
}

.visit {
  padding: 100px 0 120px;
  background: var(--color-surface);
  position: relative;
  overflow: hidden;
}

.visit::before {
  content: '';
  position: absolute;
  top: -200px;
  right: -200px;
  width: 500px;
  height: 500px;
  background: radial-gradient(circle, rgba(201,169,98,0.05) 0%, transparent 70%);
  pointer-events: none;
}

.visit-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 80px;
  align-items: start;
}

@media (max-width: 900px) {
  .visit-grid { grid-template-columns: 1fr; gap: 48px; }
}

.visit-info h2 {
  font-family: var(--font-display);
  font-size: clamp(2rem, 3.5vw, 3rem);
  font-weight: 600;
  line-height: 1.2;
  letter-spacing: -0.02em;
  margin-bottom: 20px;
}

.visit-info .section-body {
  margin-bottom: 40px;
}

.visit-steps {
  display: flex;
  flex-direction: column;
  gap: 0;
  margin-bottom: 40px;
}

.visit-step {
  display: flex;
  gap: 20px;
  padding: 24px 0;
  border-bottom: 1px solid var(--color-border);
  align-items: flex-start;
}
.visit-step:last-child { border-bottom: none; }

.step-number {
  width: 44px;
  height: 44px;
  flex-shrink: 0;
  background: var(--color-sand);
  border: 1px solid var(--color-sand-border);
  border-radius: var(--radius-full);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font-display);
  font-size: 1.125rem;
  font-weight: 700;
  color: var(--color-gold);
  margin-top: 2px;
}

.step-content h4 {
  font-size: 1rem;
  font-weight: 600;
  color: var(--color-ink);
  margin-bottom: 4px;
}

.step-content p {
  font-size: 0.9rem;
  color: var(--color-ink-soft);
  line-height: 1.65;
}

.visit-cta-card {
  background: var(--color-ink);
  border-radius: var(--radius-xl);
  padding: 48px;
  color: var(--color-white);
  position: relative;
  overflow: hidden;
}

.visit-cta-card::before {
  content: '';
  position: absolute;
  top: -50%;
  right: -50%;
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at center, rgba(201,169,98,0.1) 0%, transparent 60%);
  pointer-events: none;
}

.visit-cta-card .section-eyebrow {
  color: var(--color-gold);
  justify-content: center;
}
.visit-cta-card .section-eyebrow::before { background: var(--color-gold); }

.visit-cta-card h3 {
  font-family: var(--font-display);
  font-size: clamp(1.75rem, 3vw, 2.25rem);
  font-weight: 600;
  color: var(--color-white);
  margin: 16px 0 12px;
  letter-spacing: -0.02em;
  position: relative;
  z-index: 1;
}

.visit-cta-card p {
  color: rgba(255,255,255,0.65);
  font-size: 1rem;
  margin-bottom: 32px;
  line-height: 1.7;
  position: relative;
  z-index: 1;
}

.visit-cta-card .btn-primary {
  background: var(--color-gold);
  border-color: var(--color-gold);
  color: var(--color-ink);
  width: 100%;
  font-size: 1rem;
  padding: 16px;
  position: relative;
  z-index: 1;
}
.visit-cta-card .btn-primary:hover {
  background: var(--color-gold-light);
  border-color: var(--color-gold-light);
}

.visit-cta-card .visit-contact {
  margin-top: 24px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  text-align: center;
  position: relative;
  z-index: 1;
}

.visit-contact-row {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  color: rgba(255,255,255,0.5);
  font-size: 0.875rem;
}
.visit-contact-row svg { width: 16px; height: 16px; color: var(--color-gold); flex-shrink: 0; }

/* ── FOOTER ──────────────────────────────────────── */
.footer {
  background: var(--color-ink);
  color: rgba(255,255,255,0.7);
  padding: 72px 0 0;
}

.footer-grid {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  gap: 48px;
  padding-bottom: 56px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

@media (max-width: 900px) {
  .footer-grid { grid-template-columns: 1fr 1fr; gap: 32px; }
}
@media (max-width: 560px) {
  .footer-grid { grid-template-columns: 1fr; }
}

.footer-brand p {
  font-size: 0.9rem;
  line-height: 1.7;
  color: rgba(255,255,255,0.5);
  margin: 16px 0 24px;
  max-width: 300px;
}

.footer-logo-text {
  font-family: var(--font-display);
  font-size: 1.375rem;
  font-weight: 600;
  color: var(--color-white);
  letter-spacing: -0.02em;
  display: flex;
  align-items: center;
  gap: 10px;
}

.footer-logo-text .fg-mark {
  color: var(--color-gold);
  display: flex;
  align-items: center;
}
.footer-logo-text .fg-mark svg { width: 28px; height: 28px; }

.footer-col h5 {
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: rgba(255,255,255,0.4);
  margin-bottom: 16px;
}

.footer-col ul { display: flex; flex-direction: column; gap: 10px; }

.footer-col a {
  font-size: 0.9rem;
  color: rgba(255,255,255,0.6);
  transition: color var(--transition);
}
.footer-col a:hover { color: var(--color-gold); }

.footer-bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px 0;
  font-size: 0.8125rem;
  color: rgba(255,255,255,0.3);
  flex-wrap: wrap;
  gap: 8px;
}

.footer-socials {
  display: flex;
  gap: 12px;
}

.footer-socials a {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  border: 1px solid rgba(255,255,255,0.12);
  display: flex;
  align-items: center;
  justify-content: center;
  color: rgba(255,255,255,0.4);
  transition: all var(--transition);
}
.footer-socials a:hover {
  border-color: var(--color-gold);
  color: var(--color-gold);
  background: rgba(201,169,98,0.1);
}
.footer-socials svg { width: 16px; height: 16px; }

/* ── REVEAL ANIMATIONS ──────────────────────────── */
.reveal {
  opacity: 0;
  transform: translateY(32px);
  transition: opacity 0.7s cubic-bezier(0.22, 1, 0.36, 1),
              transform 0.7s cubic-bezier(0.22, 1, 0.36, 1);
}
.reveal.visible {
  opacity: 1;
  transform: translateY(0);
}

.reveal-delay-1 { transition-delay: 0.1s; }
.reveal-delay-2 { transition-delay: 0.2s; }
.reveal-delay-3 { transition-delay: 0.3s; }
.reveal-delay-4 { transition-delay: 0.4s; }
.reveal-delay-5 { transition-delay: 0.5s; }

/* ── RESPONSIVE TWEAKS ──────────────────────────── */
@media (max-width: 640px) {
  .hero { padding: 100px 0 60px; }
  .hero-stats { gap: 20px; flex-wrap: wrap; }
  .stat-divider { display: none; }
  .stat-value { font-size: 1.75rem; }
  .hero-cta { flex-direction: column; align-items: flex-start; }
  .hero-cta .btn { width: 100%; }
  .visit-cta-card { padding: 32px 24px; }
  .testimonial-card { padding: 32px 20px; }
  .footer-bottom { flex-direction: column; text-align: center; }
}
"""

w("css/styles.css", CSS)
print("CSS done.")
