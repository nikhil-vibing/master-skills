#!/usr/bin/env python3
"""
render.py - screenshot an HTML mockup at phone size, in light, dark and large text.

  python render.py screen.html --out shots
  python render.py screen.html --out shots --modes light,dark --text-scale 1,2 --width 390 --height 844 --full

Files are named <name>-<mode>-<scale>x.png. Needs Playwright (pip install playwright, then
playwright install chromium) or an installed Chrome or Chromium. The page switches on
?theme=dark and ?scale=2, as assets/mockup.template.html does.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

CHROMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
           "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def find_chrome():
    for c in CHROMES:
        p = shutil.which(c) or (c if Path(c).exists() else None)
        if p:
            return p
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("--out", default="shots")
    ap.add_argument("--modes", default="light,dark")
    ap.add_argument("--text-scale", default="1")
    ap.add_argument("--width", type=int, default=390)
    ap.add_argument("--height", type=int, default=844)
    ap.add_argument("--dpr", type=float, default=2)
    ap.add_argument("--solid", action="store_true", help="also render the Reduce Transparency fallback (?solid=1)")
    ap.add_argument("--full", action="store_true", help="capture the whole page, not just the first screen")
    a = ap.parse_args()
    src = Path(a.html).resolve()
    if not src.exists():
        sys.exit(f"No such file: {src}")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = []
    for m in a.modes.split(","):
        for s in a.text_scale.split(","):
            m, s = m.strip(), s.strip()
            jobs.append((f"{src.as_uri()}?theme={m}&scale={s}", out / f"{src.stem}-{m}-{s}x.png"))
            if a.solid:
                jobs.append((f"{src.as_uri()}?theme={m}&scale={s}&solid=1", out / f"{src.stem}-{m}-{s}x-solid.png"))
    chrome = find_chrome()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sync_playwright = None
    if sync_playwright:
        with sync_playwright() as p:
            try:
                br = p.chromium.launch()
            except Exception:
                if not chrome:
                    sys.exit("Playwright has no browser. Run: playwright install chromium")
                br = p.chromium.launch(executable_path=chrome)
            pg = br.new_page(viewport={"width": a.width, "height": a.height}, device_scale_factor=a.dpr)
            for url, f in jobs:
                pg.goto(url)
                pg.wait_for_timeout(250)
                wide = pg.evaluate("document.documentElement.scrollWidth")
                pg.screenshot(path=str(f), full_page=a.full)
                clipped = pg.evaluate("""() => [...document.querySelectorAll('body *')].filter(e =>
                    e.children.length===0 && e.textContent.trim() && (e.scrollWidth>e.clientWidth+1 && getComputedStyle(e).overflow!=='visible'))
                    .slice(0,8).map(e => e.textContent.trim().slice(0,40))""")
                note = f"  WARNING: page is {wide}px wide, overflows {a.width}" if wide > a.width else ""
                if clipped:
                    note += f"  WARNING: clipped text: {clipped}"
                print(f"{f}{note}")
            br.close()
    elif chrome:
        for url, f in jobs:
            subprocess.run([chrome, "--headless=new", "--hide-scrollbars", f"--window-size={a.width},{a.height}",
                            f"--force-device-scale-factor={a.dpr}", f"--screenshot={f.resolve()}", url],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f)
        if a.full:
            print("Note: --full needs Playwright; captured the first screen only.")
    else:
        sys.exit("Needs Playwright or Chrome. Otherwise open the HTML in any browser at phone width and take the screenshot by hand.")


if __name__ == "__main__":
    main()
