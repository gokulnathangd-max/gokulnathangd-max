import os
import sys
import subprocess
from datetime import datetime, timezone, timedelta

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pillow"])
    from PIL import Image, ImageDraw, ImageFont

CHARMS = [
    ("Void Heart", "Python", 2, (56, 189, 248)),
    ("Quick Slash", "JavaScript", 3, (45, 212, 191)),
    ("Shaman Stone", "React / Web", 2, (129, 140, 248)),
    ("Wayward Compass", "Git & Linux", 1, (52, 211, 153)),
]

def load_font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def get_chennai_status():
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    hour = now.hour
    time_str = now.strftime("%I:%M %p IST")
    if 0 <= hour < 7:
        return "RESTING AT BENCH", f"Dirtmouth ({time_str})", (56, 189, 248)
    elif 7 <= hour < 19:
        return "EXPLORING HALLOWNEST", f"City of Tears ({time_str})", (45, 212, 191)
    else:
        return "SOUL SANCTUM DEEP WORK", f"Crystal Peak ({time_str})", (129, 140, 248)

def build_images():
    repos = int(os.environ.get("REPO_COUNT", "16") or 16)
    stars = int(os.environ.get("STAR_COUNT", "0") or 0)
    recent_pushes = int(os.environ.get("PUSH_COUNT", "5") or 5)
    status_title, location_str, accent = get_chennai_status()

    W, H = 820, 295
    img = Image.new("RGB", (W, H), (4, 7, 13))
    draw = ImageDraw.Draw(img)

    # Outer & Inner Borders
    draw.rounded_rectangle([2, 2, W - 3, H - 3], radius=16, fill=(7, 13, 24), outline=(30, 41, 59), width=2)
    draw.rounded_rectangle([10, 10, W - 11, H - 11], radius=12, outline=(15, 41, 66), width=1)

    f_title = load_font(17, bold=True)
    f_bold = load_font(13, bold=True)
    f_reg = load_font(11, bold=False)
    f_small = load_font(10, bold=False)

    # Header
    draw.text((W // 2, 28), "GOKULNATHAN // HALLOWNEST SHRINE", fill=(56, 189, 248), font=f_title, anchor="mm")
    draw.line([180, 44, 640, 44], fill=(30, 41, 59), width=1)

    # Soul Vessel
    soul_pct = min(100, max(35, recent_pushes * 10))
    cx, cy, r = 82, 105, 36
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(5, 8, 17), outline=(56, 189, 248), width=3)
    fill_h = int((r * 2 - 8) * (soul_pct / 100))
    if fill_h > 0:
        draw.pieslice([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], start=0, end=180, fill=(2, 132, 199))
    draw.text((cx, cy), f"{soul_pct}%", fill=(255, 255, 255), font=f_bold, anchor="mm")
    draw.text((cx, 155), "SOUL VESSEL", fill=(125, 211, 252), font=f_small, anchor="mm")

    # 5 Lifeblood Masks
    filled_masks = min(5, max(3, (repos // 4) + 1))
    for i in range(5):
        mx = 165 + (i * 42)
        my = 82
        is_full = i < filled_masks
        m_fill = (224, 242, 254) if is_full else (15, 23, 42)
        m_out = (56, 189, 248) if is_full else (51, 65, 85)
        draw.ellipse([mx - 12, my - 14, mx + 12, my + 16], fill=m_fill, outline=m_out, width=2)
        draw.ellipse([mx - 6, my - 1, mx - 2, my + 4], fill=(5, 8, 17))
        draw.ellipse([mx + 2, my - 1, mx + 6, my + 4], fill=(5, 8, 17))

    # Geo Counter
    geo_count = (repos * 150) + (stars * 500) + (recent_pushes * 25)
    gx, gy = 162, 128
    draw.polygon([(gx, gy - 9), (gx + 8, gy), (gx, gy + 9), (gx - 8, gy)], fill=(226, 232, 240), outline=(56, 189, 248))
    draw.text((180, gy), f"{geo_count:,} GEO", fill=(248, 250, 252), font=f_bold, anchor="lm")
    draw.text((295, gy), f"({repos} REPOS | {stars} STARS)", fill=(100, 116, 139), font=f_reg, anchor="lm")

    # Chennai Live Status Box
    draw.rounded_rectangle([500, 66, 780, 142], radius=10, fill=(11, 17, 32), outline=accent, width=2)
    draw.ellipse([515, 87, 525, 97], fill=accent)
    draw.text((534, 92), status_title, fill=(248, 250, 252), font=f_bold, anchor="lm")
    draw.text((518, 118), location_str, fill=(148, 163, 184), font=f_reg, anchor="lm")

    # Section Divider
    draw.text((42, 172), "EQUIPPED CHARMS // TECH LOADOUT", fill=(148, 163, 184), font=f_small, anchor="lm")
    draw.line([285, 172, 778, 172], fill=(30, 41, 59), width=1)

    # Charm Cards
    for idx, (cname, tech, notches, ccolor) in enumerate(CHARMS):
        bx = 42 + (idx * 185)
        by = 185
        draw.rounded_rectangle([bx, by, bx + 170, by + 88], radius=10, fill=(11, 17, 32), outline=(30, 41, 59), width=1)
        draw.ellipse([bx + 14, by + 21, bx + 46, by + 53], fill=(5, 8, 17), outline=ccolor, width=2)
        draw.polygon([(bx + 30, by + 27), (bx + 38, by + 37), (bx + 30, by + 47), (bx + 22, by + 37)], fill=ccolor)
        draw.text((bx + 54, by + 31), cname, fill=(248, 250, 252), font=f_reg, anchor="lm")
        draw.text((bx + 54, by + 48), tech, fill=ccolor, font=f_small, anchor="lm")
        draw.text((bx + 14, by + 74), "NOTCHES", fill=(100, 116, 139), font=f_small, anchor="lm")
        for n in range(notches):
            nx = bx + 68 + (n * 12)
            draw.ellipse([nx - 3, by + 71, nx + 3, by + 77], fill=ccolor)

    os.makedirs("assets", exist_ok=True)
    img.save("assets/shrine.png")

    # Bench Button PNG
    btn = Image.new("RGB", (340, 44), (4, 7, 13))
    bdraw = ImageDraw.Draw(btn)
    bdraw.rounded_rectangle([2, 2, 337, 41], radius=8, fill=(9, 19, 34), outline=(56, 189, 248), width=2)
    bdraw.text((170, 22), "SIT & REST AT THE BENCH", fill=(224, 242, 254), font=f_bold, anchor="mm")
    btn.save("assets/bench_btn.png")

if __name__ == "__main__":
    build_images()
