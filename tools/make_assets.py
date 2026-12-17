#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#eab308"; ACCENT2 = "#f59e0b"

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()

def hx(c):
    return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))

SLIDERS = [("OPENINGS", "12", 0.20), ("APPLICANTS / OPENING", "18", 0.23),
           ("CONVERSION %", "4.0", 0.18), ("COST PER HIRE", "3200", 0.21),
           ("RECRUITER HOURS", "240", 0.30), ("WINDOW (DAYS)", "60", 0.31)]

def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (20, 15, 2)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(20 + 14 * y / H), int(15 + 10 * y / H), int(2 + 4 * y / H)))
    d.ellipse([-180, -220, 420, 320], fill=hx(ACCENT) + (52,))
    d.ellipse([820, 420, 1360, 900], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(250, 204, 21, 80))
    d.text((72, 50), "ARA 1274 · Recruitment Simulator", font=font(25, True), fill=(254, 249, 195))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(42, 26, 0) if i == 0 else (254, 240, 138))
    d.text((52, 118), "Drag the sliders · live result", font=font(30, True), fill=(254, 252, 232))
    # slider panel (hero)
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 15), outline=(250, 204, 21, 70), width=2)
    for i, (lab, val, frac) in enumerate(SLIDERS):
        y = 218 + i * 76
        f = min(0.95, frac + 0.35 * t) if i in (1, 2) else frac
        d.text((84, y), lab, font=font(18, True), fill=(231, 217, 168))
        d.text((560, y - 6), val, font=font(26, True), fill=hx("#facc15"))
        d.rounded_rectangle([84, y + 34, 664, y + 48], 7, fill=(255, 255, 255, 40))
        d.rounded_rectangle([84, y + 34, 84 + 580 * f, y + 48], 7, fill=hx(ACCENT))
        cx = 84 + 580 * f
        d.ellipse([cx - 15, y + 26, cx + 15, y + 56], fill=hx("#fde047"), outline=(255, 247, 204), width=3)
    # KPI cards
    hires = 8.6 + 2.2 * t
    cards = [("EXPECTED HIRES", f"{hires:.1f} / 12"), ("FILL RATE", f"{int(72 + 18 * t)}%"),
             ("TOTAL COST", f"{int(45648 - 12000 * t):,}")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28, fill=(255, 255, 255, 18), outline=(250, 204, 21, 70))
        d.text((762, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    # scenario bars
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=(255, 255, 255, 14), outline=(250, 204, 21, 60))
    for i, (lab, f) in enumerate([("Steady", 0.59), ("Referral", 0.43), ("Agency", 1.0)]):
        y = 592 + i * 32
        d.text((762, y), lab, font=font(17, True), fill=(254, 243, 199))
        d.rounded_rectangle([872, y + 2, 1122, y + 18], 8, fill=(255, 255, 255, 35))
        d.rounded_rectangle([872, y + 2, 872 + 250 * f, y + 18], 8, fill=hx(ACCENT if i != 1 else ACCENT2))
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
