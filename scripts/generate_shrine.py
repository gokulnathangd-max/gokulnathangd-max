import os
import json
import urllib.request
from datetime import datetime, timezone, timedelta

USERNAME = "gokulnathangd-max"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

# Customize your 4 Equipped Charms here (Name, Tech, Notch Cost, Hex Color)
CHARMS = [
    ("Void Heart", "Python", 2, "#38bdf8"),
    ("Quick Slash", "JavaScript", 3, "#2dd4bf"),
    ("Shaman Stone", "React / Web", 2, "#818cf8"),
    ("Wayward Compass", "Git & Linux", 1, "#34d399"),
]

def fetch_github_stats():
    headers = {"User-Agent": "Hallownest-Shrine"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"

    req = urllib.request.Request(f"https://github.com{USERNAME}", headers=headers)
    with urllib.request.urlopen(req) as res:
        user_data = json.loads(res.read().decode())

    req_repos = urllib.request.Request(f"https://github.com{USERNAME}/repos?per_page=100", headers=headers)
    with urllib.request.urlopen(req_repos) as res:
        repos = json.loads(res.read().decode())

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    public_repos = user_data.get("public_repos", 0)

    req_events = urllib.request.Request(f"https://github.com{USERNAME}/events/public?per_page=100", headers=headers)
    with urllib.request.urlopen(req_events) as res:
        events = json.loads(res.read().decode())

    push_events = sum(1 for e in events if e.get("type") == "PushEvent")
    return public_repos, total_stars, push_events

def get_chennai_status():
    ist = timezone(timedelta(hours=5, minutes=30))
    now = datetime.now(ist)
    hour = now.hour
    time_str = now.strftime("%I:%M %p IST")
    if 0 <= hour < 7:
        return "RESTING AT BENCH", f"Dirtmouth ({time_str})", "#38bdf8"
    elif 7 <= hour < 19:
        return "EXPLORING HALLOWNEST", f"City of Tears ({time_str})", "#2dd4bf"
    else:
        return "SOUL SANCTUM DEEP WORK", f"Crystal Peak ({time_str})", "#818cf8"

def build_svg():
    repos, stars, recent_pushes = fetch_github_stats()
    status_title, location_str, accent = get_chennai_status()

    # Soul fill percentage (0 to 100) based on recent activity
    soul_pct = min(100, max(25, recent_pushes * 8))
    soul_height = int(68 * (soul_pct / 100))
    soul_y = 36 + (68 - soul_height)

    # Masks filled (1 to 5) based on repos & activity
    filled_masks = min(5, max(2, (repos // 2) + (1 if recent_pushes > 0 else 0)))
    geo_count = (repos * 150) + (stars * 500) + (recent_pushes * 25)

    masks_svg = ""
    for i in range(5):
        cx = 165 + (i * 42)
        is_full = i < filled_masks
        fill_color = "#e0f2fe" if is_full else "#0f172a"
        stroke_color = "#38bdf8" if is_full else "#334155"
        glow = 'filter="url(#glow)"' if is_full else ""
        masks_svg += f"""
        <g transform="translate({cx}, 48)" {glow}>
          <path d="M0,-14 C10,-14 14,-4 12,8 C10,16 4,18 0,18 C-4,18 -10,16 -12,8 C-14,-4 -10,-14 0,-14 Z"
                fill="{fill_color}" stroke="{stroke_color}" stroke-width="2"/>
          <circle cx="-4" cy="2" r="2.3" fill="#050811"/>
          <circle cx="4" cy="2" r="2.3" fill="#050811"/>
        </g>
        """

    charms_svg = ""
    for idx, (cname, tech, notches, ccolor) in enumerate(CHARMS):
        bx = 42 + (idx * 185)
        notch_dots = "".join(
            f'<circle cx="{bx + 68 + (n * 12)}" cy="222" r="3.5" fill="{ccolor}"/>'
            for n in range(notches)
        )
        charms_svg += f"""
        <g>
          <rect x="{bx}" y="145" width="170" height="88" rx="10" fill="#0b1120" stroke="#1e293b" stroke-width="1.5"/>
          <circle cx="{bx + 30}" cy="182" r="16" fill="#050811" stroke="{ccolor}" stroke-width="2.5" filter="url(#glow)"/>
          <polygon points="{bx+30},{172} {bx+38},{182} {bx+30},{192} {bx+22},{182}" fill="{ccolor}"/>
          <text x="{bx + 56}" y="177" fill="#f8fafc" font-family="Segoe UI, sans-serif" font-size="12" font-weight="700">{cname}</text>
          <text x="{bx + 56}" y="195" fill="{ccolor}" font-family="Consolas, monospace" font-size="11">{tech}</text>
          <text x="{bx + 14}" y="225" fill="#64748b" font-family="Consolas, monospace" font-size="10">NOTCHES</text>
          {notch_dots}
        </g>
        """

    svg = f"""<svg width="820" height="260" viewBox="0 0 820 260" xmlns="http://w3.org">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#04070d"/>
      <stop offset="50%" stop-color="#091322"/>
      <stop offset="100%" stop-color="#04070d"/>
    </linearGradient>
    <linearGradient id="soulGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7dd3fc"/>
      <stop offset="100%" stop-color="#0284c7"/>
    </linearGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="vesselClip">
      <circle cx="82" cy="70" r="34"/>
    </clipPath>
  </defs>

  <!-- Outer Frame -->
  <rect x="2" y="2" width="816" height="256" rx="16" fill="url(#bgGrad)" stroke="#1e293b" stroke-width="2"/>
  <rect x="10" y="10" width="800" height="240" rx="12" fill="none" stroke="#0f2942" stroke-width="1"/>

  <!-- Soul Vessel -->
  <circle cx="82" cy="70" r="38" fill="#050811" stroke="#38bdf8" stroke-width="2.5" filter="url(#glow)"/>
  <g clip-path="url(#vesselClip)">
    <rect x="44" y="{soul_y}" width="76" height="{soul_height}" fill="url(#soulGrad)"/>
  </g>
  <circle cx="82" cy="70" r="34" fill="none" stroke="#bae6fd" stroke-width="1" opacity="0.6"/>
  <text x="82" y="74" text-anchor="middle" fill="#ffffff" font-family="Consolas, monospace" font-size="13" font-weight="bold">{soul_pct}%</text>
  <text x="82" y="122" text-anchor="middle" fill="#7dd3fc" font-family="Consolas, monospace" font-size="10" letter-spacing="1">SOUL VESSEL</text>

  <!-- Masks (Commit / Repo Vitality) -->
  {masks_svg}

  <!-- Geo Counter -->
  <g transform="translate(152, 86)">
    <polygon points="10,0 18,10 10,20 2,10" fill="#e2e8f0" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="28" y="15" fill="#f8fafc" font-family="Consolas, monospace" font-size="16" font-weight="bold">{geo_count:,} GEO</text>
    <text x="145" y="15" fill="#64748b" font-family="Consolas, monospace" font-size="11">({repos} REPOS • {stars} STARS)</text>
  </g>

  <!-- Live Bench / Explorer Status -->
  <g transform="translate(500, 34)">
    <rect x="0" y="0" width="280" height="76" rx="10" fill="#0b1120" stroke="{accent}" stroke-width="1.5"/>
    <circle cx="20" cy="26" r="5" fill="{accent}" filter="url(#glow)"/>
    <text x="34" y="30" fill="#f8fafc" font-family="Consolas, monospace" font-size="12" font-weight="bold">{status_title}</text>
    <text x="20" y="54" fill="#94a3b8" font-family="Consolas, monospace" font-size="11">📍 {location_str}</text>
  </g>

  <!-- Section Divider -->
  <text x="42" y="135" fill="#94a3b8" font-family="Consolas, monospace" font-size="11" letter-spacing="2">EQUIPPED CHARMS // TECH LOADOUT</text>
  <line x1="295" y1="131" x2="778" y2="131" stroke="#1e293b" stroke-width="1"/>

  <!-- Charm Cards -->
  {charms_svg}
</svg>
"""
    os.makedirs("assets", exist_ok=True)
    with open("assets/shrine.svg", "w", encoding="utf-8") as f:
        f.write(svg)

if __name__ == "__main__":
    build_svg()
