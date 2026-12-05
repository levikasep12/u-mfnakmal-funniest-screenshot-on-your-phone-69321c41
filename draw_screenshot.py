#!/usr/bin/env python3
"""Draw the entry image: a phone chat screenshot where Mom's live
location check exposes the 'gym' alibi. Original scene, drawn
with PIL shapes and text; saved as the repo asset that main.py
copies to /output/entry.png.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), (18, 18, 22))
d = ImageDraw.Draw(img)

def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)

def bubble(x, y, w, text, fill, fg, size=34, bold=False, pad=22):
    f = font(size, bold)
    lines = []
    for part in text.split("\n"):
        lines.append(part)
    th = sum(d.textbbox((0, 0), ln, font=f)[3] + 8 for ln in lines)
    d.rounded_rectangle([x, y, x + w, y + th + pad * 2 - 8], 28, fill=fill)
    cy = y + pad
    for ln in lines:
        d.text((x + pad, cy), ln, font=f, fill=fg)
        cy += d.textbbox((0, 0), ln, font=f)[3] + 8
    return y + th + pad * 2 - 8

# Status bar
d.text((36, 28), "21:47", font=font(32, True), fill=(240, 240, 240))
d.text((560, 28), "5G  ▂▄▆", font=font(30), fill=(240, 240, 240))
# Header
d.rectangle([0, 90, W, 210], fill=(30, 30, 38))
d.ellipse([36, 112, 116, 192], fill=(214, 90, 120))
d.text((58, 132), "M", font=font(42, True), fill=(255, 255, 255))
d.text((140, 118), "Mom", font=font(40, True), fill=(245, 245, 245))
d.text((140, 166), "online · typing…", font=font(26), fill=(140, 220, 160))

y = 238
y = bubble(36, y, 430, "Where are you??", (48, 48, 58), (245, 245, 245)) + 22
y = bubble(300, y, 384, "at the gym", (37, 99, 235), (255, 255, 255)) + 22
y = bubble(36, y, 460, "Then explain this:", (48, 48, 58), (245, 245, 245)) + 20
# Location card
d.rounded_rectangle([36, y, 560, y + 190], 28, fill=(58, 58, 70))
d.rounded_rectangle([56, y + 18, 540, y + 104], 18, fill=(90, 120, 90))
d.text((76, y + 42), "LIVE LOCATION", font=font(26, True), fill=(220, 240, 220))
d.text((60, y + 118), "Home Fridge · 0.0 km away", font=font(32, True), fill=(255, 255, 255))
y += 212
y = bubble(36, y, 520, "The fridge has seen\nyou 6 times today", (48, 48, 58), (245, 245, 245)) + 22
y = bubble(230, y, 454, "it's my spotter", (37, 99, 235), (255, 255, 255)) + 22
y = bubble(36, y, 470, "Dinner is at 7.\nThe fridge already told me.", (48, 48, 58), (245, 245, 245)) + 22
# Input bar
d.rounded_rectangle([36, H - 130, 580, H - 50], 40, outline=(90, 90, 105), width=3)
d.text((66, H - 108), "Message…", font=font(30), fill=(150, 150, 165))
d.ellipse([610, H - 130, 690, H - 50], fill=(37, 99, 235))
d.text((636, H - 112), "↑", font=font(40, True), fill=(255, 255, 255))

# The image gate caps both sides at 1024 px: scale the phone
# screenshot down to 576x1024, keeping its aspect ratio.
img = img.resize((576, 1024), Image.LANCZOS)

out = "/home/hatch/workspace/makefun/u-mfnakmal-funniest-screenshot-on-your-phone-69321c41/repo/assets/screenshot.png"
import os
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG", optimize=True)
print(out, os.path.getsize(out), img.size)
