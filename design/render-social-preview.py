#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Marcus Baw
# SPDX-License-Identifier: CC-BY-SA-4.0
#
# Render design/social-preview.svg to a 1200x630 PNG beside it, through
# Chromium so the SVG's @font-face and linked photo load. Needs Python
# Playwright and Chromium (/usr/bin/chromium, or set CHROMIUM).
#
#   python3 design/render-social-preview.py

import os
import pathlib

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SVG = HERE / "social-preview.svg"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM", "/usr/bin/chromium"))
    page = browser.new_page(viewport={"width": 1200, "height": 630})
    page.goto(SVG.as_uri())
    page.wait_for_timeout(500)
    page.screenshot(path=str(SVG.with_suffix(".png")))
    browser.close()
print(f"wrote {SVG.with_suffix('.png')}")
