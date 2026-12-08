import os
from datetime import datetime, timezone, timedelta

repos = int(os.environ.get("REPO_COUNT", "16") or 16)
stars = int(os.environ.get("STAR_COUNT", "0") or 0)
pushes = int(os.environ.get("PUSH_COUNT", "5") or 5)

ist = timezone(timedelta(hours=5, minutes=30))
now = datetime.now(ist)
hour = now.hour
time_str = now.strftime("%I:%M %p IST")

if 0 <= hour < 7:
    status = f"🪑 RESTING AT BENCH — Dirtmouth ({time_str})"
elif 7 <= hour < 19:
    status = f"⚔️ EXPLORING HALLOWNEST — City of Tears ({time_str})"
else:
    status = f"🔮 SOUL SANCTUM DEEP WORK — Crystal Peak ({time_str})"

soul_pct = min(100, max(35, pushes * 10))
filled_bars = soul_pct // 10
soul_bar = "█" * filled_bars + "░" * (10 - filled_bars)

filled_masks = min(5, max(3, (repos // 4) + 1))
masks = "🩵 " * filled_masks + "🖤 " * (5 - filled_masks)
geo = (repos * 150) + (stars * 500) + (pushes * 25)

hud_block = f"""<!-- HUD_START -->
```text
╔══════════════════════════════════════════════════════════════════════╗
║                GOKULNATHAN // HALLOWNEST DEVELOPER SHRINE            ║
╠══════════════════════════════════════════════════════════════════════╣
║  SOUL VESSEL : [{soul_bar}] {soul_pct}%                                    ║
║  LIFEBLOOD   : {masks.strip()}                                       ║
║  TREASURY    : 💎 {geo:,} GEO  ({repos} Repos • {stars} Stars)                  ║
║  STATUS      : {status:<52} ║
╚══════════════════════════════════════════════════════════════════════╝
```
<!-- HUD_END -->"""

with open("README.md", "r", encoding="utf-8") as f:
    readme = f.read()

if "<!-- HUD_START -->" in readme:
    import re
    readme = re.sub(r"<!-- HUD_START -->.*?<!-- HUD_END -->", hud_block, readme, flags=re.DOTALL)
else:
    readme = hud_block + "\n\n" + readme

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)
