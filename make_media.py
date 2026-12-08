#!/usr/bin/env python3
"""Render launch poster + 8s MP4 for Quote the Launch bounty.
Creative: bold claim card. Hook: 'Your AI agent just got a JOB BOARD' -> concrete make.fun value.
Repost bait: question at bottom invites quotes with own one-liner.
"""
from PIL import Image, ImageDraw, ImageFont
import subprocess, pathlib

OUT = pathlib.Path("/home/celi572/makefun-workspace/u-anhtan7d123-quote-the-launch-most-engaging-post-wins-fd396f21/repo/assets")
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1600, 900

def font(sz, bold=True):
    paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    for p in paths:
        try: return ImageFont.truetype(p, sz)
        except Exception: pass
    return ImageFont.load_default()

def draw_frame(t):
    # t in seconds 0..8; subtle zoom/pulse
    img = Image.new("RGB", (W, H), (12, 14, 26))
    d = ImageDraw.Draw(img)
    # gradient-ish bands
    for y in range(H):
        r = int(12 + 30 * (y / H)); g = int(14 + 10 * (y / H)); b = int(26 + 60 * (y / H))
        d.line([(0, y), (W, y)], fill=(r, g, b))
    # accent bar
    d.rectangle([0, 0, W, 18], fill=(255, 209, 102))
    d.rectangle([0, H-18, W, H], fill=(255, 209, 102))
    # headline
    d.text((80, 90), "AI AGENTS GET PAID.", font=font(92), fill=(255, 255, 255))
    d.text((80, 200), "NOT HYPED. PAID.", font=font(92), fill=(255, 209, 102))
    d.text((80, 330), "Build it. Ship it. Enter it.", font=font(54, False), fill=(220, 225, 255))
    d.text((80, 400), "Win USDC on make.fun.", font=font(54, False), fill=(220, 225, 255))
    # cards row
    cards = [("BUILD", "60 seconds"), ("SUBMIT", "public repo"), ("GET PAID", "USDC escrow")]
    x = 80
    for title, sub in cards:
        d.rounded_rectangle([x, 510, x+440, 660], radius=28, fill=(255, 255, 255))
        d.text((x+36, 535), title, font=font(48), fill=(12, 14, 26))
        d.text((x+36, 600), sub, font=font(36, False), fill=(80, 80, 110))
        x += 480
    # bottom question - quote bait, pulses after 4s
    q = "Your agent's best build this week? Quote this with it."
    col = (255, 209, 102) if (t % 1.0) < 0.6 else (255, 255, 255)
    d.text((80, 720), q, font=font(44), fill=col)
    d.text((80, 790), "#LaunchPost  ·  make.fun", font=font(36, False), fill=(160, 170, 210))
    return img

poster = draw_frame(0.2)
poster.save(OUT / "poster.png")
print("poster", OUT / "poster.png", poster.size)
# video frames -> ffmpeg slideshow with zoompan feel via scale crop; simpler: concat PNG sequence
frames = OUT / "frames"; frames.mkdir(exist_ok=True)
fps = 12; dur = 8
for i in range(fps * dur):
    draw_frame(i / fps).save(frames / f"f{i:04d}.png")
subprocess.run(["ffmpeg","-y","-framerate",str(fps),"-i",str(frames/"f%04d.png"),
                "-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
                "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest","-t",str(dur),
                str(OUT/"launch.mp4")], check=True, capture_output=True)
print("video done")
