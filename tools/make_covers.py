#!/usr/bin/env python3
"""Make a branded feature image for each blog post.

Writes blog/img/<slug>.png (1200x630, used for social sharing) and
blog/img/<slug>.webp (shown on the site). A post can use its own image
instead by adding  image: /blog/img/my-photo.webp  to its front matter.

Needs:  pip install cairocffi cairosvg pillow
"""
import io
import re
import math
import os

import cairocffi as cairo
import cairosvg
from PIL import Image

W, H = 1200, 630
BG = (0x0A / 255, 0x1A / 255, 0x0E / 255)
PANEL = (0x0E / 255, 0x22 / 255, 0x13 / 255)
LINE = (0x1E / 255, 0x38 / 255, 0x23 / 255)
G = (0x61 / 255, 0xC5 / 255, 0x58 / 255)
GT = (0x7B / 255, 0xD8 / 255, 0x73 / 255)
INK = (0xEE / 255, 0xF5 / 255, 0xEC / 255)
MUT = (0x9F / 255, 0xB7 / 255, 0xA2 / 255)
FONT = "Inter Display"


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def glow(c, x, y, r, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *G, a)
    g.add_color_stop_rgba(1, *G, 0)
    c.set_source(g)
    c.paint()


def wrap(c, text, size, width):
    c.set_font_size(size)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if c.text_extents(t)[4] <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def stroke(c, w=6, col=G):
    c.set_source_rgb(*col)
    c.set_line_width(w)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def star(c, cx, cy, r):
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    c.close_path()


# Each motif draws inside the panel centred on (cx, cy).
def m_crm(c, cx, cy):
    pts = [(-112, -120), (-122, 0), (-112, 120), (112, -120), (122, 0), (112, 120)]
    for dx, dy in pts:
        c.move_to(cx, cy)
        c.line_to(cx + dx, cy + dy)
    stroke(c, 4, LINE)
    for dx, dy in pts:
        rrect(c, cx + dx - 30, cy + dy - 18, 60, 36, 11)
        c.set_source_rgb(*PANEL); c.fill_preserve(); stroke(c, 4, G)
    c.arc(cx, cy, 62, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
    c.set_source_rgb(*BG); c.set_font_size(30)
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    t = "CRM"; e = c.text_extents(t); c.move_to(cx - e[4] / 2, cy + 11); c.show_text(t)


def m_dental(c, cx, cy):
    s, x, y = 1.25, cx, cy - 30
    c.move_to(x, y - 60 * s)
    c.curve_to(x + 30 * s, y - 80 * s, x + 90 * s, y - 80 * s, x + 90 * s, y - 20 * s)
    c.curve_to(x + 90 * s, y + 30 * s, x + 65 * s, y + 50 * s, x + 55 * s, y + 110 * s)
    c.curve_to(x + 50 * s, y + 130 * s, x + 30 * s, y + 130 * s, x + 25 * s, y + 105 * s)
    c.curve_to(x + 18 * s, y + 70 * s, x - 18 * s, y + 70 * s, x - 25 * s, y + 105 * s)
    c.curve_to(x - 30 * s, y + 130 * s, x - 50 * s, y + 130 * s, x - 55 * s, y + 110 * s)
    c.curve_to(x - 65 * s, y + 50 * s, x - 90 * s, y + 30 * s, x - 90 * s, y - 20 * s)
    c.curve_to(x - 90 * s, y - 80 * s, x - 30 * s, y - 80 * s, x, y - 60 * s)
    c.close_path()
    stroke(c, 7)
    for i in range(5):
        star(c, cx - 112 + i * 56, cy + 165, 20); c.set_source_rgb(*G); c.fill()


def m_email(c, cx, cy):
    x, y, w, h = cx - 130, cy - 120, 260, 170
    rrect(c, x, y, w, h, 18); stroke(c, 7)
    c.move_to(x + 14, y + 18); c.line_to(cx, y + 100); c.line_to(x + w - 14, y + 18); stroke(c, 7)
    for i, (lab, f) in enumerate([(100, 1.0), (31, .45), (3, .12)]):
        by = cy + 95 + i * 34
        rrect(c, cx - 130, by, 260, 14, 7); c.set_source_rgb(*LINE); c.fill()
        rrect(c, cx - 130, by, max(14, 260 * f), 14, 7); c.set_source_rgb(*G); c.fill()


def m_search(c, cx, cy):
    rrect(c, cx - 150, cy - 130, 300, 60, 30); stroke(c, 5, LINE)
    c.arc(cx + 112, cy - 100, 13, 0, 2 * math.pi); stroke(c, 5, G)
    c.move_to(cx + 122, cy - 90); c.line_to(cx + 132, cy - 80); stroke(c, 5, G)
    for i, wd in enumerate([280, 220, 250]):
        rrect(c, cx - 150, cy - 30 + i * 38, wd, 14, 7); c.set_source_rgb(*LINE); c.fill()
    rrect(c, cx - 150, cy + 92, 300, 72, 18); c.set_source_rgb(*G); c.fill()
    for dx, r in [(-108, 16), (-72, 9)]:
        star(c, cx + dx, cy + 128, r); c.set_source_rgb(*BG); c.fill()
    for i, wd in enumerate([170, 130]):
        rrect(c, cx - 50, cy + 112 + i * 22, wd, 10, 5); c.set_source_rgb(*BG); c.fill()


def m_ads(c, cx, cy):
    for r in (140, 98, 56):
        c.arc(cx, cy, r, 0, 2 * math.pi); stroke(c, 7 if r != 140 else 5, G if r != 140 else LINE)
    c.arc(cx, cy, 22, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
    c.move_to(cx + 125, cy - 125); c.line_to(cx + 8, cy - 8); stroke(c, 7)


def m_bars(c, cx, cy):
    vals = [.3, .45, .4, .62, .7, .95]
    for i, v in enumerate(vals):
        h = 300 * v
        rrect(c, cx - 165 + i * 58, cy + 150 - h, 40, h, 8)
        c.set_source_rgb(*(G if i == len(vals) - 1 else LINE)); c.fill()


def m_social(c, cx, cy):
    rrect(c, cx - 160, cy - 140, 230, 120, 26); stroke(c, 6, LINE)
    rrect(c, cx - 70, cy - 10, 230, 120, 26); c.set_source_rgb(*G); c.fill()
    hx, hy = cx + 45, cy + 50
    c.move_to(hx, hy + 30)
    c.curve_to(hx - 50, hy - 5, hx - 30, hy - 45, hx, hy - 20)
    c.curve_to(hx + 30, hy - 45, hx + 50, hy - 5, hx, hy + 30)
    c.set_source_rgb(*BG); c.fill()


def m_case(c, cx, cy):
    c.move_to(cx - 170, cy + 140); c.line_to(cx + 170, cy + 140); stroke(c, 4, LINE)
    pts = [(-170, 110), (-100, 80), (-40, 95), (30, 20), (90, 0), (170, -120)]
    for i, (dx, dy) in enumerate(pts):
        (c.move_to if i == 0 else c.line_to)(cx + dx, cy + dy)
    stroke(c, 8)
    c.arc(cx + 170, cy - 120, 14, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()


def m_flow(c, cx, cy):
    ys = [-150, -50, 50, 150]
    for i in range(3):
        c.move_to(cx, cy + ys[i] + 26); c.line_to(cx, cy + ys[i + 1] - 26); stroke(c, 5, LINE)
    for i, y in enumerate(ys):
        if i == 2:
            c.move_to(cx, cy + y - 34); c.line_to(cx + 60, cy + y); c.line_to(cx, cy + y + 34); c.line_to(cx - 60, cy + y); c.close_path()
            stroke(c, 6, G)
            c.move_to(cx + 60, cy + y); c.line_to(cx + 130, cy + y); c.line_to(cx + 130, cy + 150); stroke(c, 5, LINE)
        else:
            rrect(c, cx - 110, cy + y - 26, 220, 52, 14)
            if i == 0:
                c.set_source_rgb(*G); c.fill()
            else:
                c.set_source_rgb(*PANEL); c.fill_preserve(); stroke(c, 5, G)


MOTIF = {"GHL Setup": m_crm, "GHL Workflows": m_flow, "GHL Lead Generation": m_ads,
         "GHL for Industries": m_social, "GHL Email & SMS": m_email, "GHL Reporting": m_bars,
"CRM & Automation": m_crm, "Dental Marketing": m_dental, "Email Marketing": m_email,
         "SEO & AI Search": m_search, "Paid Ads": m_ads, "Analytics": m_bars,
         "Social Media": m_social, "Case Studies": m_case}


def make(post, root):
    logo = cairosvg.svg2png(bytestring=open(os.path.join(root, "favicon.svg"), "rb").read(),
                            output_width=44, output_height=44)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    glow(c, 1050, 120, 520, .22)
    glow(c, 120, 640, 420, .10)

    # Illustration panel
    px, py, pw, ph = 770, 75, 360, 480
    rrect(c, px, py, pw, ph, 28)
    c.set_source_rgba(*PANEL, .92); c.fill_preserve(); stroke(c, 2, LINE)
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    MOTIF.get(post["category"], m_case)(c, px + pw / 2, py + ph / 2)

    # Text
    x, maxw = 72, 640
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(24); c.set_source_rgb(*GT); c.move_to(x, 118); c.show_text(post["category"])
    title = post.get("cover_title") or re.sub(r"\s*\([^)]*\)\s*$", "", post["title"])
    size = 66
    while True:
        lines = wrap(c, title, size, maxw)
        if len(lines) * size * 1.12 <= 330 or size <= 36:
            break
        size -= 2
    lh = size * 1.12
    c.set_source_rgb(*INK)
    y = 118 + 40 + size
    for ln in lines:
        c.move_to(x, y); c.show_text(ln); y += lh

    img = cairo.ImageSurface.create_from_png(io.BytesIO(logo))
    c.set_source_surface(img, x, H - 72 - 44); c.paint()
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(22); c.set_source_rgb(*MUT); c.move_to(x + 60, H - 72 - 14)
    c.show_text("Rashed Rahman  ·  rashedrahman.com")

    out = os.path.join(root, "blog", "img")
    os.makedirs(out, exist_ok=True)
    png = os.path.join(out, post["slug"] + ".png")
    s.write_to_png(png)
    Image.open(png).convert("RGB").save(os.path.join(out, post["slug"] + ".webp"), quality=84)
