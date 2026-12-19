#!/usr/bin/env python3
"""Aspect ratio and resolution calculator.

Standard library only. Subcommands:
  ratio 1920x1080                 aspect ratio of a resolution
  size --ratio 9:16 --width 1080  missing side for a target ratio
  crop 1920x1080 --to 9:16        largest crop of that ratio inside a frame
  pad 1920x1080 --to 9:16         canvas size when padding instead of cropping
  presets                         common platform sizes

Video encoders such as H.264 with 4:2:0 chroma need even width and
height, so sizes are rounded to even numbers unless --any is given.
"""

import argparse
import math
import sys

PRESETS = [
    ("Vertical short video (Reels, TikTok, Shorts)", "9:16", 1080, 1920),
    ("Vertical short video, lighter export", "9:16", 720, 1280),
    ("Landscape video (YouTube, 1080p)", "16:9", 1920, 1080),
    ("Landscape video (720p)", "16:9", 1280, 720),
    ("Square post", "1:1", 1080, 1080),
    ("Portrait post (tallest common feed size)", "4:5", 1080, 1350),
    ("YouTube thumbnail", "16:9", 1280, 720),
    ("Profile picture, square master", "1:1", 1080, 1080),
]


def parse_size(text):
    parts = text.lower().replace(" ", "").split("x")
    if len(parts) != 2:
        raise ValueError("size must look like 1920x1080")
    w, h = int(parts[0]), int(parts[1])
    if w <= 0 or h <= 0:
        raise ValueError("width and height must be positive")
    return w, h


def parse_ratio(text):
    parts = text.replace(" ", "").split(":")
    if len(parts) != 2:
        raise ValueError("ratio must look like 9:16")
    a, b = float(parts[0]), float(parts[1])
    if a <= 0 or b <= 0:
        raise ValueError("ratio parts must be positive")
    return a, b


def even(n):
    """Round to the nearest even integer, at least 2."""
    return max(2, int(round(n / 2.0)) * 2)


def reduced(w, h):
    g = math.gcd(w, h)
    return w // g, h // g


def orientation(w, h):
    if w > h:
        return "landscape"
    if h > w:
        return "portrait"
    return "square"


def cmd_ratio(args):
    w, h = parse_size(args.size)
    rw, rh = reduced(w, h)
    print(f"{w}x{h}")
    print(f"  aspect ratio : {rw}:{rh}  ({w / h:.4f} to 1)")
    print(f"  orientation  : {orientation(w, h)}")
    print(f"  megapixels   : {w * h / 1_000_000:.2f}")
    if w % 2 or h % 2:
        print("  note         : odd side; many video encoders need even width and height")
        print(f"                 nearest even size: {even(w)}x{even(h)}")


def cmd_size(args):
    a, b = parse_ratio(args.ratio)
    if bool(args.width) == bool(args.height):
        sys.exit("give exactly one of --width or --height")
    if args.width:
        w = args.width
        raw_h = w * b / a
        h = raw_h if args.any else even(raw_h)
        print(f"ratio {args.ratio}, width {w:g}")
        print(f"  exact height : {raw_h:.2f}")
        print(f"  use          : {int(round(w))}x{int(round(h))}")
    else:
        h = args.height
        raw_w = h * a / b
        w = raw_w if args.any else even(raw_w)
        print(f"ratio {args.ratio}, height {h:g}")
        print(f"  exact width  : {raw_w:.2f}")
        print(f"  use          : {int(round(w))}x{int(round(h))}")
    if not args.any:
        print("  (rounded to even numbers for video encoders; --any keeps exact)")


def fit(w, h, a, b, mode):
    """Return (canvas_w, canvas_h) for crop (inside) or pad (around)."""
    target = a / b
    current = w / h
    if mode == "crop":
        if current > target:      # too wide, height is the limit
            return h * target, h
        return w, w / target      # too tall, width is the limit
    else:                          # pad
        if current > target:      # too wide, canvas grows taller
            return w, w / target
        return h * target, h      # too tall, canvas grows wider


def cmd_crop(args):
    w, h = parse_size(args.size)
    a, b = parse_ratio(args.to)
    cw, ch = fit(w, h, a, b, "crop")
    if not args.any:
        cw, ch = even(cw), even(ch)
    else:
        cw, ch = int(round(cw)), int(round(ch))
    kept = cw * ch / (w * h) * 100
    print(f"crop {w}x{h} to {args.to}")
    print(f"  crop size    : {cw}x{ch}")
    print(f"  keeps        : {kept:.1f}% of the pixels")
    print(f"  removed      : {w - cw}px of width, {h - ch}px of height")
    print(f"  centered at  : x={(w - cw) // 2}, y={(h - ch) // 2} (top-left corner)")
    if kept < 60:
        print("  warning      : heavy crop; expect visible quality loss and tight framing")


def cmd_pad(args):
    w, h = parse_size(args.size)
    a, b = parse_ratio(args.to)
    cw, ch = fit(w, h, a, b, "pad")
    if not args.any:
        cw, ch = even(cw), even(ch)
    else:
        cw, ch = int(round(cw)), int(round(ch))
    filled = w * h / (cw * ch) * 100
    print(f"pad {w}x{h} to {args.to}")
    print(f"  canvas size  : {cw}x{ch}")
    print(f"  picture fills: {filled:.1f}% of the canvas")
    print(f"  bars added   : {cw - w}px of width, {ch - h}px of height in total")
    print(f"  centered at  : x={(cw - w) // 2}, y={(ch - h) // 2} (top-left corner)")


def cmd_presets(_args):
    for name, ratio, w, h in PRESETS:
        print(f"{w:>5}x{h:<5} {ratio:<6} {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("ratio", help="aspect ratio of a resolution")
    p.add_argument("size", help="for example 1920x1080")
    p.set_defaults(func=cmd_ratio)

    p = sub.add_parser("size", help="missing side for a target ratio")
    p.add_argument("--ratio", required=True, help="for example 9:16")
    p.add_argument("--width", type=float)
    p.add_argument("--height", type=float)
    p.add_argument("--any", action="store_true", help="do not round to even")
    p.set_defaults(func=cmd_size)

    for name, func, helptext in (
        ("crop", cmd_crop, "largest crop of a ratio inside a frame"),
        ("pad", cmd_pad, "canvas size when padding to a ratio"),
    ):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("size", help="for example 1920x1080")
        p.add_argument("--to", required=True, help="target ratio, for example 9:16")
        p.add_argument("--any", action="store_true", help="do not round to even")
        p.set_defaults(func=func)

    p = sub.add_parser("presets", help="common platform sizes")
    p.set_defaults(func=cmd_presets)

    args = parser.parse_args()
    try:
        args.func(args)
    except ValueError as exc:
        sys.exit(f"error: {exc}")


if __name__ == "__main__":
    main()
