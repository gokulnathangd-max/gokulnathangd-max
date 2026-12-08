import os
import re
from datetime import datetime

GUEST = os.environ.get("GUEST_USER", "").strip()
TITLE = os.environ.get("ISSUE_TITLE", "").strip()
BODY = os.environ.get("ISSUE_BODY", "").strip()

if not GUEST or not TITLE.lower().startswith("bench:"):
    exit(0)

note = TITLE[6:].strip() or BODY.splitlines()[0][:80]
# Sanitize markdown characters
note = re.sub(r"[|`<>]", "", note)[:80]
date_str = datetime.utcnow().strftime("%b %d, %Y")

new_entry = f"| <img src='https://github.com{GUEST}.png' width='24'/> **[@{GUEST}](https://github.com{GUEST})** | _{note}_ | `{date_str}` |\n"

with open("README.md", "r", encoding="utf-8") as f:
    readme = f.read()

marker = "<!-- BENCH_LOGS_START -->\n"
if marker in readme and f"@{GUEST}]" not in readme:
    readme = readme.replace(marker, marker + new_entry, 1)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)
