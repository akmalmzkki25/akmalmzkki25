"""Draw the activity plate from live GitHub data.

Runs daily in Actions with the workflow's GITHUB_TOKEN. Locally, pass a
token through GITHUB_TOKEN or GH_TOKEN (for example `GH_TOKEN=$(gh auth token)`).
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from datetime import date

from svgkit import Doc, line, rect

LOGIN = os.environ.get("PROFILE_LOGIN", "akmalmzkki25")
HIDDEN_LANGUAGES = {"Jupyter Notebook"}
W, H = 880, 350

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""


def fetch(token: str) -> dict:
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-plates"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise RuntimeError(f"GitHub GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


def summarise(user: dict) -> tuple[list[tuple[str, int]], int, list[tuple[str, float]]]:
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [
        (w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"]))
        for w in cal["weeks"]
        if w["contributionDays"]
    ]
    totals: dict[str, int] = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in HIDDEN_LANGUAGES:
                totals[name] = totals.get(name, 0) + edge["size"]
    all_bytes = sum(totals.values()) or 1
    langs = sorted(((n, s / all_bytes * 100) for n, s in totals.items()), key=lambda t: -t[1])[:6]
    return weeks[-52:], cal["totalContributions"], langs


def _month(iso: str) -> str:
    return date.fromisoformat(iso).strftime("%b")


def draw(theme: str, weeks, total: int, langs, today: str) -> Doc:
    d = Doc(W, H, theme, f"GitHub activity: {total} contributions in the last year, by week, and the languages in public repositories.")
    c = d.c
    d.add(rect(0, 0, W, H, c["sheet"]))
    d.add(rect(0, 0, W, 2, c["ink"]))
    d.text(32, 50, "Contributions per week", "display", 26, tracking=-0.02)
    d.text(W - 32, 50, f"updated {today}", "mono", 14, "muted", anchor="end")
    d.add(line(32, 70, W - 32, 70, c["rule-2"], 2))

    # One series, set large, with its own axes.
    x0, x1, y0, y1 = 64, 556, 100, 272
    peak = max(n for _, n in weeks) or 1
    top = max(10, -(-int(peak * 1.2) // 50) * 50)
    for frac in (0, 0.5, 1):
        y = y1 - frac * (y1 - y0)
        d.add(line(x0, y, x1, y, c["rule"], 1))
        d.text(x0 - 10, y + 4, str(int(top * frac)), "mono", 12, "muted", anchor="end")
    step = (x1 - x0) / (len(weeks) - 1)
    points = [(x0 + i * step, y1 - n / top * (y1 - y0)) for i, (_, n) in enumerate(weeks)]
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    d.add(f'<path d="{path}" fill="none" stroke="{c["accent"]}" stroke-width="2" stroke-linejoin="round"/>')
    for i, (start, _) in enumerate(weeks):
        if i % 13 == 0 or i == len(weeks) - 1:
            d.add(line(points[i][0], y1, points[i][0], y1 + 5, c["rule-2"], 1))
            d.text(points[i][0], y1 + 20, _month(start), "body-m", 13, "muted", anchor="middle")
    pi = max(range(len(weeks)), key=lambda i: weeks[i][1])
    px, py = points[pi]
    d.add(f'<rect x="{px - 4}" y="{py - 4}" width="8" height="8" fill="{c["accent"]}"/>')
    label = f"{weeks[pi][1]} in the week of {date.fromisoformat(weeks[pi][0]).strftime('%-d %b' if os.name != 'nt' else '%#d %b')}"
    anchor = "end" if px > (x0 + x1) / 2 else "start"
    d.text(px + (-12 if anchor == "end" else 12), py + 4, label, "mono", 12, "ink", anchor=anchor)
    d.text(32, H - 20, f"{total:,} contributions in the last year, counted by GitHub.", "body", 15, "muted")

    # The languages, as a ruled table with figures lined up.
    tx, tw = 604, W - 32 - 604
    d.text(tx, 106, "Languages in public repos", "body-m", 14, "muted")
    d.add(line(tx, 118, tx + tw, 118, c["rule-2"], 2))
    for i, (name, pct) in enumerate(langs):
        y = 146 + i * 30
        d.text(tx, y, name, "display-m", 15, "accent" if i == 0 else "ink")
        d.text(tx + tw, y, f"{pct:5.1f} %", "mono", 14, "ink", anchor="end")
        d.add(line(tx, y + 11, tx + tw, y + 11, c["rule"], 1))
    return d


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        print("Set GITHUB_TOKEN or GH_TOKEN to draw the activity plate.", file=sys.stderr)
        return 1
    weeks, total, langs = summarise(fetch(token))
    if len(weeks) < 2:
        print("Not enough contribution weeks to draw a series.", file=sys.stderr)
        return 1
    today = date.today().isoformat()
    for theme in ("light", "dark"):
        path = draw(theme, weeks, total, langs, today).save("activity")
        print(f"{path.name:28} {path.stat().st_size / 1024:6.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
