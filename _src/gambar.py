#!/usr/bin/env python3
"""Ikon dan og.png Tanahku. Jalankan dari akar repo: python3 _src/gambar.py"""
import base64, pathlib
from playwright.sync_api import sync_playwright
AKAR = pathlib.Path(__file__).resolve().parent.parent
IMG = AKAR / "assets" / "img"; IMG.mkdir(parents=True, exist_ok=True)
def b64(p): return "data:font/woff2;base64," + base64.b64encode((AKAR / p).read_bytes()).decode()
SC = b64("assets/fonts/barlow-semi-condensed-latin-700-normal.woff2"); BR = b64("assets/fonts/barlow-latin-400-normal.woff2")
LOGO = ('<svg viewBox="0 0 34 34" xmlns="http://www.w3.org/2000/svg"><path d="M4 9 25 4l5 19-19 7z" fill="#CFE0B4" stroke="#4E6B32" stroke-width="2.2" stroke-linejoin="round"/>'
        '<rect x="7" y="25.5" width="22" height="6" rx="1.5" fill="#F6C915" stroke="#C9A000"/><path d="M11 25.5v3M15 25.5v2M19 25.5v3M23 25.5v2" stroke="#2B2419" stroke-width="1"/>'
        '<circle cx="4" cy="9" r="3" fill="#C63A2B" stroke="#fff" stroke-width="1.2"/><circle cx="25" cy="4" r="3" fill="#C63A2B" stroke="#fff" stroke-width="1.2"/></svg>')
(IMG / "favicon.svg").write_text(LOGO, encoding="utf-8")
IKON = """<!doctype html><html><head><style>html,body{margin:0;width:%(s)dpx;height:%(s)dpx;background:%(bg)s;display:grid;place-items:center}svg{width:%(w)dpx;height:auto}</style></head><body>%(logo)s</body></html>"""
OG = """<!doctype html><html><head><style>
@font-face{font-family:C;src:url(%(sc)s) format('woff2');font-weight:700}@font-face{font-family:B;src:url(%(br)s) format('woff2')}
html,body{margin:0;width:1200px;height:630px;background:#fff;font-family:B;color:#2B2419;overflow:hidden}
.w{display:grid;grid-template-columns:560px 1fr;height:100%%}.k{padding:0 0 0 64px;align-self:center}
.m{display:flex;gap:12px;align-items:center;font:700 44px C;margin-bottom:26px}.m svg{width:46px;height:46px}
h1{font:700 74px/1.02 C;margin:0 0 22px}p{font-size:29px;line-height:1.35;margin:0;color:#5E5546}
.l{background-color:#EEF3E4;background-image:linear-gradient(rgba(78,107,50,.16) 1px,transparent 1px),linear-gradient(90deg,rgba(78,107,50,.16) 1px,transparent 1px),linear-gradient(rgba(78,107,50,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(78,107,50,.07) 1px,transparent 1px);background-size:50px 50px,50px 50px,10px 10px,10px 10px}
.l svg{width:100%%;height:100%%}</style></head><body><div class="w"><div class="k"><div class="m">%(logo)s<span>Tanahku</span></div>
<h1>Hitung luas tanah dan satuan daerah</h1><p>Tumbak, bata, ru, ubin, bahu, rante, borong, dan hektare.</p></div>
<div class="l"><svg viewBox="0 0 640 630"><path d="M90 470 160 130 520 100 560 520z" fill="#CFE0B4" stroke="#4E6B32" stroke-width="4" stroke-linejoin="round"/>
<path d="M90 470 520 100" stroke="#4E6B32" stroke-width="2.5" stroke-dasharray="10 8"/>
<g font-family="C" font-weight="700"><text x="330" y="330" font-size="46" text-anchor="middle" fill="#23381A">612 m²</text></g>
<g><rect x="250" y="76" width="120" height="34" rx="4" fill="#F6C915" stroke="#C9A000" transform="rotate(-5 310 93)"/><text x="310" y="101" font-family="C" font-size="24" text-anchor="middle" transform="rotate(-5 310 93)">24 m</text></g>
<g><rect x="270" y="510" width="120" height="34" rx="4" fill="#F6C915" stroke="#C9A000" transform="rotate(6 330 527)"/><text x="330" y="535" font-family="C" font-size="24" text-anchor="middle" transform="rotate(6 330 527)">31 m</text></g>
<g fill="#C63A2B" stroke="#fff" stroke-width="3"><circle cx="90" cy="470" r="11"/><circle cx="160" cy="130" r="11"/><circle cx="520" cy="100" r="11"/><circle cx="560" cy="520" r="11"/></g></svg></div></div></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for n, s, w, bg in [("ikon-32.png", 32, 28, "#fff"), ("ikon-180.png", 180, 128, "#EEF3E4"), ("ikon-192.png", 192, 136, "#EEF3E4"), ("ikon-512.png", 512, 360, "#EEF3E4"), ("ikon-maskable-512.png", 512, 270, "#EEF3E4")]:
        pg = b.new_page(viewport={"width": s, "height": s}); pg.set_content(IKON % {"s": s, "w": w, "logo": LOGO, "bg": bg}); pg.screenshot(path=str(IMG / n)); pg.close()
    pg = b.new_page(viewport={"width": 1200, "height": 630}); pg.set_content(OG % {"sc": SC, "br": BR, "logo": LOGO}); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    pg.screenshot(path=str(IMG / "og.png")); b.close()
print("ok")
