#!/usr/bin/env python3
"""Make a LinkedIn-ready static (1080x1350) and caption for a blog post.

Usage:  python3 tools/make_linkedin.py <slug> [out_dir]
Reads _posts/*<slug>.md (front matter: title, category, linkedin, static_title,
static_points) and writes <out_dir>/<slug>.png and <out_dir>/<slug>.txt.
Not part of the website: don't upload the output folder.
"""
import glob
import math
import os
import sys

import cairocffi as cairo
import cairosvg
import io
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_covers import BG, PANEL, LINE, G, GT, INK, MUT, FONT, rrect, glow, wrap, MOTIF  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.rashedrahman.com"
W, H = 1080, 1350
TAGS = {"GHL Setup": "#GoHighLevel #CRM #MarketingAutomation",
        "GHL Workflows": "#GoHighLevel #MarketingAutomation #CRM",
        "GHL Lead Generation": "#GoHighLevel #LeadGeneration #MarketingAutomation",
        "GHL for Industries": "#GoHighLevel #CRM #SmallBusiness",
        "GHL Email & SMS": "#GoHighLevel #EmailMarketing #SMSMarketing",
        "GHL Reporting": "#GoHighLevel #MarketingAnalytics #CRM"}


def load(slug):
    path = glob.glob(os.path.join(ROOT, "_posts", f"*{slug}.md"))[0]
    fm = open(path, encoding="utf-8").read().split("---", 2)[1]
    return yaml.safe_load(fm)


def font(c, bold=True):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)


def static(p, out):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(s)
    c.set_source_rgb(*BG); c.paint()
    glow(c, 980, 120, 640, .24)
    glow(c, 80, 1360, 520, .10)
    x, maxw = 84, W - 168

    # Header: logo, name, category
    logo = cairosvg.svg2png(bytestring=open(os.path.join(ROOT, "favicon.svg"), "rb").read(), output_width=52, output_height=52)
    c.set_source_surface(cairo.ImageSurface.create_from_png(io.BytesIO(logo)), x, 78); c.paint()
    font(c); c.set_font_size(26); c.set_source_rgb(*INK); c.move_to(x + 68, 101); c.show_text("Rashed Rahman")
    font(c, False); c.set_font_size(21); c.set_source_rgb(*MUT); c.move_to(x + 68, 128); c.show_text("GoHighLevel CRM Specialist")
    font(c); c.set_font_size(22)
    cat = p["category"]; cw = c.text_extents(cat)[4] + 40
    rrect(c, W - x - cw, 84, cw, 46, 23); c.set_source_rgba(*G, .14); c.fill()
    c.set_source_rgb(*GT); c.move_to(W - x - cw + 20, 114); c.show_text(cat)

    # Headline
    title = p.get("static_title") or p["title"]
    size = 80
    while True:
        lines = wrap(c, title, size, maxw)
        if len(lines) * size * 1.08 <= 360 or size <= 48:
            break
        size -= 2
    y = 250 + size
    c.set_source_rgb(*INK)
    for ln in lines:
        c.move_to(x, y); c.show_text(ln); y += size * 1.08

    # Points
    pts = p.get("static_points") or []
    y += 40
    for pt in pts[:4]:
        font(c, False); c.set_font_size(32)
        pl = wrap(c, pt, 32, maxw - 120)
        h = 44 + len(pl) * 42
        rrect(c, x, y, maxw, h, 22); c.set_source_rgba(*PANEL, .95); c.fill_preserve()
        c.set_source_rgb(*LINE); c.set_line_width(2); c.stroke()
        c.arc(x + 46, y + h / 2, 16, 0, 2 * math.pi); c.set_source_rgb(*G); c.fill()
        c.set_source_rgb(*BG); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(x + 38, y + h / 2); c.line_to(x + 44, y + h / 2 + 6); c.line_to(x + 55, y + h / 2 - 6); c.stroke()
        c.set_source_rgb(*INK)
        ty = y + 22 + 32
        for ln in pl:
            c.move_to(x + 90, ty); c.show_text(ln); ty += 42
        y += h + 18

    # Footer
    c.set_source_rgb(*LINE); c.rectangle(x, H - 150, maxw, 2); c.fill()
    font(c); c.set_font_size(28); c.set_source_rgb(*INK); c.move_to(x, H - 92); c.show_text("Full guide in the comments")
    font(c, False); c.set_font_size(24); c.set_source_rgb(*GT)
    t = "rashedrahman.com/blog"; c.move_to(W - x - c.text_extents(t)[4], H - 92); c.show_text(t)
    s.write_to_png(out)


def caption(p, slug):
    link = f"{SITE}/blog/{slug}"
    tags = p.get("linkedin_tags") or TAGS.get(p["category"], "#GoHighLevel #CRM #MarketingAutomation")
    return (p["linkedin"].strip() + f"\n\n{tags}\n\n"
            f"--- First comment (post right after publishing) ---\n\nFull guide: {link}\n")


if __name__ == "__main__":
    slug = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "..", "linkedin")
    os.makedirs(out, exist_ok=True)
    p = load(slug)
    static(p, os.path.join(out, slug + ".png"))
    open(os.path.join(out, slug + ".txt"), "w", encoding="utf-8").write(caption(p, slug))
    print("ok", out)
