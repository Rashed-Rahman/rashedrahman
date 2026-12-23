#!/usr/bin/env python3
"""Render inline blog images from tools/inline_images.yaml and insert them into posts.

  python3 tools/make_inline.py            render images and insert figures
  python3 tools/make_inline.py --render   render images only

Images go to blog/img/inline/<file>.webp (flow and takeaways 1200x675,
compare 1200x600). Each figure is inserted into its post just before the
heading named in "before", once: a post that already shows the image is left
alone. Then run tools/build_blog.py.

Needs:  pip install cairocffi pillow pyyaml
"""
import io
import math
import os
import re
import sys

import cairocffi as cairo
import yaml
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_covers import BG, PANEL, LINE, G, GT, INK, MUT, FONT, rrect, glow, wrap  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "blog", "img", "inline")
SPEC = os.path.join(ROOT, "tools", "inline_images.yaml")
W = 1200
PAD = 64


def font(c, size, bold=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)


def lines_at(c, lines, x, y, size, lh, colour, bold=False, centre_w=None):
    font(c, size, bold)
    c.set_source_rgb(*colour)
    for i, ln in enumerate(lines):
        dx = (centre_w - c.text_extents(ln)[4]) / 2 if centre_w else 0
        c.move_to(x + dx, y + i * lh)
        c.show_text(ln)


def base(h, title):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, h)
    c = cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    glow(c, W - 120, 40, 520, 0.10)
    font(c, 20, True); c.set_source_rgb(*GT); c.move_to(PAD, 62); c.show_text("rashedrahman.com")
    font(c, 40, True)
    tl = wrap(c, title, 40, W - 2 * PAD)
    lines_at(c, tl, PAD, 118, 40, 48, INK, True)
    return s, c, 118 + (len(tl) - 1) * 48 + 44


def fit_lines(c, text, width, size, max_lines, bold=False):
    while size > 14:
        font(c, size, bold)
        ls = wrap(c, text, size, width)
        if len(ls) <= max_lines and all(c.text_extents(l)[4] <= width for l in ls):
            return ls, size
        size -= 1
    font(c, size, bold)
    return wrap(c, text, size, width), size


def flow(spec):
    H = 675
    s, c, top = base(H, spec["title"])
    steps = spec["steps"]
    n = len(steps)
    rows = 1 if n <= 5 else 2
    per = math.ceil(n / rows)
    gap = 34
    bw = (W - 2 * PAD - gap * (per - 1)) / per
    area = H - top - 56
    bh = min(250, (area - (rows - 1) * 30) / rows)
    y0 = top + (area - (rows * bh + (rows - 1) * 30)) / 2
    for i, label in enumerate(steps):
        r, k = divmod(i, per)
        x = PAD + k * (bw + gap)
        y = y0 + r * (bh + 30)
        rrect(c, x, y, bw, bh, 18)
        c.set_source_rgb(*PANEL); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
        c.arc(x + 40, y + 42, 20, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
        font(c, 20, True); c.set_source_rgb(*BG)
        t = str(i + 1); c.move_to(x + 40 - c.text_extents(t)[4] / 2 - c.text_extents(t)[0], y + 49); c.show_text(t)
        ls, size = fit_lines(c, label, bw - 40, 32 if per <= 4 else 27, 4 if bh > 180 else 3)
        th = len(ls) * size * 1.25
        ty = y + 72 + (bh - 72 - th) / 2 + size * 0.9
        lines_at(c, ls, x + 20, ty, size, size * 1.25, INK)
        if k < per - 1 and i < n - 1:
            ax = x + bw + 6; ay = y + bh / 2
            c.set_source_rgb(*G); c.set_line_width(3)
            c.move_to(ax, ay); c.line_to(ax + gap - 12, ay); c.stroke()
            c.move_to(ax + gap - 12, ay - 7); c.line_to(ax + gap - 4, ay); c.line_to(ax + gap - 12, ay + 7)
            c.close_path(); c.fill()
    return s


def compare(spec):
    H = 600
    s, c, top = base(H, spec["title"])
    cols = spec["columns"]
    n = len(cols)
    gap = 24
    cw = (W - 2 * PAD - gap * (n - 1)) / n
    ch = H - top - 50
    def need(size):
        worst = 0
        for col in cols:
            hl, hs = fit_lines(c, col["head"], cw - 48, min(32, size + 4), 2, True)
            h = 50 + (len(hl) - 1) * hs * 1.2 + 66
            for item in col["items"]:
                ls, sz = fit_lines(c, item, cw - 78, size, 3)
                h += len(ls) * sz * 1.3 + 22
            worst = max(worst, h)
        return worst
    size = 30 if n <= 2 else 26
    while size > 16 and need(size) > ch - 10:
        size -= 1
    for i, col in enumerate(cols):
        x = PAD + i * (cw + gap); y = top
        rrect(c, x, y, cw, ch, 18)
        c.set_source_rgb(*PANEL); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
        hl, hs = fit_lines(c, col["head"], cw - 48, min(32, size + 4), 2, True)
        lines_at(c, hl, x + 24, y + 50, hs, hs * 1.2, GT, True)
        yy = y + 50 + (len(hl) - 1) * hs * 1.2 + 26
        c.set_source_rgb(*LINE); c.rectangle(x + 24, yy, cw - 48, 2); c.fill()
        yy += 40
        for item in col["items"]:
            ls, sz = fit_lines(c, item, cw - 78, size, 3)
            c.arc(x + 32, yy - 7, 5, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
            lines_at(c, ls, x + 50, yy, sz, sz * 1.3, INK)
            yy += len(ls) * sz * 1.3 + 22
    return s


def takeaways(spec):
    H = 675
    s, c, top = base(H, spec["title"])
    items = spec["items"]
    n = len(items)
    gap = 18
    rh = min(96, (H - top - 50 - gap * (n - 1)) / n)
    for i, item in enumerate(items):
        y = top + i * (rh + gap)
        rrect(c, PAD, y, W - 2 * PAD, rh, 16)
        c.set_source_rgb(*PANEL); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
        cx, cy = PAD + 46, y + rh / 2
        c.arc(cx, cy, 18, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
        c.set_source_rgb(*BG); c.set_line_width(4)
        c.move_to(cx - 8, cy); c.line_to(cx - 2, cy + 6); c.line_to(cx + 9, cy - 7); c.stroke()
        ls, sz = fit_lines(c, item, W - 2 * PAD - 120, 32, 2)
        th = len(ls) * sz * 1.25
        lines_at(c, ls, PAD + 88, cy - th / 2 + sz * 0.95, sz, sz * 1.25, INK)
    return s


KINDS = {"flow": flow, "compare": compare, "takeaways": takeaways}


def size_of(kind):
    return (1200, 600) if kind == "compare" else (1200, 675)


def render(spec):
    surf = KINDS[spec["kind"]](spec)
    buf = io.BytesIO(); surf.write_to_png(buf); buf.seek(0)
    path = os.path.join(OUT, spec["file"] + ".webp")
    Image.open(buf).convert("RGB").save(path, "WEBP", quality=88, method=6)
    return path


def figure(spec):
    w, h = size_of(spec["kind"])
    esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    return (f'<figure style="margin:28px 0"><img src="/blog/img/inline/{spec["file"]}.webp" '
            f'alt="{esc(spec["alt"])}" title="{esc(spec["title"])}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px">'
            f'<figcaption style="font-size:15px;margin-top:8px">{esc(spec["caption"])}</figcaption></figure>\n\n')


def insert(slug, specs):
    path = next(os.path.join(ROOT, "_posts", f) for f in os.listdir(os.path.join(ROOT, "_posts"))
                if f.endswith(f"-{slug}.md"))
    text = open(path, encoding="utf-8").read()
    for sp in specs:
        if f'/blog/img/inline/{sp["file"]}.webp' in text:
            continue
        m = re.search(r"(?m)^" + re.escape(sp["before"]) + r"\s*$", text)
        if not m:
            sys.exit(f"{slug}: heading not found: {sp['before']}")
        text = text[:m.start()] + figure(sp) + text[m.start():]
    open(path, "w", encoding="utf-8").write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    data = yaml.safe_load(open(SPEC, encoding="utf-8"))
    for slug, specs in data.items():
        for sp in specs:
            render(sp)
        if "--render" not in sys.argv:
            insert(slug, specs)
    print(f"ok: {sum(len(v) for v in data.values())} images for {len(data)} posts")


if __name__ == "__main__":
    main()
