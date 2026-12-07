#!/usr/bin/env python3
"""
side_by_side.py - combine a BEFORE and AFTER screenshot into one labelled comparison image.

Usage:
  python side_by_side.py before.png after.png out.png [--labels "Before,After"] [--max-height 1800]

Needs Pillow:  pip install pillow
"""
import argparse
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('before')
    ap.add_argument('after')
    ap.add_argument('out')
    ap.add_argument('--labels', default='Before,After')
    ap.add_argument('--max-height', type=int, default=1800)
    a = ap.parse_args()

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        sys.exit("Pillow missing. Install with: pip install pillow")

    imgs = [Image.open(a.before).convert('RGB'), Image.open(a.after).convert('RGB')]
    target_h = min(max(i.height for i in imgs), a.max_height)
    imgs = [i.resize((max(1, round(i.width * target_h / i.height)), target_h)) for i in imgs]

    gap, pad, label_h = 48, 48, 72
    width = sum(i.width for i in imgs) + gap + pad * 2
    height = target_h + label_h + pad * 2
    canvas = Image.new('RGB', (width, height), (236, 236, 236))
    draw = ImageDraw.Draw(canvas)

    font = None
    for cand in ('DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'Arial Bold.ttf'):
        try:
            font = ImageFont.truetype(cand, 34)
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default()

    labels = [s.strip() for s in a.labels.split(',')][:2] + ['', '']
    x = pad
    for img, label in zip(imgs, labels):
        draw.text((x, pad), label, fill=(20, 20, 20), font=font)
        canvas.paste(img, (x, pad + label_h))
        x += img.width + gap

    canvas.save(a.out)
    print(a.out)


if __name__ == '__main__':
    main()
