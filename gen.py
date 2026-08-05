#!/usr/bin/env python3
"""Auréa Dental — static site generator."""
import os

OUT = "/home/user"
os.makedirs(os.path.join(OUT, "css"), exist_ok=True)

def w(path, content):
    full = os.path.join(OUT, path)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  ✓ {path}")

# ── FAVICON ──────────────────────────────────────────
w("favicon.svg", """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <circle cx="16" cy="16" r="15" fill="none" stroke="#C9A962" stroke-width="1.5"/>
  <path d="M10 20 Q10 12 16 12 Q22 12 22 20" stroke="#C9A962" stroke-width="1.5" stroke-linecap="round" fill="none"/>
  <circle cx="13" cy="17" r="1.2" fill="#C9A962"/>
  <circle cx="19" cy="17" r="1.2" fill="#C9A962"/>
  <line x1="16" y1="20" x2="16" y2="24" stroke="#C9A962" stroke-width="1.5" stroke-linecap="round"/>
</svg>""")

print("Files written.")
