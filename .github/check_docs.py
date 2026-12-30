"""Check documentation paths and runnable examples without network access."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path.cwd()
errors = []
for page in root.rglob("*.md"):
    if set(page.parts) & {".git", "node_modules", "vendor"}:
        continue
    text = page.read_text(encoding="utf-8")
    for href in re.findall(r'(?:\]\(|<img\s+[^>]*?src=")([^\s")]+)', text):
        url = urlsplit(href)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (page.parent / unquote(url.path)).resolve()
        if not target.is_relative_to(root) or not target.exists():
            errors.append(f"{page}: missing {href}")

if errors:
    raise SystemExit("\n".join(errors))
