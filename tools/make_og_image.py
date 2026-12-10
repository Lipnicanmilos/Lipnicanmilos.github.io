# -*- coding: utf-8 -*-
"""Pregeneruje og-image.png (1200x630) v 3D dizajne stránky (V3 „nočná diaľnica“).

Otvorí index.html v headless Chromiu (Playwright), nechá vykresliť skutočnú
Three.js scénu, schová obsah stránky a navrch položí meno + zelenú tabuľu.
Spustenie (z koreňa repa):  python tools/make_og_image.py
Potrebuje internet (Three.js a fonty z CDN).
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "og-image.png"

OVERLAY_CSS = """
.top,.hud,.skip{display:none!important}
main{visibility:hidden}   /* layout ostáva → kamera stojí pred prvou bránou (Bratislava) */
#og{position:fixed;inset:0;z-index:10;padding:92px 80px;
  background:linear-gradient(90deg,rgba(10,14,19,.94) 0,rgba(10,14,19,.78) 38%,rgba(10,14,19,0) 64%)}
#og .eb{font:600 19px/1 'Overpass Mono',monospace;letter-spacing:.14em;color:#F4A340;margin-bottom:26px}
#og h1{font:800 78px/.98 'Overpass',sans-serif;color:#E9EEF2;margin:0 0 30px;letter-spacing:-.01em}
#og .sg{display:inline-block;background:#0E6B45;color:#fff;border-radius:20px;padding:20px 30px 16px;
  box-shadow:inset 0 0 0 5px #0E6B45,inset 0 0 0 8px #fff}
#og .sg b{display:block;font:800 34px/1.1 'Overpass',sans-serif}
#og .sg small{display:block;font:600 19px/1.3 'Overpass',sans-serif;opacity:.88;margin-top:6px}
#og .sg small i{display:inline-block;width:5px;height:5px;border-radius:50%;background:currentColor;margin:0 11px;vertical-align:4px}
#og .url{position:absolute;left:80px;bottom:54px;font:400 20px/1 'Overpass Mono',monospace;color:#8994A3}
#og .url span{color:#5FD39A}
"""

OVERLAY_HTML = """
<div id="og">
  <div class="eb">PORTFOLIO&nbsp;&nbsp;·&nbsp;&nbsp;BRATISLAVA, SLOVAKIA</div>
  <h1>Ing. Miloš<br>Lipničan</h1>
  <div class="sg"><b>Application Operations &amp; AI&nbsp;Automation</b>
    <small>Python<i></i>Operations<i></i>Monitoring<i></i>Databases<i></i>AI</small></div>
  <div class="url"><span>●</span> lipnicanmilos.github.io</div>
</div>
"""

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    page = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
    page.add_init_script("try{localStorage.setItem('lang','en')}catch(e){}")
    page.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    page.add_style_tag(content=OVERLAY_CSS)
    page.evaluate("html => document.body.insertAdjacentHTML('beforeend', html)", OVERLAY_HTML)
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(6000)   # autá sa rozídu po ceste, brány pošlú pár paketov
    page.screenshot(path=str(OUT))
    browser.close()

print("ok ->", OUT)
