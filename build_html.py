#!/usr/bin/env python3
"""Builds index.html for Auréa Dental."""
import os
OUT = "/home/user"

def w(p, c):
    with open(os.path.join(OUT, p), "w", encoding="utf-8") as f:
        f.write(c)
    print(f"  ✓ {p}")

# ── SVG snippets (kept DRY) ─────────────────────────
def stars(n=5, size=18):
    s = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 1L12.39 6.26L18 6.64L13.74 10.77L15.18 17.02L10 13.87L4.82 17.02L6.26 10.77L2 6.64L7.61 6.26L10 1Z" fill="currentColor"/></svg>'
    return f'<div class="testimonial-stars" aria-label="{n} out of 5 stars">{"".join(s for _ in range(n))}</div>'

def service_icon(kind):
    icons = {
        "general": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><circle cx="24" cy="24" r="22" stroke="currentColor" stroke-width="1.5"/><path d="M14 30 Q24 38 34 30" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/><circle cx="19" cy="26" r="2" fill="currentColor"/><circle cx="29" cy="26" r="2" fill="currentColor"/><path d="M17 26 Q24 18 31 26" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" fill="none"/></svg>',
        "cosmetic": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="10" y="14" width="28" height="16" rx="4" stroke="currentColor" stroke-width="1.5"/><circle cx="20" cy="22" r="5" stroke="currentColor" stroke-width="1.5"/><circle cx="32" cy="22" r="5" stroke="currentColor" stroke-width="1.5"/><path d="M18 22L20 30L24 24L28 30L30 22" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" fill="none"/><line x1="18" y1="10" x2="30" y2="10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><line x1="16" y1="6" x2="18" y2="10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><line x1="30" y1="6" x2="32" y2="10" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
        "restorative": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="12" y="16" width="24" height="20" rx="2" stroke="currentColor" stroke-width="1.5"/><path d="M18 16V12H30V16" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><line x1="24" y1="20" x2="24" y2="36" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/><line x1="16" y1="26" x2="32" y2="26" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
        "paediatric": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><circle cx="24" cy="24" r="18" stroke="currentColor" stroke-width="1.5"/><path d="M16 28Q24 36 32 28" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/><circle cx="20" cy="24" r="1.5" fill="currentColor"/><circle cx="28" cy="24" r="1.5" fill="currentColor"/></svg>',
        "emergency": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M24 10 L40 20 L38 32 L24 38 L10 32 L8 20 Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M24 16 L32 22 L30 28 L24 32 L18 28 L16 22 Z" stroke="currentColor" stroke-width="1" stroke-linejoin="round" fill="none"/><circle cx="24" cy="24" r="3" fill="currentColor"/></svg>',
        "invisalign": '<svg viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="10" y="20" width="28" height="20" rx="2" stroke="currentColor" stroke-width="1.5"/><path d="M18 20V14H24V10H30V14H34V20" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><circle cx="30" cy="30" r="3" stroke="currentColor" stroke-width="1.5"/><line x1="22" y1="36" x2="38" y2="36" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    }
    return f'<div class="service-icon">{icons.get(kind, icons["general"])}</div>'

# ── SERVICES DATA ────────────────────────────────────
services = [
    ("general",     "General Dentistry",
     "Comprehensive exams, professional cleanings, diagnostic imaging, and preventive care to keep your teeth and gums in lifelong health.",
     ["Comprehensive oral examinations", "Professional hygiene cleanings",
      "Digital X-rays &amp; 3D CBCT imaging", "Fillings, gum disease treatment"]),
    ("cosmetic",    "Cosmetic Dentistry",
     "Porcelain veneers, professional whitening, bonding, and full smile makeovers — designed to reflect your personality, not a template.",
     ["Porcelain veneers &amp; lumineers", "Professional in-office whitening",
      "Composite bonding &amp; contouring", "Smile design consultations"]),
    ("restorative", "Restorative Dentistry",
     "Crowns, bridges, dentures, and dental implants that restore both function and confidence — using materials that look and feel like your own teeth.",
     ["Porcelain crowns &amp; bridges", "Titanium &amp; zirconia implants",
      "Full and partial dentures", "Root canal therapy"]),
    ("paediatric",  "Paediatric Dentistry",
     "Gentle, playful care for children of all ages. We make first visits positive and build a lifetime of comfortable dental habits.",
     ["First-visit introductions", "Fluoride treatments &amp; sealants",
      "Growth &amp; development monitoring", "Sedation options for anxious children"]),
    ("emergency",   "Emergency Dentistry",
     "Toothache, broken teeth, lost fillings — same-day emergency appointments for urgent dental situations when you can't wait.",
     ["Same-day emergency slots", "Toothache &amp; trauma care",
      "Broken tooth &amp; crown repair", "After-hours guidance line"]),
    ("invisalign",  "Invisalign &amp; Aligners",
     "Straighten your teeth discreetly with custom clear aligners. We handle the full journey from 3D scan to long-term retention.",
     ["3D intraoral scanning", "Custom aligner treatment plans",
      "Invisalign&reg; certified providers", "Retainers &amp; long-term monitoring"]),
]

def service_cards():
    out = ['      <div class="services-grid">']
    for key, title, desc, items in services:
        items_html = "".join(f"            <li>{it}</li>\n" for it in items)
        out.append(f"""        <div class="service-card" data-service>
          {service_icon(key)}
          <h3 class="service-title">{title}</h3>
          <p class="service-desc">{desc}</p>
          <ul class="service-list">
{items_html}          </ul>
        </div>""")
    out.append("      </div>")
    return "\n".join(out)

# ── TEAM DATA ────────────────────────────────────────
# Each: (role_badge, name, title, bio, [specialties], avatar_svg)
team = [
    (
        "Founder &amp; Lead Dentist",
        "Dr. Helena Morozova",
        "DDS, DMD — General &amp; Cosmetic Dentistry",
        "Trained at Charit&eacute; Berlin with advanced certification in aesthetic dentistry from the University of Munich. Helena has been named Berlin's top dentist three years running by the city's patient review board.",
        ["Cosmetic Dentistry", "Veneers", "Smile Design"],
        # SVG avatar - glasses, dark hair
        """<svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="100" cy="100" r="100" fill="#E8E3DB"/>
              <path d="M30 120 Q30 45 100 45 Q170 45 170 120 Q170 85 155 75 Q130 55 100 55 Q70 55 45 75 Q30 85 30 120Z" fill="#3D2C2C"/>
              <ellipse cx="100" cy="130" rx="45" ry="50" fill="#F0C8A0"/>
              <ellipse cx="82" cy="120" rx="5" ry="3" fill="#1A1D23"/>
              <ellipse cx="118" cy="120" rx="5" ry="3" fill="#1A1D23"/>
              <path d="M74 112 Q82 108 90 112" stroke="#3D2C2C" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M110 112 Q118 108 126 112" stroke="#3D2C2C" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M100 123 Q102 132 100 136" stroke="#D4A574" stroke-width="1.5" stroke-linecap="round" fill="none"/>
              <path d="M88 145 Q100 152 112 145" stroke="#A0522D" stroke-width="2" stroke-linecap="round" fill="none"/>
              <circle cx="82" cy="120" r="12" stroke="#8B7355" stroke-width="2" fill="none"/>
              <circle cx="118" cy="120" r="12" stroke="#8B7355" stroke-width="2" fill="none"/>
              <line x1="94" y1="120" x2="106" y2="120" stroke="#8B7355" stroke-width="2"/>
              <line x1="70" y1="120" x2="62" y2="116" stroke="#8B7355" stroke-width="2" stroke-linecap="round"/>
              <line x1="130" y1="120" x2="138" y2="116" stroke="#8B7355" stroke-width="2" stroke-linecap="round"/>
            </svg>"""
    ),
    (
        "Implant Surgeon",
        "Dr. Marcus Richter",
        "Dr. med. dent. — Oral Surgery &amp; Implants",
        "Trained in implantology at Goethe University Frankfurt with over 2,500 implant placements to his name. Marcus specializes in full-arch restorations and complex bone grafting cases.",
        ["Dental Implants", "Bone Grafting", "Full-Arch Restoration"],
        """<svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="100" cy="100" r="100" fill="#D4E8E8"/>
              <path d="M30 130 Q30 40 100 40 Q170 40 170 110 Q170 75 155 68 Q130 52 100 52 Q70 52 45 68 Q30 75 30 130Z" fill="#1A1D23"/>
              <ellipse cx="100" cy="132" rx="43" ry="48" fill="#E8C4A0"/>
              <ellipse cx="82" cy="122" rx="5" ry="3" fill="#1A1D23"/>
              <ellipse cx="118" cy="122" rx="5" ry="3" fill="#1A1D23"/>
              <path d="M73 114 Q82 110 91 114" stroke="#1A1D23" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M109 114 Q118 110 127 114" stroke="#1A1D23" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M100 125 Q102 134 100 138" stroke="#C89870" stroke-width="1.5" stroke-linecap="round" fill="none"/>
              <path d="M86 148 Q100 155 114 148" stroke="#8B4513" stroke-width="2" stroke-linecap="round" fill="none"/>
              <line x1="100" y1="143" x2="100" y2="148" stroke="#8B4513" stroke-width="1.5"/>
            </svg>"""
    ),
    (
        "Orthodontist",
        "Dr. Yuki Tanaka",
        "DDS, MSc Orthodontics — Invisalign&reg; Platinum Provider",
        "Yuki holds a Master's in Orthodontics from Tokyo Medical and Dental University and is a Platinum-level Invisalign provider with over 800 completed cases. She has a gift for designing smiles that complement facial structure naturally.",
        ["Invisalign&reg;", "Clear Aligners", "Children's Orthodontics"],
        """<svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="100" cy="100" r="100" fill="#E8E3DB"/>
              <path d="M28 130 Q28 42 100 42 Q172 42 172 120 Q172 88 158 78 Q132 56 100 56 Q68 56 42 78 Q28 88 28 130Z" fill="#6B4226"/>
              <ellipse cx="100" cy="130" rx="44" ry="49" fill="#F0D0B0"/>
              <ellipse cx="82" cy="121" rx="5" ry="3" fill="#1A1D23"/>
              <ellipse cx="118" cy="121" rx="5" ry="3" fill="#1A1D23"/>
              <path d="M73 113 Q82 109 91 113" stroke="#6B4226" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M109 113 Q118 109 127 113" stroke="#6B4226" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M100 124 Q102 133 100 137" stroke="#D4A574" stroke-width="1.5" stroke-linecap="round" fill="none"/>
              <path d="M88 146 Q100 153 112 146" stroke="#A0522D" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M85 144 Q100 150 115 144" fill="rgba(178,46,46,0.15)"/>
            </svg>"""
    ),
    (
        "Hygienist &amp; Preventive Care",
        "Sarah Adeyemi",
        "RDH — Licensed Dental Hygienist",
        "Sarah brings a warm, conversational approach to hygiene appointments. Patients often tell us her cleanings are the most relaxing part of their dental visits. She specializes in periodontal care and patient education.",
        ["Preventive Care", "Periodontal Therapy", "Patient Education"],
        """<svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="100" cy="100" r="100" fill="#F0ECD8"/>
              <path d="M30 115 Q30 38 100 38 Q170 38 170 108 Q170 80 155 72 Q128 52 100 52 Q72 52 45 72 Q30 80 30 115Z" fill="#C9A062"/>
              <ellipse cx="100" cy="130" rx="42" ry="47" fill="#F5D0B8"/>
              <ellipse cx="83" cy="120" rx="5" ry="3" fill="#1A1D23"/>
              <ellipse cx="117" cy="120" rx="5" ry="3" fill="#1A1D23"/>
              <path d="M74 113 Q83 109 92 113" stroke="#C9A062" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M108 113 Q117 109 126 113" stroke="#C9A062" stroke-width="2" stroke-linecap="round" fill="none"/>
              <path d="M100 124 Q102 133 100 137" stroke="#D49868" stroke-width="1.5" stroke-linecap="round" fill="none"/>
              <path d="M87 145 Q100 152 113 145" stroke="#8B4513" stroke-width="2" stroke-linecap="round" fill="none"/>
            </svg>"""
    ),
]

def team_cards():
    out = ['      <div class="team-grid">']
    for badge, name, title, bio, specs, avatar in team:
        specs_html = "".join(f'              <span>{s}</span>\n' for s in specs)
        out.append(f"""        <div class="team-card" data-team>
          <div class="team-avatar">
            {avatar}
          </div>
          <div class="team-info">
            <div class="team-role-badge">{badge}</div>
            <h3 class="team-name">{name}</h3>
            <p class="team-title">{title}</p>
            <p class="team-bio">{bio}</p>
            <div class="team-specialties">
{specs_html}            </div>
          </div>
        </div>""")
    out.append("      </div>")
    return "\n".join(out)

# ── TESTIMONIALS DATA ────────────────────────────────
testimonials = [
    {
        "quote": "I used to dread every dental appointment. After my first visit at Auréa, I genuinely looked forward to the next one. The team treated me with such care and patience — it was a completely different experience from anything I'd had before.",
        "name": "Nina Hartmann",
        "detail": "Patient since 2021 — General &amp; Cosmetic"
    },
    {
        "quote": "Dr. Richter placed three implants for me after an accident, and the result is extraordinary. I can't tell which teeth are mine and which aren't. The whole process was handled with immense skill and compassion.",
        "name": "Thomas Bergmann",
        "detail": "Patient since 2022 — Implant Restoration"
    },
    {
        "quote": "My daughter was terrified of dentists. The paediatric team at Auréa completely won her over. She now asks when she gets to go back. That transformation says everything about the quality of care here.",
        "name": "Petra &amp; Lea Schulz",
        "detail": "Patients since 2020 — Family Dentistry"
    },
    {
        "quote": "The Invisalign treatment with Dr. Tanaka took 14 months and changed my life more than I expected. Not just my smile — my confidence too. Yuki was precise, encouraging, and always available when I had questions.",
        "name": "Carina Vogt",
        "detail": "Patient since 2023 — Invisalign&reg; Treatment"
    },
    {
        "quote": "I run a busy law practice and need appointments that fit my schedule and deliver real expertise. Auréa has been reliable, efficient, and exceptional — every single time. This is how healthcare should work.",
        "name": "Rafael Costa",
        "detail": "Patient since 2019 — Ongoing General Care"
    },
]

def testimonial_html(active_idx=0):
    cards = []
    for i, t in enumerate(testimonials):
        active = ' active' if i == active_idx else ''
        cards.append(f"""        <div class="testimonial-card{active}" data-testimonial>
          {stars(5)}
          <blockquote class="testimonial-quote">&ldquo;{t['quote']}&rdquo;</blockquote>
          <div class="testimonial-author">
            <p class="testimonial-name">{t['name']}</p>
            <p class="testimonial-detail">{t['detail']}</p>
          </div>
        </div>""")
    dots = "".join(
        f'<button class="testimonial-dot{" active" if i == active_idx else ""}" data-dot="{i}" aria-label="View testimonial {i+1}"></button>'
        for i in range(len(testimonials))
    )
    return "\n".join(cards) + f"""
        <div class="testimonial-nav">
          {dots}
        </div>"""

# ── NAV LINKS ────────────────────────────────────────
nav_links = [
    ("philosophy",    "Philosophy"),
    ("services",      "Services"),
    ("team",          "The Team"),
    ("experiences",   "Experiences"),
    ("visit",         "Your Visit"),
]

def nav_links_html():
    return "\n".join(
        f'        <li><a href="#{href}" data-nav>{label}</a></li>'
        for href, label in nav_links
    )

# ── FOOTER LINKS ─────────────────────────────────────
footer_cols = [
    ("Services", [
        ("General Dentistry", "#services"),
        ("Cosmetic Dentistry", "#services"),
        ("Dental Implants", "#services"),
        ("Invisalign&reg;", "#services"),
        ("Emergency Care", "#services"),
    ]),
    ("Clinic", [
        ("Our Philosophy", "#philosophy"),
        ("The Team", "#team"),
        ("Patient Experiences", "#experiences"),
        ("Your Visit", "#visit"),
        ("Book Online", "#visit"),
    ]),
    ("Contact", [
        ("Potsdamer Str. 58", ""),
        ("10783 Berlin, DE", ""),
        ("+49 30 555 0192", ""),
        ("hello@ Aureadental.de", ""),
    ]),
]

def footer_links_html():
    out = []
    for col_title, links in footer_cols:
        lis = "".join(
            f'            <li><a href="{href}">{label}</a></li>' if href else
            f'            <li><a>{label}</a></li>'
            for label, href in links
        )
        out.append(f"""        <div class="footer-col">
          <h5>{col_title}</h5>
          <ul>
{lis}          </ul>
        </div>""")
    return "\n".join(out)

# ── BUILD HTML ──────────────────────────────────────
# Using a clean multi-line approach
NAV = f"""  <!-- ==================== NAVIGATION ==================== -->
  <nav id="navbar" class="navbar" role="navigation" aria-label="Main navigation">
    <div class="nav-inner container">
      <a href="#hero" class="nav-logo" aria-label="Auréa Dental home">
        <svg class="logo-mark" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <circle cx="16" cy="16" r="15" stroke="currentColor" stroke-width="1.5"/>
          <path d="M10 20 Q10 12 16 12 Q22 12 22 20" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" fill="none"/>
          <circle cx="13" cy="17" r="1.2" fill="currentColor"/>
          <circle cx="19" cy="17" r="1.2" fill="currentColor"/>
          <line x1="16" y1="20" x2="16" y2="24" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
        </svg>
        <span class="logo-text">Auréa<span>Dental</span></span>
      </a>
      <ul class="nav-links" id="navLinks" role="list">
{nav_links_html()}
      </ul>
      <div class="nav-actions">
        <a href="#visit" class="btn btn-outline nav-cta">Book a Visit</a>
        <button class="nav-toggle" id="navToggle" aria-label="Toggle navigation menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </nav>"""

HERO = """  <!-- ==================== HERO ==================== -->
  <section id="hero" class="hero">
    <div class="hero-media" aria-hidden="true">
      <div class="hero-gradient"></div>
      <svg class="hero-pattern" viewBox="0 0 1200 800" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="900" cy="150" r="200" stroke="rgba(201,169,98,0.08)" stroke-width="1"/>
        <circle cx="900" cy="150" r="280" stroke="rgba(201,169,98,0.05)" stroke-width="1"/>
        <circle cx="900" cy="150" r="360" stroke="rgba(201,169,98,0.03)" stroke-width="1"/>
        <circle cx="200" cy="650" r="140" stroke="rgba(90,143,140,0.07)" stroke-width="1"/>
        <circle cx="200" cy="650" r="200" stroke="rgba(90,143,140,0.04)" stroke-width="1"/>
      </svg>
    </div>
    <div class="hero-content container">
      <div class="hero-badge">
        <span class="badge-dot"></span>
        Accepting new patients — book today
      </div>
      <p class="hero-eyebrow">Modern Dentistry, Human Touch</p>
      <h1 class="hero-headline">
        Where <em>Comfort</em><br>
        Meets <em>Excellence</em>
      </h1>
      <p class="hero-body">
        At Auréa Dental, every visit is designed around you. State-of-the-art technology, exceptional clinicians, and an environment that feels nothing like a clinic.
      </p>
      <div class="hero-cta">
        <a href="#visit" class="btn btn-primary">Schedule Your Visit</a>
        <a href="#services" class="btn btn-ghost">Explore Services</a>
      </div>
      <div class="hero-stats" aria-label="Clinic statistics">
        <div class="stat">
          <span class="stat-value" data-count="15">0</span>
          <span class="stat-label">Years of Care</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat">
          <span class="stat-value" data-count="12000">0</span>
          <span class="stat-label">Smiles Delivered</span>
        </div>
        <div class="stat-divider"></div>
        <div class="stat">
          <span class="stat-value" data-count="98">0</span>
          <span class="stat-label">% Patient Satisfaction</span>
        </div>
      </div>
    </div>
    <div class="hero-scroll-hint" aria-hidden="true">
      <div class="scroll-line"></div>
      <span>Scroll</span>
    </div>
  </section>"""

PHILOSOPHY = """  <!-- ==================== PHILOSOPHY ==================== -->
  <section id="philosophy" class="philosophy">
    <div class="container">
      <div class="philosophy-grid">
        <div class="philosophy-visual reveal">
          <div class="pill-illustration">
            <svg viewBox="0 0 400 400" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
              <circle cx="200" cy="200" r="190" stroke="rgba(201,169,98,0.2)" stroke-width="1"/>
              <circle cx="200" cy="200" r="150" stroke="rgba(201,169,98,0.15)" stroke-width="1"/>
              <circle cx="200" cy="200" r="110" stroke="rgba(201,169,98,0.1)" stroke-width="1"/>
              <path d="M100 220 Q200 310 300 220" stroke="#C9A962" stroke-width="2.5" stroke-linecap="round" fill="none"/>
              <path d="M115 215 Q200 160 285 215" stroke="rgba(90,143,140,0.5)" stroke-width="2" stroke-linecap="round" fill="none"/>
              <circle cx="200" cy="145" r="4" fill="#C9A962"/>
              <circle cx="175" cy="170" r="2.5" fill="rgba(201,169,98,0.5)"/>
              <circle cx="225" cy="170" r="2.5" fill="rgba(201,169,98,0.5)"/>
            </svg>
          </div>
        </div>
        <div class="philosophy-text">
          <p class="section-eyebrow">Our Philosophy</p>
          <h2 class="section-heading reveal">Dentistry Reimagined<br>for the Way You Live</h2>
          <p class="section-body reveal reveal-delay-1">
            We built Auréa Dental on a simple conviction: that clinical excellence and genuine human care are not opposing forces — they belong together.
          </p>
          <p class="section-body reveal reveal-delay-2">
            Every treatment plan is bespoke. Every chairside conversation is unhurried. We believe you deserve to understand your oral health without the jargon, and to feel genuinely looked after from the moment you walk through our doors.
          </p>
          <div class="philosophy-values">
            <div class="value reveal reveal-delay-1">
              <div class="value-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                  <path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                </svg>
              </div>
              <div>
                <p class="value-title">Clinical Excellence</p>
                <p class="value-desc">Continuously advancing techniques and technology</p>
              </div>
            </div>
            <div class="value reveal reveal-delay-2">
              <div class="value-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                  <circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.5"/>
                  <path d="M12 8V12L15 15" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                </svg>
              </div>
              <div>
                <p class="value-title">Unhurried Appointments</p>
                <p class="value-desc">No rushing. We fit the time to your needs</p>
              </div>
            </div>
            <div class="value reveal reveal-delay-3">
              <div class="value-icon">
                <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                  <path d="M17 21V19C17 17.9391 16.5786 16.9217 15.8284 16.2715C15.0783 15.6213 14.0609 15.2 13 15.2H8C6.93913 15.2 5.92172 15.6213 5.17157 16.2715C4.42143 16.9217 4 17.9391 4 19V21" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                  <circle cx="9" cy="7" r="4" stroke="currentColor" stroke-width="1.5"/>
                </svg>
              </div>
              <div>
                <p class="value-title">Family at the Core</p>
                <p class="value-desc">From children's first checkups to senior care</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>"""

SERVICES = f"""  <!-- ==================== SERVICES ==================== -->
  <section id="services" class="services">
    <div class="container">
      <div class="section-header">
        <div>
          <p class="section-eyebrow">What We Offer</p>
          <h2 class="section-heading reveal">Comprehensive Dental Care</h2>
        </div>
        <p class="section-body reveal reveal-delay-1">From routine checkups to complex smile transformations — all under one roof, with specialists who listen first.</p>
      </div>
{service_cards()}
    </div>
  </section>"""

TEAM = f"""  <!-- ==================== TEAM ==================== -->
  <section id="team" class="team">
    <div class="container">
      <div class="section-header">
        <div>
          <p class="section-eyebrow">The Team</p>
          <h2 class="section-heading reveal">Clinicians You'll Trust</h2>
        </div>
        <p class="section-body reveal reveal-delay-1">A tight-knit group of specialists, all working together in one space, with decades of combined experience and a shared commitment to exceptional care.</p>
      </div>
{team_cards()}
    </div>
  </section>"""

EXPERIENCES = f"""  <!-- ==================== TESTIMONIALS ==================== -->
  <section id="experiences" class="experiences">
    <div class="container">
      <div class="section-header">
        <div>
          <p class="section-eyebrow">Patient Experiences</p>
          <h2 class="section-heading reveal">Real Words from Real People</h2>
        </div>
      </div>
      <div class="testimonials" id="testimonials" aria-live="polite">
{testimonial_html(0)}
      </div>
    </div>
  </section>"""

VISIT = """  <!-- ==================== YOUR VISIT ==================== -->
  <section id="visit" class="visit">
    <div class="container">
      <div class="visit-grid">
        <div class="visit-info">
          <p class="section-eyebrow">Your Visit</p>
          <h2 class="reveal">What to Expect<br>from Your First Visit</h2>
          <p class="section-body reveal reveal-delay-1">
            We know walking into a new clinic can feel uncertain. Here's exactly how we make it comfortable, transparent, and genuinely useful for you.
          </p>
          <div class="visit-steps">
            <div class="visit-step reveal reveal-delay-1">
              <div class="step-number">1</div>
              <div class="step-content">
                <h4>Book Your Appointment</h4>
                <p>Call us, book online, or stop by. We offer same-week availability for new patients and will help you find a time that fits your schedule.</p>
              </div>
            </div>
            <div class="visit-step reveal reveal-delay-2">
              <div class="step-number">2</div>
              <div class="step-content">
                <h4>Welcome &amp; Consultation</h4>
                <p>Arrive 10 minutes early to settle in. Your first visit includes a comprehensive exam, digital X-rays if needed, and a full conversation about your goals and concerns.</p>
              </div>
            </div>
            <div class="visit-step reveal reveal-delay-3">
              <div class="step-number">3</div>
              <div class="step-content">
                <h4>A Clear Plan, No Pressure</h4>
                <p>We'll walk you through any findings and any options — no jargon, no upselling. You leave with a clear understanding of your oral health and a plan you're comfortable with.</p>
              </div>
            </div>
            <div class="visit-step reveal reveal-delay-4">
              <div class="step-number">4</div>
              <div class="step-content">
                <h4>Ongoing Partnership</h4>
                <p>Whether you come back for treatment, a cleaning, or just a checkup, you'll see familiar faces who know your history and genuinely care about your wellbeing.</p>
              </div>
            </div>
          </div>
          <a href="#hero" class="btn btn-ghost reveal reveal-delay-4">Back to Top</a>
        </div>
        <div class="visit-cta-card reveal">
          <p class="section-eyebrow">Ready to Begin?</p>
          <h3>Book Your First Visit Today</h3>
          <p>New patients are always welcome. Reach out by phone, email, or the form below — we'll respond within one business day.</p>
          <a href="tel:+49305550192" class="btn btn-primary">
            <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="width:16px;height:16px;">
              <path d="M2 3.5A1.5 1.5 0 013.5 2h1.148a1.5 1.5 0 011.465 1.073l.79 3.784a1 1 0 01-.353.944l-1.484 2.228a.5.5 0 01-.684 0L6.148 7.29A1 1 0 015.464 6.348L4.674 4.124A1.5 1.5 0 016 2.852V2a1.5 1.5 0 011.5-1.5H16A1.5 1.5 0 0119 3.5v13a1.5 1.5 0 01-1.5 1.5h-1.148a1.5 1.5 0 01-1.465-1.073l-.79-3.784a1 1 0 01.353-.944l1.484-2.228a.5.5 0 01.684 0l1.484 2.228a1 1 0 01.353.944l-.79 3.784A1.5 1.5 0 0117.5 18H3.5A1.5 1.5 0 012 16.5Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
            </svg>
            Call +49 30 555 0192
          </a>
          <div class="visit-contact">
            <div class="visit-contact-row">
              <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M10 1C11.1623 1 12.1827 1.42143 12.8787 2.11755C13.5746 2.81368 14 3.83408 14 5V7H17.5V5C17.5 3.68613 16.8139 2.5 15.5 2.5H14V1.5H6V2.5H4.5C3.18613 2.5 2.5 3.68613 2.5 5V7H2C2 3.83408 2.42541 2.81368 3.12132 2.11755C3.81724 1.42143 4.83766 1 6 1H10Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><path d="M3.5 16.5C3.5 15.2477 3.5 14.2198 3.5 13.5C3.5 13.0673 3.55321 12.6657 3.65956 12.3041C3.7659 11.9425 3.93524 11.6229 4.16039 11.3699C4.38554 11.1169 4.66522 10.9229 4.97551 10.8026C5.28579 10.6823 5.62175 10.6463 5.95431 10.7018C6.28688 10.7573 6.60636 10.9035 6.87007 11.1285C7.13378 11.3536 7.34217 11.6416 7.47381 11.9752L10.5 12.5H11V16.5C11 16.8139 11.1861 17 11.5 17H8.5C8.18613 17 8 16.3139 8 16V14H4.5C4.18613 14 4 13.8139 4 13.5V16.5Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
              <span>Potsdamer Str. 58, 10783 Berlin</span>
            </div>
            <div class="visit-contact-row">
              <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M2 3.5A1.5 1.5 0 013.5 2h1.148a1.5 1.5 0 011.465 1.073l.79 3.784a1 1 0 01-.353.944l-1.484 2.228a.5.5 0 01-.684 0L6.148 7.29A1 1 0 015.464 6.348L4.674 4.124A1.5 1.5 0 016 2.852V2a1.5 1.5 0 011.5-1.5H16A1.5 1.5 0 0119 3.5v13a1.5 1.5 0 01-1.5 1.5h-1.148a1.5 1.5 0 01-1.465-1.073l-.79-3.784a1 1 0 01.353-.944l1.484-2.228a.5.5 0 01.684 0l1.484 2.228a1 1 0 01.353.944l-.79 3.784A1.5 1.5 0 0117.5 18H3.5A1.5 1.5 0 012 16.5z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>
              <span>hello@ Aureadental.de</span>
            </div>
            <div class="visit-contact-row">
              <svg viewBox="0 0 20 20" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><circle cx="10" cy="10" r="7" stroke="currentColor" stroke-width="1.5"/><path d="M10 6.5V10L12.5 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
              <span>Mon–Fri: 8:00–19:00 &nbsp;|&nbsp; Sat: 9:00–14:00</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>"""

FOOTER = f"""  <!-- ==================== FOOTER ==================== -->
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo-text">
            <span class="fg-mark">
              <svg viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
                <circle cx="16" cy="16" r="15" stroke="currentColor" stroke-width="1.5"/>
                <path d="M10 20 Q10 12 16 12 Q22 12 22 20" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" fill="none"/>
                <circle cx="13" cy="17" r="1.2" fill="currentColor"/>
                <circle cx="19" cy="17" r="1.2" fill="currentColor"/>
                <line x1="16" y1="20" x2="16" y2="24" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
            </span>
            Auréa Dental
          </div>
          <p>Exceptional dental care in the heart of Berlin. Clinical excellence, genuine warmth, and a team that treats you like family.</p>
          <div class="footer-socials">
            <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" stroke="currentColor" stroke-width="1.5"/><circle cx="12" cy="12" r="4.5" stroke="currentColor" stroke-width="1.5"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
            <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M18 2H15C13.6739 2 12.4473 2.52678 11.4645 3.50984C10.4817 4.49289 10 5.71558 10 7V9H7V18H10V19.5C10 20.8139 10.5671 22.0241 11.5424 22.5773C12.5177 23.1305 13.7477 23.2516 14.9234 22.9283C15.5342 22.7801 16.112 22.5224 16.6335 22.1639C17.0795 21.8731 17.4746 21.5127 17.7973 21.0902C18.12 20.6676 18.373 20.1773 18.52 19.65C18.667 19.1227 18.71 18.5691 18.6487 18.02C18.5866 17.4662 18.4306 16.936 18.1993 16.45C17.8887 15.7821 17.4591 15.2056 16.9339 14.7708L18 14V7C18 6.33613 17.672 5.71269 17.0654 5.29543C16.4588 4.87818 15.7405 4.67735 15 4.67735C13.3478 4.67735 11.8974 5.30422 10.9144 6.44242C10.3614 7.10086 9.97904 7.94057 9.77463 8.86092C9.57021 7.94057 9.18516 7.10086 8.63216 6.44242C7.64915 5.30422 6.19875 4.67735 4.54655 4.67735C3.85747 4.67735 3.13919 4.87818 2.53259 5.29543C1.92599 5.71269 1.598 6.33613 1.598 7V18H4.598V16.0516C5.11103 15.5681 5.71506 15.2115 6.39188 15.0076C6.90599 14.8434 7.44505 14.768 7.98852 14.7811C7.99845 14.7813 8.00842 14.7814 8.01836 14.7816C8.06399 14.7826 8.10938 14.7835 8.15476 14.7842C10.9263 14.9252 13.5626 15.5186 15.7589 16.7863C17.3111 17.7011 18.4108 18.988 18.4108 20.6344C18.4108 22.3992 17.1686 23.2293 15.6387 23.2293C14.1088 23.2293 12.906 22.3992 12.906 20.6344C12.906 19.7031 13.1851 18.8711 13.6721 18.2171C14.1591 17.5631 14.7317 17.0227 15.3783 16.6117C16.0249 16.1956 16.6802 15.9198 17.338 15.7795C16.6417 15.2118 15.8667 14.7808 15.0305 14.5174L13.5 14.0007V9H10V7H13.5V5.11209C13.5 4.76622 13.6404 4.43263 13.9091 4.15253C14.1778 3.87243 14.5149 3.66367 14.8857 3.53302C15.2565 3.40237 15.6469 3.34987 16.0357 3.38011C16.4115 3.40974 16.781 3.52717 17.116 3.73012C17.4509 3.93306 17.7488 4.21955 17.9823 4.57418C18.2159 4.92881 18.3742 5.33721 18.436 5.76678L18.5 6.38H19.5L18.5 6.99333L19.5 7.60667L18.5 8.22C18.369 8.64667 18.1365 8.99202 17.8267 9.24935C17.4499 9.55639 16.9933 9.76268 16.5 9.855C16.5 9.855 16.1677 9.81033 15.851 9.719C15.5343 9.62767 15.2389 9.48967 14.981 9.306C14.7231 9.12233 14.507 8.89467 14.3503 8.633C14.1937 8.37133 14.1033 8.076 14.085 7.755C14.0667 7.43367 14.1153 7.10733 14.2287 6.813C14.342 6.51867 14.513 6.266 14.7317 6.054C14.9503 5.842 15.2037 5.67267 15.4827 5.544C15.7617 5.41533 16.0547 5.32867 16.3503 5.282C16.6459 5.23533 16.941 5.22067 17.234 5.237C17.527 5.25333 17.8153 5.30067 18.09 5.378C18.2327 5.41667 18.371 5.46833 18.5027 5.53167L19.5 6.38M18.5 6.38H17.5L18.5 5.53333L17.5 4.68667L18.5 3.84M15 7V9H7V7H15Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg></a>
            <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="3" stroke="currentColor" stroke-width="1.5"/><path d="M7 11V9H9.5V7H12.5V9H17V11H12.5V13H9.5V11H7Z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><circle cx="11" cy="16.5" r="1.5" stroke="currentColor" stroke-width="1.5"/><circle cx="17" cy="16.5" r="1.5" stroke="currentColor" stroke-width="1.5"/><path d="M11 19C12.1046 19 13 18.1046 13 17C13 15.8954 12.1046 15 11 15C9.89543 15 9 15.8954 9 17C9 18.1046 9.89543 19 11 19Z" stroke="currentColor" stroke-width="1.5"/><path d="M15 17.5C15.8284 17.5 16.5 16.8284 16.5 16C16.5 15.1716 15.8284 14.5 15 14.5C14.1716 14.5 13.5 15.1716 13.5 16C13.5 16.8284 14.1716 17.5 15 17.5Z" stroke="currentColor" stroke-width="1.5"/></svg></a>
          </div>
        </div>
        {footer_links_html()}
      </div>
      <div class="footer-bottom">
        <span>&copy; {__import__('datetime').datetime.now().year} Auréa Dental. All rights reserved. Made with care in Berlin.</span>
        <span>Registered dental practice — Berlin Health Authority, Lic. No. Z-73-2201</span>
      </div>
    </div>
  </footer>"""

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Auréa Dental — Excellence in Modern Dentistry</title>
  <meta name="description" content="Auréa Dental delivers exceptional, patient-centered dental care. General, cosmetic, and restorative dentistry for the modern family in Berlin.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
  <link rel="icon" type="image/svg+xml" href="favicon.svg">
</head>
<body>

{NAV}

{HERO}

{PHILOSOPHY}

{SERVICES}

{TEAM}

{EXPERIENCES}

{VISIT}

{FOOTER}

  <script src="js/script.js"></script>
</body>
</html>"""

w("index.html", HTML)
print("\n✓ index.html written.")
