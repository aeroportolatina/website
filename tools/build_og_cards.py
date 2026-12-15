#!/usr/bin/env python3
"""Social preview del sito, una card per lingua (issue #2).

Illustrazione vettoriale: cielo al tramonto sul litorale pontino, i Monti Lepini
all'orizzonte, una pista in prospettiva e un aereo dorato in decollo. Testi di
campagna per IT e EN. 1200x630, pronta come og:image.

    python3 tools/build_og_cards.py           # scrive brand/social/og-<lang>-1200x630.png
Richiede google-chrome.
"""
from __future__ import annotations
import subprocess, sys, tempfile, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "brand" / "social"

STR = {
    "it": {
        "kick": "Iniziativa civica · aeroportolatina.it",
        "h1a": "Il terzo aeroporto",
        "h1b": "del Lazio",
        "sub": "L'Aeroporto di Latina (Comani): già esistente, a ~40 minuti da Roma. Un'opportunità da valutare a pieno titolo.",
        "org": "Comitato per l'Aeroporto di Latina",
    },
    "en": {
        "kick": "Civic initiative · aeroportolatina.it",
        "h1a": "Lazio's third",
        "h1b": "airport",
        "sub": "Latina Airport (Comani): already built, ~40 minutes from Rome. An option that deserves full consideration.",
        "org": "Committee for Latina Airport",
    },
}

# ---- scena SVG 1200x630 (sfondo) ----
def scene() -> str:
    return """
<svg width="1200" height="630" viewBox="0 0 1200 630" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0"    stop-color="#07233f"/>
      <stop offset="0.55" stop-color="#16517e"/>
      <stop offset="0.82" stop-color="#e79a3a"/>
      <stop offset="1"    stop-color="#f3c057"/>
    </linearGradient>
    <radialGradient id="sun" cx="0.5" cy="1" r="0.9">
      <stop offset="0"   stop-color="#ffe6a8" stop-opacity="0.95"/>
      <stop offset="0.3" stop-color="#f6b64a" stop-opacity="0.65"/>
      <stop offset="0.7" stop-color="#f6b64a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0d3351"/>
      <stop offset="1" stop-color="#06243c"/>
    </linearGradient>
    <linearGradient id="strip" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#1b2b3a"/>
      <stop offset="1" stop-color="#243a4d"/>
    </linearGradient>
    <linearGradient id="scrim" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0"   stop-color="#05203a" stop-opacity="0.78"/>
      <stop offset="0.6" stop-color="#05203a" stop-opacity="0.30"/>
      <stop offset="1"   stop-color="#05203a" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="trail" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0.5"/>
    </linearGradient>
  </defs>

  <!-- cielo -->
  <rect x="0" y="0" width="1200" height="398" fill="url(#sky)"/>
  <ellipse cx="600" cy="398" rx="560" ry="150" fill="url(#sun)"/>

  <!-- Monti Lepini all'orizzonte -->
  <path d="M0,386 L120,360 L230,374 L340,344 L470,372 L600,350 L740,374 L880,352 L1010,376 L1130,360 L1200,372 L1200,398 L0,398 Z"
        fill="#0a2338" opacity="0.92"/>

  <!-- terra -->
  <rect x="0" y="398" width="1200" height="232" fill="url(#ground)"/>

  <!-- pista in prospettiva -->
  <polygon points="470,630 730,630 609,402 591,402" fill="url(#strip)"/>
  <!-- bordi pista -->
  <polygon points="470,630 481,630 597,402 591,402" fill="#cdd8e0" opacity="0.85"/>
  <polygon points="719,630 730,630 609,402 603,402" fill="#cdd8e0" opacity="0.85"/>
  <!-- mezzeria tratteggiata -->
  <polygon points="597,610 603,610 601,560 599,560" fill="#f0b429"/>
  <polygon points="597,540 602,540 600.6,498 599.4,498" fill="#f0b429"/>
  <polygon points="598,480 601.6,480 600.4,446 599.6,446" fill="#f0b429"/>
  <polygon points="598.4,432 601.2,432 600.3,410 599.7,410" fill="#f0b429"/>
  <!-- soglia -->
  <rect x="505" y="612" width="12" height="14" fill="#cdd8e0" opacity="0.8"/>
  <rect x="527" y="612" width="12" height="14" fill="#cdd8e0" opacity="0.8"/>
  <rect x="661" y="612" width="12" height="14" fill="#cdd8e0" opacity="0.8"/>
  <rect x="683" y="612" width="12" height="14" fill="#cdd8e0" opacity="0.8"/>

  <!-- scia -->
  <path d="M470,470 Q 650,430 835,300" stroke="url(#trail)" stroke-width="9"
        fill="none" stroke-linecap="round" opacity="0.6"/>

  <!-- aereo dorato in decollo -->
  <g transform="translate(835,300) rotate(-22)">
    <path d="M-120,4 C -70,-2 20,-6 150,-6 C 180,-6 205,0 214,4 C 205,9 180,12 150,12 C 20,12 -70,9 -120,4 Z" fill="#f0b429"/>
    <path d="M-120,4 C -70,9 20,12 150,12 C 180,12 205,9 214,4 C 170,8 20,8 -120,4 Z" fill="#d9960f"/>
    <path d="M-104,2 L-150,-44 L-96,0 Z" fill="#f0b429"/>
    <path d="M-104,6 L-146,34 L-92,10 Z" fill="#e0a300"/>
    <path d="M-40,8 L-96,78 L28,12 Z" fill="#e8a81c"/>
    <path d="M70,8 L36,44 L92,12 Z" fill="#f0b429"/>
    <circle cx="30"  cy="2" r="2.4" fill="#06243c"/>
    <circle cx="55"  cy="2" r="2.4" fill="#06243c"/>
    <circle cx="80"  cy="2" r="2.4" fill="#06243c"/>
    <circle cx="105" cy="2" r="2.4" fill="#06243c"/>
    <path d="M150,-6 C 175,-6 200,0 214,4 C 200,8 175,12 150,12 L 150,-6 Z" fill="#ffffff" opacity="0.6"/>
  </g>

  <!-- scrim per leggibilità testo -->
  <rect x="0" y="0" width="760" height="630" fill="url(#scrim)"/>
</svg>
"""

TMPL = """<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{position:relative;font-family:'Segoe UI','Helvetica Neue',Arial,sans-serif;color:#fff}}
.bg{{position:absolute;inset:0}}
.kick{{position:absolute;left:72px;top:72px;color:#ffd874;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;font-size:22px;text-shadow:0 1px 6px rgba(0,0,0,.45)}}
.rule{{position:absolute;left:72px;top:118px;width:92px;height:6px;background:#f0b429;border-radius:3px}}
h1{{position:absolute;left:70px;top:150px;font-size:82px;line-height:1.02;font-weight:800;letter-spacing:-2px;text-shadow:0 2px 14px rgba(0,0,0,.5)}}
.sub{{position:absolute;left:72px;top:330px;width:620px;font-size:28px;line-height:1.42;color:#eaf1f7;text-shadow:0 1px 8px rgba(0,0,0,.55)}}
.org{{position:absolute;left:72px;bottom:54px;display:flex;align-items:center;gap:16px}}
.org .name{{font-size:24px;font-weight:700;text-shadow:0 1px 6px rgba(0,0,0,.5)}}
.logo{{position:absolute;right:60px;bottom:48px}}
</style></head><body>
<div class="bg">{scene}</div>
<div class="kick">{kick}</div>
<div class="rule"></div>
<h1>{h1a}<br>{h1b}</h1>
<div class="sub">{sub}</div>
<div class="org">
  <svg width="56" height="56" viewBox="0 0 120 120"><rect width="120" height="120" rx="22" fill="#0e4d80"/><rect x="30" y="30" width="14" height="52" fill="#f4f6f8"/><rect x="30" y="68" width="44" height="14" fill="#f4f6f8"/><line x1="37" y1="75" x2="70" y2="75" stroke="#0e4d80" stroke-width="2.4" stroke-dasharray="5 4"/><path d="M72 65 L97 49 L81 63 Z" fill="#f0b429"/><path d="M81 63 L84 70 L89 62 Z" fill="#e0a300"/></svg>
  <span class="name">{org}</span>
</div>
</body></html>
"""

def build(lang: str) -> Path:
    s = STR[lang]
    html = TMPL.format(lang=lang, scene=scene(), **s)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html); src = f.name
    out = OUT / f"og-{lang}-1200x630.png"
    subprocess.run([
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--hide-scrollbars", f"--screenshot={out}", "--window-size=1200,630",
        f"file://{src}",
    ], check=True, stderr=subprocess.DEVNULL)
    os.unlink(src)
    return out

if __name__ == "__main__":
    langs = sys.argv[1:] or ["it", "en"]
    for lg in langs:
        p = build(lg)
        print(f"{lg}: {p} ({p.stat().st_size} bytes)")
