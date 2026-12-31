#!/usr/bin/env python3
"""
screen_tests.py - measure app screenshots. Needs Pillow and numpy (contrast of two hex values needs neither).

  squint    python screen_tests.py squint shot.png [--device-width 390] [--out dir]
            Blurred greyscale image, plus the areas most likely to be read first, numbered.
  grid      python screen_tests.py grid shot.png [--fine] [--device-width 390] [--out dir]
            8 pt grid drawn over the screenshot. --fine adds the 4 pt half-steps.
  contrast  python screen_tests.py contrast "#5B5F66" "#FFFFFF"
            python screen_tests.py contrast shot.png --box 24,120,200,40 [--text "#FFFFFF"] [--device-width 390]
            Two colours, or text inside a box: typical and worst case. For glass and photos give --text and use the worst case.
  compare   python screen_tests.py compare before.png after.png [--out file.png] [--labels "Before,After"]

--device-width is the screen width in points (390 for most iPhones, 412 for most Android phones).
Boxes are x,y,w,h in points. Numbering in "squint" is an estimate from local contrast. Look at the image and decide.
"""
import argparse
import os
import re
import sys

HEX = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def need_imaging():
    try:
        import numpy as np
        from PIL import Image, ImageDraw, ImageFilter, ImageFont
        return np, Image, ImageDraw, ImageFilter, ImageFont
    except ImportError:
        sys.exit("This command needs Pillow and numpy: pip install pillow numpy")


def parse_hex(s):
    h = s.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return (r, g, b), a


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])


def ratio(l1, l2):
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def grade(r):
    if r >= 4.5:
        return "passes for all text"
    if r >= 3:
        return "passes for large text and icons only (needs 4.5 for body text)"
    return "fails"


def load(path, width):
    np, Image, *_ = need_imaging()
    im = Image.open(path).convert("RGB")
    return im, im.width / width


def outpath(src, out, suffix):
    base = os.path.splitext(os.path.basename(src))[0]
    d = out or os.path.dirname(os.path.abspath(src))
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, f"{base}-{suffix}.png")


def get_font(ImageFont, size):
    for f in ("DejaVuSans-Bold.ttf", "/System/Library/Fonts/Helvetica.ttc", "arialbd.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default()


def squint(a):
    np, Image, ImageDraw, ImageFilter, ImageFont = need_imaging()
    im, _ = load(a.image, a.device_width)
    small = im.resize((a.device_width, round(im.height * a.device_width / im.width)), Image.LANCZOS)
    grey = small.convert("L")
    blurred = grey.filter(ImageFilter.GaussianBlur(a.blur))
    # Salience: how far each area sits from its wider surroundings, in lightness, plus a share of colour difference.
    lab = np.asarray(small.convert("LAB"), dtype=float)
    fine = np.asarray(Image.fromarray(lab.astype("uint8"), "LAB").split()[0].filter(ImageFilter.GaussianBlur(a.blur)), dtype=float)
    wide = np.asarray(Image.fromarray(lab.astype("uint8"), "LAB").split()[0].filter(ImageFilter.GaussianBlur(a.blur * 6)), dtype=float)
    sal = abs(fine - wide)
    for ch in (1, 2):
        c = Image.fromarray(lab[..., ch].astype("uint8"))
        sal += 0.35 * abs(np.asarray(c.filter(ImageFilter.GaussianBlur(a.blur)), dtype=float)
                         - np.asarray(c.filter(ImageFilter.GaussianBlur(a.blur * 6)), dtype=float))
    skip = min(54, small.height // 12)              # system status bar
    sal[:skip] = 0
    # Work in 3 pt cells and collect touching cells into regions, so a photo or a button counts as one thing.
    c = 3
    H, W = sal.shape[0] // c, sal.shape[1] // c
    cells = sal[:H * c, :W * c].reshape(H, c, W, c).max(axis=(1, 3))
    peak0 = cells.max()
    on = cells > max(0.30 * peak0, 4)
    seen = np.zeros_like(on)
    regions = []
    for sy, sx in zip(*np.nonzero(on)):
        if seen[sy, sx]:
            continue
        todo, body = [(sy, sx)], []
        seen[sy, sx] = True
        while todo:
            y, x = todo.pop()
            body.append((y, x))
            for ny in range(max(0, y - 1), min(H, y + 2)):
                for nx in range(max(0, x - 1), min(W, x + 2)):
                    if on[ny, nx] and not seen[ny, nx]:
                        seen[ny, nx] = True
                        todo.append((ny, nx))
        ys, xs = [y for y, _ in body], [x for _, x in body]
        vals = [cells[y, x] for y, x in body]
        if len(body) < 6:
            continue
        regions.append((float(sum(vals)) ** 0.5 * float(max(vals)),
                        int(min(xs)) * c, int(min(ys)) * c, int(max(xs) + 1) * c, int(max(ys) + 1) * c))
    # One object can break into pieces (sky and sea in a photo): join boxes that overlap or nearly touch side to side.
    joined = True
    while joined:
        joined = False
        for i in range(len(regions)):
            for j in range(i + 1, len(regions)):
                p, q = regions[i], regions[j]
                iw = min(p[3], q[3]) - max(p[1], q[1])
                ih = min(p[4], q[4]) - max(p[2], q[2])
                if iw > 0.6 * min(p[3] - p[1], q[3] - q[1]) and ih > -9:
                    regions[i] = ((p[0] ** 2 + q[0] ** 2) ** 0.5, min(p[1], q[1]), min(p[2], q[2]), max(p[3], q[3]), max(p[4], q[4]))
                    del regions[j]
                    joined = True
                    break
            if joined:
                break
    regions = [r for r in regions if r[0] > 0]
    regions.sort(reverse=True)
    regions = [r for r in regions if r[0] > 0.12 * regions[0][0]][:6]
    top = regions[0][0] if regions else 1
    out = Image.merge("RGB", [blurred] * 3)
    d = ImageDraw.Draw(out)
    f = get_font(ImageFont, 16)
    if regions:
        print("Likely order of attention (x, y, w, h in points; strength relative to the first):")
    else:
        print("Nothing stands out. The screen is blank or completely even, so check the screenshot.")
    for i, (s, x0, y0, x1, y1) in enumerate(regions, 1):
        d.rectangle([x0, y0, x1, y1], outline=(255, 80, 0), width=2)
        d.rectangle([x0, y0, x0 + 20, y0 + 20], fill=(255, 80, 0))
        d.text((x0 + 5, y0), str(i), fill=(255, 255, 255), font=f)
        print(f"  {i}. {x0},{y0},{x1 - x0},{y1 - y0}  strength {s / top:.2f}")
    if len(regions) > 1 and regions[1][0] / top > 0.8:
        print("  The top two are close to a tie. Check whether that is intended.")
    p = outpath(a.image, a.out, "squint")
    pair = Image.new("RGB", (small.width * 2 + 16, small.height), (255, 255, 255))
    pair.paste(small, (0, 0))
    pair.paste(out, (small.width + 16, 0))
    pair.save(p)
    print(p)


def grid(a):
    np, Image, ImageDraw, *_ = need_imaging()
    im, k = load(a.image, a.device_width)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for axis, limit in ((0, im.width), (1, im.height)):
        n = 0
        while n * 4 * k < limit:
            if n % 2 and not a.fine:
                n += 1
                continue
            p = round(n * 4 * k)
            col = (255, 0, 80, 150 if n % 4 == 0 else 60) if n % 2 == 0 else (0, 120, 255, 60)
            d.line([(p, 0), (p, im.height)] if axis == 0 else [(0, p), (im.width, p)], fill=col, width=1)
            n += 1
    p = outpath(a.image, a.out, "grid")
    Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB").save(p)
    print("Strong red lines every 16, light red every 8" + (", blue every 4." if a.fine else ". Add --fine for the 4s."))
    print(p)


def contrast(a):
    if HEX.match(a.image) and a.other and HEX.match(a.other):
        fg, al = parse_hex(a.image)
        bg, _ = parse_hex(a.other)
        fg = tuple(f * al + b * (1 - al) for f, b in zip(fg, bg))
        r = ratio(lum(fg), lum(bg))
        print(f"{r:.2f}:1  {grade(r)}")
        sys.exit(0 if r >= a.need else 1)
    if not a.box:
        sys.exit("Give two hex colours, or an image with --box x,y,w,h")
    np, Image, _, ImageFilter, _ = need_imaging()
    im, k = load(a.image, a.device_width)
    x, y, w, h = (round(float(v) * k) for v in a.box.split(","))
    px = np.asarray(im.crop((x, y, x + w, y + h)), dtype=float) / 255
    if px.size == 0:
        sys.exit("The box is outside the image")
    l = np.where(px <= 0.04045, px / 12.92, ((px + 0.055) / 1.055) ** 2.4) @ np.array([0.2126, 0.7152, 0.0722])
    v = l.ravel()
    # Split into two groups by lightness. The smaller group is the text.
    lo, hi = v.min(), v.max()
    if ratio(hi, lo) < 1.15:
        sys.exit("No text found in the box: it is nearly one colour")
    t = (lo + hi) / 2
    for _ in range(30):
        m1, m2 = v[v <= t].mean(), v[v > t].mean()
        nt = (m1 + m2) / 2
        if abs(nt - t) < 1e-5:
            break
        t = nt
    if a.text:                                      # stated colour: safest over photos and glass
        rgb, _ = parse_hex(a.text)
        core = lum(rgb)
        mask = np.sqrt((((px * 255) - np.array(rgb)) ** 2).sum(axis=2)) < 48
        if not mask.any():
            sys.exit(f"No pixels close to {a.text} in the box. Check the colour and the box.")
        bg = l[~mask]
        text_is_dark = core < float(np.median(bg))
    else:
        dark, light = v[v <= t], v[v > t]
        text_is_dark = dark.size < light.size
        text, bg = (dark, light) if text_is_dark else (light, dark)
        core = np.percentile(text, 15 if text_is_dark else 85)   # ignore soft edges
        mask = (l <= t) if text_is_dark else (l > t)
    typical = ratio(core, float(np.median(bg)))
    # Worst case: the background areas closest to the text colour. Pixels next to the letters are half text
    # (soft edges), so leave out a thin band around them.
    band = max(3, 2 * round(0.9 * k) + 1)
    near = np.asarray(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.MaxFilter(band))) > 0
    clear = l[~near]
    if clear.size > 0.05 * v.size:
        bg = clear
    typical = ratio(core, float(np.median(bg)))
    worst = ratio(core, float(np.percentile(bg, 8 if text_is_dark else 92)))
    print(f"text is {'darker' if text_is_dark else 'lighter'} than its background")
    print(f"typical    {typical:.2f}:1  {grade(typical)}")
    print(f"worst case {worst:.2f}:1  {grade(worst)}")
    print("Keep the box around one line of text, with a little background on each side."
          + ("" if a.text else " Over a photo, glass or a two-tone background, add --text with the text colour."))
    sys.exit(0 if worst >= a.need else 1)


def compare(a):
    np, Image, ImageDraw, _, ImageFont = need_imaging()
    ims = [Image.open(a.image).convert("RGB"), Image.open(a.other).convert("RGB")]
    h = min(max(i.height for i in ims), 2400)
    ims = [i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in ims]
    pad, head = round(h * .03), round(h * .06)
    W = sum(i.width for i in ims) + pad * 3
    sheet = Image.new("RGB", (W, h + head + pad * 2), (236, 237, 240))
    d = ImageDraw.Draw(sheet)
    f = get_font(ImageFont, round(head * .5))
    x = pad
    for im, name in zip(ims, a.labels.split(",")):
        d.text((x, pad * .8), name.strip(), fill=(23, 25, 28), font=f)
        sheet.paste(im, (x, head + pad))
        x += im.width + pad
    p = a.out or "before-after.png"
    if not p.lower().endswith((".png", ".jpg", ".jpeg")):
        os.makedirs(p, exist_ok=True)
        p = os.path.join(p, "before-after.png")
    sheet.save(p)
    print(p)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["squint", "grid", "contrast", "compare"])
    ap.add_argument("image", help="image path, or a hex colour for contrast")
    ap.add_argument("other", nargs="?", help="second colour or second image")
    ap.add_argument("--device-width", type=int, default=390)
    ap.add_argument("--blur", type=float, default=8)
    ap.add_argument("--box")
    ap.add_argument("--text", help="text colour as hex, for text over photos, glass or mixed backgrounds")
    ap.add_argument("--fine", action="store_true", help="grid: also draw the 4 pt lines")
    ap.add_argument("--need", type=float, default=4.5, help="contrast needed to exit 0 (default 4.5)")
    ap.add_argument("--labels", default="Before,After")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.command == "compare" and not a.other:
        sys.exit("compare needs two images")
    {"squint": squint, "grid": grid, "contrast": contrast, "compare": compare}[a.command](a)


if __name__ == "__main__":
    main()
