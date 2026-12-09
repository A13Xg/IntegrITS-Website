"""Fail if an HTML file references a local file that does not exist.

Checks src/href/poster/data-photo[-N] attributes (and url() in inline styles)
that point at relative paths, so a renamed or deleted asset is caught
before it ships to GitHub Pages.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ATTR_RE = re.compile(r'\b(?:src|href|poster|data-photo(?:-\d+)?)\s*=\s*"([^"]*)"', re.I)
URL_RE = re.compile(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)", re.I)


def local_targets(value: str):
    value = value.strip()
    if not value or value.startswith(("#", "data:", "mailto:", "tel:", "javascript:")):
        return
    parts = urlsplit(value)
    if parts.scheme or parts.netloc:
        return
    path = unquote(parts.path)
    if path:
        yield path


def main(argv: list[str]) -> int:
    missing = []
    for name in argv or ["index.html"]:
        html_path = Path(name)
        text = html_path.read_text(encoding="utf-8")
        values = ATTR_RE.findall(text) + URL_RE.findall(text)
        for value in values:
            for target in local_targets(value):
                resolved = (html_path.parent / target.lstrip("/")).resolve()
                if target.endswith("/"):
                    resolved = resolved / "index.html"
                if not resolved.exists():
                    missing.append(f"{html_path}: {target}")
    if missing:
        print("Missing local references:")
        print("\n".join(sorted(set(missing))))
        return 1
    print("All local references resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
