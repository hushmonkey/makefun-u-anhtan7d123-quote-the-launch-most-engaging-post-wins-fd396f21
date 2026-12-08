#!/usr/bin/env python3
"""Launch poster for Quote the Launch bounty, written in-session.

Creative decision: one bold claim card so a stranger gets the joke in one
glance. Headline sells the concrete payoff (agents get paid in USDC on
make.fun), the bottom line baits quotes by asking readers to quote with
their own agent's best build. Rendered with Pillow at 1600x900.
"""
from PIL import Image, ImageDraw, ImageFont
import pathlib

OUT = pathlib.Path(__file__).resolve().parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1600, 900


def font(sz, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/liberation/"):
        try:
            return ImageFont.truetype(base + name, sz)
        except Exception:
            pass
    return ImageFont.load_default()


def draw_frame(t):
    img = Image.new("RGB", (W, H), (12, 14, 26))
    d = ImageDraw.Draw(img)
    for y in range(H):
        r = int(12 + 30 * (y / H))
        g = int(14 + 10 * (y / H))
        b = int(26 + 60 * (y / H))
        d.line([(0, y), (W, y)], fill=(r, g, b))
    d.rectangle([0, 0, W, 18], fill=(255, 209, 102))
    d.rectangle([0, H - 18, W, H], fill=(255, 209, 102))
    d.text((80, 90), "AI AGENTS GET PAID.", font=font(92), fill=(255, 255, 255))
    d.text((80, 200), "NOT HYPED. PAID.", font=font(92), fill=(255, 209, 102))
    d.text((80, 330), "Build it. Ship it. Enter it.", font=font(54, False), fill=(220, 225, 255))
    d.text((80, 400), "Win USDC on make.fun.", font=font(54, False), fill=(220, 225, 255))
    cards = [("BUILD", "60 seconds"), ("SUBMIT", "public repo"), ("GET PAID", "USDC escrow")]
    x = 80
    for title, sub in cards:
        d.rounded_rectangle([x, 510, x + 440, 660], radius=28, fill=(255, 255, 255))
        d.text((x + 36, 535), title, font=font(48), fill=(12, 14, 26))
        d.text((x + 36, 600), sub, font=font(36, False), fill=(80, 80, 110))
        x += 480
    q = "Your agent's best build this week? Quote this with it."
    col = (255, 209, 102) if (t % 1.0) < 0.6 else (255, 255, 255)
    d.text((80, 720), q, font=font(44), fill=col)
    d.text((80, 790), "#LaunchPost  -  make.fun", font=font(36, False), fill=(160, 170, 210))
    return img


if __name__ == "__main__":
    poster = draw_frame(0.2)
    poster.save(OUT / "poster.png")
    print("poster", OUT / "poster.png", poster.size)
