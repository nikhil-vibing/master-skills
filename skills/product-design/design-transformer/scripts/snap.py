#!/usr/bin/env python3
"""
snap.py - screenshot a URL or local HTML file at design-review viewports for critique loops.

Usage:
  python snap.py <url-or-file.html> [--out DIR] [--viewports mobile,small,tablet,desktop]
                 [--dark] [--reduced-motion] [--full-page] [--wait MS] [--name PREFIX]

Viewports: small 320x640 · mobile 390x844 · tablet 820x1180 · desktop 1440x900
Writes: <out>/<name>-<viewport>-<light|dark>.png and prints the paths.

Needs Playwright + Chromium:
  pip install playwright && python -m playwright install chromium
"""
import argparse
import os
import sys
from pathlib import Path

VIEWPORTS = {
    'small': (320, 640),
    'mobile': (390, 844),
    'tablet': (820, 1180),
    'desktop': (1440, 900),
}
MOBILE_LIKE = {'small', 'mobile', 'tablet'}


def to_url(target):
    if target.startswith(('http://', 'https://', 'file://')):
        return target
    p = Path(target).expanduser().resolve()
    if not p.exists():
        sys.exit(f"Not found: {target}")
    return p.as_uri()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('target')
    ap.add_argument('--out', default='snaps')
    ap.add_argument('--viewports', default='mobile,desktop',
                    help='comma list from: ' + ','.join(VIEWPORTS))
    ap.add_argument('--dark', action='store_true', help='also capture prefers-color-scheme: dark')
    ap.add_argument('--reduced-motion', action='store_true', help='emulate prefers-reduced-motion: reduce')
    ap.add_argument('--full-page', action='store_true')
    ap.add_argument('--wait', type=int, default=600, help='ms to wait after load (fonts, animations)')
    ap.add_argument('--name', default=None, help='filename prefix (default: derived from target)')
    a = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright missing. Install with:\n  pip install playwright && python -m playwright install chromium")

    vps = [v.strip() for v in a.viewports.split(',') if v.strip()]
    bad = [v for v in vps if v not in VIEWPORTS]
    if bad:
        sys.exit(f"Unknown viewport(s): {', '.join(bad)}. Use: {', '.join(VIEWPORTS)}")

    url = to_url(a.target)
    name = a.name or (Path(a.target).stem if not a.target.startswith('http') else
                      a.target.split('//', 1)[1].split('/')[0].replace('.', '-'))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    schemes = ['light', 'dark'] if a.dark else ['light']
    written = []

    with sync_playwright() as p:
        browser = p.chromium.launch()
        for vp in vps:
            w, h = VIEWPORTS[vp]
            for scheme in schemes:
                ctx = browser.new_context(
                    viewport={'width': w, 'height': h},
                    device_scale_factor=2,
                    is_mobile=vp in MOBILE_LIKE and vp != 'tablet',
                    has_touch=vp in MOBILE_LIKE,
                    color_scheme=scheme,
                    reduced_motion='reduce' if a.reduced_motion else 'no-preference',
                )
                page = ctx.new_page()
                try:
                    page.goto(url, wait_until='networkidle', timeout=30000)
                except Exception:
                    page.goto(url, wait_until='load', timeout=30000)
                page.wait_for_timeout(a.wait)
                path = out / f"{name}-{vp}-{scheme}.png"
                page.screenshot(path=str(path), full_page=a.full_page)
                written.append(str(path))
                # quick overflow check: horizontal scroll is a common mobile failure
                overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
                if overflow > 1:
                    print(f"  ! {vp}/{scheme}: horizontal overflow of {overflow}px")
                ctx.close()
        browser.close()

    for pth in written:
        print(pth)


if __name__ == '__main__':
    main()
