#!/usr/bin/env python3
"""Compose entry.png (1024x1024) as a newspaper front page for 4 December 2026.

Layout: masthead "THE WORLD TODAY", a red date line, and a 2x2 grid of
illustrated panels (from panels.png, an AI-generated text-free 2x2 grid),
each with a dark caption bar naming the story.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (22, 24, 32)
RED = (178, 28, 28)
BAR = (18, 28, 42)
AMBER = (245, 176, 77)
WHITE = (245, 245, 240)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
DISPLAY = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Bold.ttf"

CAPTIONS = [
    ("GLOBAL MARKETS", "BITCOIN CRASHES BELOW $50,000"),
    ("WASHINGTON", "SENATE GRILLS NVIDIA CHIEF ON CHINA CHIPS"),
    ("RUSSIA", "BLAST AT NUCLEAR ARMS CENTRE KILLS 5"),
    ("UKRAINE", "DEADLY RUSSIAN STRIKES ROCK KYIV"),
]


def fit_font(draw, text, path, start_size, max_width, min_size=16):
    size = start_size
    while size > min_size:
        font = ImageFont.truetype(path, size)
        if draw.textlength(text, font=font) <= max_width:
            return font
        size -= 1
    return ImageFont.truetype(path, min_size)


def center_text(draw, cx, y, text, font, fill):
    w = draw.textlength(text, font=font)
    draw.text((cx - w / 2, y), text, font=font, fill=fill)


def quadrant(src, idx):
    """Crop quadrant idx (0=TL,1=TR,2=BL,3=BR) from the 2x2 source grid,
    shaving the white gutters/border off every edge."""
    sw, sh = src.size
    hw, hh = sw // 2, sh // 2
    x0 = (idx % 2) * hw
    y0 = (idx // 2) * hh
    shave = 14
    return src.crop((x0 + shave, y0 + shave, x0 + hw - shave, y0 + hh - shave))


def fit_crop(img, target_w, target_h):
    """Center-crop img to the target aspect, then resize to target size."""
    tw_ratio = target_w / target_h
    w, h = img.size
    ratio = w / h
    if ratio > tw_ratio:
        nw = int(h * tw_ratio)
        x = (w - nw) // 2
        img = img.crop((x, 0, x + nw, h))
    else:
        nh = int(w / tw_ratio)
        y = (h - nh) // 2
        img = img.crop((0, y, w, y + nh))
    return img.resize((target_w, target_h), Image.LANCZOS)


def main():
    src = Image.open("panels.png").convert("RGB")
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # Masthead
    title_font = fit_font(d, "THE WORLD TODAY", DISPLAY, 72, W - 80)
    center_text(d, W // 2, 26, "THE WORLD TODAY", title_font, INK)
    d.rectangle([40, 108, W - 40, 112], fill=INK)
    date_font = fit_font(d, "THURSDAY · 4 DECEMBER 2026", BOLD, 32, W - 120)
    center_text(d, W // 2, 122, "THURSDAY · 4 DECEMBER 2026", date_font, RED)
    d.rectangle([40, 164, W - 40, 167], fill=RED)

    # Grid geometry
    margin, gutter = 24, 12
    grid_top = 184
    grid_bottom = H - 20
    panel_w = (W - 2 * margin - gutter) // 2
    row_h = (grid_bottom - grid_top - gutter) // 2
    bar_h = 66
    img_h = row_h - bar_h

    for i, (kicker, headline) in enumerate(CAPTIONS):
        col, row = i % 2, i // 2
        x = margin + col * (panel_w + gutter)
        y = grid_top + row * (row_h + gutter)
        panel = fit_crop(quadrant(src, i), panel_w, img_h)
        page.paste(panel, (x, y))
        by = y + img_h
        d.rectangle([x, by, x + panel_w, by + bar_h], fill=BAR)
        k_font = ImageFont.truetype(BOLD, 17)
        d.text((x + 14, by + 7), kicker, font=k_font, fill=AMBER)
        h_font = fit_font(d, headline, BOLD, 25, panel_w - 28)
        d.text((x + 14, by + 30), headline, font=h_font, fill=WHITE)

    page.save("entry.png", optimize=True)
    print("wrote entry.png", page.size)


if __name__ == "__main__":
    main()
