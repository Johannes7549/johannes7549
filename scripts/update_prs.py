"""Rewrite the merged pull request section of README.md from the GitHub search API.

Counts pull requests by USER that were merged into repositories USER does not own.
Run from the repository root:  python scripts/update_prs.py
Set GITHUB_TOKEN to avoid the low anonymous rate limit.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "Johannes7549")
README = Path(__file__).resolve().parent.parent / "README.md"
# Repositories to leave out of the table (team projects rather than upstream libraries).
EXCLUDE = {"Ride-Match/RideMatch-backend"}
START, END = "<!-- MERGED-PRS:START -->", "<!-- MERGED-PRS:END -->"


def search():
    query = f"is:pr is:merged author:{USER} -user:{USER}"
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "sort": "created", "order": "desc", "per_page": 100, "page": page}
        )
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req) as resp:
            data = json.load(resp)
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def md(s):
    return s.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").strip()


def render(items):
    by_repo = defaultdict(list)
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]
        if repo in EXCLUDE:
            continue
        merged = (it.get("pull_request") or {}).get("merged_at") or it["closed_at"]
        by_repo[repo].append({"title": it["title"], "url": it["html_url"], "merged": merged[:10]})
    for prs in by_repo.values():
        prs.sort(key=lambda p: p["merged"], reverse=True)
    repos = sorted(by_repo, key=lambda r: (-len(by_repo[r]), r.lower()))

    total = sum(len(v) for v in by_repo.values())
    lines = [
        f"**{total} pull requests merged into {len(repos)} repositories outside my own.**",
        "",
        "| Project | Merged | Most recent |",
        "| --- | :---: | --- |",
    ]
    for repo in repos:
        prs = by_repo[repo]
        q = urllib.parse.quote(f"is:pr is:merged author:{USER}")
        latest = prs[0]
        lines.append(
            f"| [{repo}](https://github.com/{repo}) | [{len(prs)}](https://github.com/{repo}/pulls?q={q}) "
            f"| [{md(latest['title'])}]({latest['url']}) |"
        )
    lines += ["", "<details>", "<summary>All merged pull requests</summary>", ""]
    everything = sorted(((p, r) for r in repos for p in by_repo[r]), key=lambda x: x[0]["merged"], reverse=True)
    for p, r in everything:
        lines.append(f"- `{p['merged']}` **{r}**: [{md(p['title'])}]({p['url']})")
    lines += ["", "</details>"]
    return "\n".join(lines)


def main():
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        sys.exit(f"README.md has no {START} ... {END} block")
    block = f"{START}\n{render(search())}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
