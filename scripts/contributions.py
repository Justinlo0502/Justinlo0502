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


def draw_3d(cal, today):
    """Isometric 3D version, in the header's chip colours."""
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = cal["weeks"]
    W, H = 1000, 400
    ox, oy = 215, 150
    ux, uy, vx, vy = 13.0, 3.2, -6.2, 5.6  # one week to the right, one weekday down-left
    top = ["#2a2d38", "#6b5523", "#9c7a2e", "#d1a541", "#ffd36a"]
    maxn = max([d["contributionCount"] for d in days] + [1])

    def shade(hexc, k):
        r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
        return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))

    bars = []
    for i, w in enumerate(weeks):
        for d in w["contributionDays"]:
            n = d["contributionCount"]
            lvl = LEVELS.index(d["contributionLevel"])
            z = 2 if n == 0 else 4 + 70 * (n / maxn) ** 0.6
            bars.append((i * uy + d["weekday"] * vy, i, d["weekday"], z, top[lvl], n, d["date"]))
    bars.sort()
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="{cal["totalContributions"]:,} contributions in the last year, drawn as a 3D isometric calendar">',
        "<style>.h{font:700 22px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#f3e9cf}"
        ".m{font:400 11px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#a59a80;letter-spacing:1px}</style>",
        f'<rect width="{W}" height="{H}" rx="14" fill="#0e0f13"/>',
    ]
    for _, i, wd, z, col, n, date in bars:
        x = ox + i * ux + wd * vx
        y = oy + i * uy + wd * vy
        g = 0.82  # gap between bars
        a = (x, y - z); b = (x + ux * g, y + uy * g - z)
        cc = (x + (ux + vx) * g, y + (uy + vy) * g - z); dd = (x + vx * g, y + vy * g - z)
        pts = lambda P: " ".join(f"{px:.1f},{py:.1f}" for px, py in P)
        left = [dd, cc, (cc[0], cc[1] + z), (dd[0], dd[1] + z)]
        right = [cc, b, (b[0], b[1] + z), (cc[0], cc[1] + z)]
        out.append(f'<g><title>{n} on {date}</title><polygon points="{pts(left)}" fill="{shade(col, .62)}"/>'
                   f'<polygon points="{pts(right)}" fill="{shade(col, .45)}"/><polygon points="{pts([a, b, cc, dd])}" fill="{col}"/></g>')
    # stats
    counts = [d["contributionCount"] for d in days]
    streak = best = 0
    for n in counts:
        streak = streak + 1 if n else 0
        best = max(best, streak)
    busiest = max(days, key=lambda d: d["contributionCount"])
    out.append(f'<text x="40" y="58" class="h">{cal["totalContributions"]:,} contributions</text>')
    out.append('<text x="40" y="80" class="m">IN THE LAST YEAR</text>')
    out.append(f'<text x="{W - 40}" y="44" class="m" text-anchor="end">LONGEST STREAK  {best} DAYS</text>')
    out.append(f'<text x="{W - 40}" y="62" class="m" text-anchor="end">BUSIEST DAY  {busiest["contributionCount"]} · {busiest["date"]}</text>')
    out.append(f'<text x="{W - 40}" y="80" class="m" text-anchor="end">REDRAWN DAILY · {today}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def draw_3d_spin(cal, today, frames=None, period=16):
    """The 3D calendar on a turntable: `frames` pre-rendered camera angles,
    shown one after another with CSS, so it spins inside a plain <img>."""
    import math
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = cal["weeks"]
    W, H = 1000, 500
    cx, cy = 500, 290
    k = 13.5                        # pixels per cell
    elev = math.radians(30)         # camera height
    se, ce = math.sin(elev), math.cos(elev)
    top = ["#2a2d38", "#6b5523", "#9c7a2e", "#d1a541", "#ffd36a"]
    maxn = max([d["contributionCount"] for d in days] + [1])
    nw = len(weeks)
    gx, gy = nw / 2, 3.5            # grid centre, in cells
    bars = []
    for i, w in enumerate(weeks):
        for d in w["contributionDays"]:
            n = d["contributionCount"]
            if n:
                lvl = LEVELS.index(d["contributionLevel"])
                bars.append((i - gx, d["weekday"] - gy, 3 + 85 * (n / maxn) ** 0.6, top[lvl]))

    def shade(hexc, f):
        r, g, b = (int(hexc[j:j + 2], 16) for j in (1, 3, 5))
        return "#%02x%02x%02x" % (int(r * f), int(g * f), int(b * f))

    def proj(x, y, z, ca, sa):
        xr, yr = x * ca - y * sa, x * sa + y * ca
        return cx + xr * k, cy + yr * k * se - z * ce, yr

    P = lambda pts: " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    g = 0.84
    if frames is None:  # keep the file small in busy years
        frames = 48 if len(bars) < 120 else 36 if len(bars) < 240 else 24
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="{cal["totalContributions"]:,} contributions in the last year, as a slowly spinning 3D calendar">',
        "<style>.h{font:700 22px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#f3e9cf}"
        ".m{font:400 11px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#a59a80;letter-spacing:1px}"
        f".f{{visibility:hidden;animation:spin {period}s steps(1,end) infinite}}"
        f"@keyframes spin{{0%{{visibility:visible}}{100 / frames:.4f}%{{visibility:hidden}}100%{{visibility:hidden}}}}"
        "@media (prefers-reduced-motion: reduce){.f{animation:none}.f0{visibility:visible}}</style>",
        f'<rect width="{W}" height="{H}" rx="14" fill="#0e0f13"/>',
    ]
    for fi in range(frames):
        a = 2 * math.pi * fi / frames
        ca, sa = math.cos(a), math.sin(a)
        delay = -(period - fi * period / frames)
        out.append(f'<g class="f f{fi}" style="animation-delay:{delay:.3f}s">')
        # floor plate and grid lines
        corners = [proj(x, y, 0, ca, sa)[:2] for x, y in ((-gx, -gy), (gx, -gy), (gx, gy), (-gx, gy))]
        out.append(f'<polygon points="{P(corners)}" fill="#181a22" stroke="#2c2f3a"/>')
        lines = []
        for i in range(1, nw):
            (x1, y1, _), (x2, y2, _) = proj(i - gx, -gy, 0, ca, sa), proj(i - gx, gy, 0, ca, sa)
            lines.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
        for j in range(1, 7):
            (x1, y1, _), (x2, y2, _) = proj(-gx, j - gy, 0, ca, sa), proj(gx, j - gy, 0, ca, sa)
            lines.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
        out.append(f'<path d="{"".join(lines)}" stroke="#242733" stroke-width=".8" fill="none"/>')
        # bars, back to front
        drawn = []
        for x, y, z, col in bars:
            x0, y0, x1, y1 = x + (1 - g) / 2, y + (1 - g) / 2, x + (1 + g) / 2, y + (1 + g) / 2
            base = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            depth = proj((x0 + x1) / 2, (y0 + y1) / 2, 0, ca, sa)[2]
            drawn.append((depth, base, z, col))
        drawn.sort(key=lambda t: t[0])
        for _, base, z, col in drawn:
            bot = [proj(px, py, 0, ca, sa) for px, py in base]
            tp = [proj(px, py, z, ca, sa) for px, py in base]
            faces = []
            for e in range(4):
                n = (e + 1) % 4
                # a side faces the camera when its outward normal points toward +y after rotation
                mx = (base[e][0] + base[n][0]) / 2 - (base[0][0] + base[2][0]) / 2
                my = (base[e][1] + base[n][1]) / 2 - (base[0][1] + base[2][1]) / 2
                if mx * sa + my * ca > 1e-6:
                    light = 0.5 + 0.25 * (mx * ca - my * sa) / 0.42
                    pts = [tp[e][:2], tp[n][:2], bot[n][:2], bot[e][:2]]
                    faces.append(f'<polygon points="{P(pts)}" fill="{shade(col, max(.3, min(.8, light)))}"/>')
            faces.append(f'<polygon points="{P([q[:2] for q in tp])}" fill="{col}"/>')
            out.append("".join(faces))
        out.append("</g>")
    counts = [d["contributionCount"] for d in days]
    streak = best = 0
    for n in counts:
        streak = streak + 1 if n else 0
        best = max(best, streak)
    busiest = max(days, key=lambda d: d["contributionCount"])
    out.append(f'<text x="40" y="58" class="h">{cal["totalContributions"]:,} contributions</text>')
    out.append('<text x="40" y="80" class="m">IN THE LAST YEAR</text>')
    out.append(f'<text x="{W - 40}" y="44" class="m" text-anchor="end">LONGEST STREAK  {best} DAYS</text>')
    out.append(f'<text x="{W - 40}" y="62" class="m" text-anchor="end">BUSIEST DAY  {busiest["contributionCount"]} · {busiest["date"]}</text>')
    out.append(f'<text x="{W - 40}" y="80" class="m" text-anchor="end">REDRAWN DAILY · {today}</text>')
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
    with open(os.path.join(outdir, "contributions-3d.svg"), "w") as f:
        f.write(draw_3d(cal, today))
    with open(os.path.join(outdir, "contributions-3d-spin.svg"), "w") as f:
        f.write(draw_3d_spin(cal, today))


if __name__ == "__main__":
    main()
