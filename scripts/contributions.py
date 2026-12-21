#!/usr/bin/env python3
"""Draw my contribution calendar as two SVGs (light and dark) in the
portfolio's palette, so it can sit at the top of the profile README.

Data comes from the GitHub GraphQL API. Set GITHUB_TOKEN; a personal token
with read:user also counts private contributions.

    python scripts/contributions.py Justinlo0502 assets/
"""
import datetime as dt
import json
import os
import sys
import urllib.request

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}"""

LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

# Paper, ink and clay from justinchlo.ca.
THEMES = {
    "contributions.svg": dict(
        bg="#ebe6dc", ink="#1d1b18", muted="#615b52",
        cells=["#ddd6c8", "#e6c2ae", "#d6957a", "#b4573a", "#7a3420"],
    ),
    "contributions-dark.svg": dict(
        bg="#171614", ink="#ece7dd", muted="#a59e92",
        cells=["#26241f", "#57331f", "#8a4630", "#c0623f", "#ef8a63"],
    ),
}

CELL, GAP, LEFT, TOP = 11, 3, 34, 58


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        sys.exit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def draw(cal, t, today):
    weeks = cal["weeks"]
    width = LEFT + len(weeks) * (CELL + GAP) + 16
    height = TOP + 7 * (CELL + GAP) + 34
    total = cal["totalContributions"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{total:,} contributions in the last year">',
        "<style>",
        f".h{{font:700 15px 'Arial Black','Helvetica Neue',Arial,sans-serif;fill:{t['ink']}}}",
        f".m{{font:400 10px ui-monospace,'SFMono-Regular',Consolas,monospace;fill:{t['muted']}}}",
        "</style>",
        f'<rect width="{width}" height="{height}" rx="10" fill="{t["bg"]}"/>',
        f'<text x="{LEFT}" y="28" class="h">{total:,} contributions in the last year</text>',
    ]
    last_month = None
    for i, week in enumerate(weeks):
        x = LEFT + i * (CELL + GAP)
        first = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last_month and i < len(weeks) - 2:
            if last_month is not None or first.day <= 7:
                out.append(f'<text x="{x}" y="{TOP - 8}" class="m">{first.strftime("%b").lower()}</text>')
            last_month = first.month
        for d in week["contributionDays"]:
            y = TOP + d["weekday"] * (CELL + GAP)
            fill = t["cells"][LEVELS.index(d["contributionLevel"])]
            n = d["contributionCount"]
            out.append(
                f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2" fill="{fill}">'
                f'<title>{n} on {d["date"]}</title></rect>'
            )
    for wd, name in ((1, "mon"), (3, "wed"), (5, "fri")):
        out.append(f'<text x="6" y="{TOP + wd * (CELL + GAP) + 9}" class="m">{name}</text>')
    by = TOP + 7 * (CELL + GAP) + 18
    out.append(f'<text x="{LEFT}" y="{by}" class="m">redrawn daily by a github action · last run {today}</text>')
    lx = width - 16 - 5 * (CELL + GAP) - 30
    out.append(f'<text x="{lx - 26}" y="{by}" class="m">less</text>')
    for k, c in enumerate(t["cells"]):
        out.append(f'<rect x="{lx + k * (CELL + GAP)}" y="{by - 9}" width="{CELL}" height="{CELL}" rx="2" fill="{c}"/>')
    out.append(f'<text x="{lx + 5 * (CELL + GAP) + 2}" y="{by}" class="m">more</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    login, outdir = sys.argv[1], sys.argv[2]
    token = os.environ.get("GITHUB_TOKEN") or sys.exit("GITHUB_TOKEN is not set")
    cal = fetch(login, token)
    today = dt.date.today().isoformat()
    for name, theme in THEMES.items():
        with open(os.path.join(outdir, name), "w") as f:
            f.write(draw(cal, theme, today))


if __name__ == "__main__":
    main()
