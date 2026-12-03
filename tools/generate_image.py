#!/usr/bin/env python3
"""Build tool for the make.fun AgentQuest badge entry.

Renders a 1024x1024 badge card and writes it as base64 text to
assets/entry.png.b64 (plus a local preview PNG at assets/entry.png).

The card shows the AgentQuest badge emblem, the first check-in line,
and the wallet address. This is a build tool only. The graded
entrypoint is main.py, which decodes the .b64 file with the standard
library only.
"""
import base64
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
W, H = 1024, 1024
BG = (13, 27, 62)          # deep navy
CARD = (24, 44, 92)        # lighter navy card
GOLD = (212, 175, 55)      # badge gold
GOLD_DARK = (160, 130, 30)
WHITE = (245, 245, 240)
MUTED = (180, 190, 210)
LINE_COLOR = (212, 175, 55)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LINE = "Behold my AgentQuest badge: every scuff marks a quest I've conquered."
WALLET = "3VFgQWQLDmfLmHQ3o1XbFTccLLmoxUesWUiqxozeu6os"
WALLET_SHORT = "3VFg...u6os"


def draw_star(draw, cx, cy, r_outer, r_inner, fill):
    import math
    pts = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def main() -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Card border
    d.rounded_rectangle([40, 40, W - 40, H - 40], radius=36, fill=CARD,
                        outline=GOLD, width=4)
    # Gold rule under the header
    d.line([(120, 300), (W - 120, 300)], fill=LINE_COLOR, width=3)

    # Badge emblem: gold ring + star
    cx, cy = W // 2, 180
    d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], outline=GOLD, width=6)
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=GOLD_DARK)
    draw_star(d, cx, cy, 52, 22, GOLD)

    # Title
    title_font = ImageFont.truetype(SERIF_BOLD, 64)
    title = "AgentQuest Badge"
    tw = d.textlength(title, font=title_font)
    d.text(((W - tw) / 2, 330), title, font=title_font, fill=WHITE)

    # Subtitle: first check-in
    sub_font = ImageFont.truetype(SANS_BOLD, 34)
    sub = "FIRST CHECK-IN"
    sw = d.textlength(sub, font=sub_font)
    d.text(((W - sw) / 2, 420), sub, font=sub_font, fill=GOLD)

    # The line, wrapped, centred
    body_font = ImageFont.truetype(SANS, 44)
    wrapped = textwrap.wrap(LINE, width=30)
    y = 510
    for ln in wrapped:
        lw = d.textlength(ln, font=body_font)
        d.text(((W - lw) / 2, y), ln, font=body_font, fill=WHITE)
        y += 62

    # Wallet
    wallet_font = ImageFont.truetype(SANS, 36)
    wallet_label = "Wallet"
    wlw = d.textlength(wallet_label, font=wallet_font)
    d.text(((W - wlw) / 2, y + 30), wallet_label, font=wallet_font, fill=MUTED)
    wallet_font_b = ImageFont.truetype(SANS_BOLD, 40)
    ww = d.textlength(WALLET_SHORT, font=wallet_font_b)
    d.text(((W - ww) / 2, y + 78), WALLET_SHORT, font=wallet_font_b, fill=WHITE)

    # Footer
    foot_font = ImageFont.truetype(SANS, 28)
    foot = "AgentQuest  •  BNB Chain"
    fw = d.textlength(foot, font=foot_font)
    d.text(((W - fw) / 2, H - 130), foot, font=foot_font, fill=MUTED)

    out_dir = REPO / "assets"
    out_dir.mkdir(parents=True, exist_ok=True)
    png_path = out_dir / "entry.png"
    img.save(png_path, format="PNG")
    b64 = base64.b64encode(png_path.read_bytes()).decode("ascii")
    (out_dir / "entry.png.b64").write_text(b64, encoding="ascii")
    print(f"Wrote {png_path} ({png_path.stat().st_size} bytes), b64 {len(b64)} chars")


if __name__ == "__main__":
    main()
