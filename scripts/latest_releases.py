import html
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPOSITORY = "ThiagoDelgado-D/EAP-Ecosystem"
RELEASES_SHOWN = 3
LOCAL_ZONE = ZoneInfo("America/Argentina/Buenos_Aires")
RELEASE_URL_PREFIX = f"https://github.com/{REPOSITORY}/releases/tag/"
README = Path(sys.argv[1] if len(sys.argv) > 1 else "readme.md")
SECTION = re.compile(r"(<!-- cauce-releases:start -->\n).*?(\n<!-- cauce-releases:end -->)", re.S)


def fetch_releases():
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPOSITORY}/releases?per_page=10",
        headers={"Accept": "application/vnd.github+json"},
    )
    token = os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        releases = json.load(response)
    published = [release for release in releases if not release["draft"] and not release["prerelease"]]
    return published[:RELEASES_SHOWN]


def release_line(release):
    url = release["html_url"]
    if not url.startswith(RELEASE_URL_PREFIX):
        sys.exit(f"Unexpected release URL: {url}")
    published_at = datetime.fromisoformat(release["published_at"].replace("Z", "+00:00")).astimezone(LOCAL_ZONE)
    title = html.escape(release["name"] or release["tag_name"])
    return f'<li><a href="{html.escape(url, quote=True)}"><b>{title}</b></a><br><sub>{published_at.day} {published_at:%b %Y}</sub></li>'


def main():
    lines = "<ul>\n" + "\n".join(release_line(release) for release in fetch_releases()) + "\n</ul>"
    current = README.read_text(encoding="utf-8")
    if not SECTION.search(current):
        sys.exit("README has no cauce-releases markers")
    updated = SECTION.sub(lambda match: match.group(1) + lines + match.group(2), current, count=1)
    if updated != current:
        README.write_text(updated, encoding="utf-8")
        print("README updated")
    else:
        print("README already current")


main()
