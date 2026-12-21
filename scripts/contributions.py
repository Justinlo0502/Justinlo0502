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


def draw_3d_spin(cal, today, period=20):
    """The 3D calendar on a turntable, smooth inside a plain <img>.

    The floor rotates with animateTransform. Each bar face is a polygon whose
    corners are SMIL-animated through keyframes every few degrees, so the
    browser interpolates between them at full frame rate. Painter's order
    changes as it turns, so the bars are drawn once per angular sector, each
    copy visible only while the camera is in its sector.
    """
    import math
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = cal["weeks"]
    W, H = 1000, 500
    cx, cy = 500, 290
    k = 13.5                        # pixels per cell
    elev = math.radians(30)
    se, ce = math.sin(elev), math.cos(elev)
    top = ["#2a2d38", "#6b5523", "#9c7a2e", "#d1a541", "#ffd36a"]
    maxn = max([d["contributionCount"] for d in days] + [1])
    nw = len(weeks)
    gx, gy = nw / 2, 3.5
    g = 0.84
    bars = []
    for i, w in enumerate(weeks):
        for d in w["contributionDays"]:
            n = d["contributionCount"]
            if n:
                x, y = i - gx, d["weekday"] - gy
                x0, y0, x1, y1 = x + (1 - g) / 2, y + (1 - g) / 2, x + (1 + g) / 2, y + (1 + g) / 2
                z = 3 + 85 * (n / maxn) ** 0.6
                bars.append(([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, top[LEVELS.index(d["contributionLevel"])]))
    K = 48 if len(bars) < 150 else 32   # keyframes per turn
    S = 8                               # sectors with their own draw order
    per = K // S

    def shade(hexc, f):
        r, gg, b = (int(hexc[j:j + 2], 16) for j in (1, 3, 5))
        return "#%02x%02x%02x" % (int(r * f), int(gg * f), int(b * f))

    def proj(x, y, z, a):
        ca, sa = math.cos(a), math.sin(a)
        xr, yr = x * ca - y * sa, x * sa + y * ca
        return cx + xr * k, cy + yr * k * se - z * ce

    def pts(P):
        return " ".join(f"{px:.0f},{py:.0f}" for px, py in P)

    T = f'dur="{period}s" repeatCount="indefinite"'
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="{cal["totalContributions"]:,} contributions in the last year, as a slowly spinning 3D calendar">',
        "<style>.h{font:700 22px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#f3e9cf}"
        ".m{font:400 11px 'JetBrains Mono',ui-monospace,Consolas,monospace;fill:#a59a80;letter-spacing:1px}</style>",
        f'<rect width="{W}" height="{H}" rx="14" fill="#0e0f13"/>',
    ]
    # floor: rotate in the ground plane, then squash for the camera height
    grid = "".join(f"M{(i - gx) * k:.1f} {-gy * k:.1f}V{gy * k:.1f}" for i in range(1, nw))
    grid += "".join(f"M{-gx * k:.1f} {(j - gy) * k:.1f}H{gx * k:.1f}" for j in range(1, 7))
    out.append(f'<g transform="translate({cx} {cy}) scale(1 {se:.4f})"><g>'
               f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" {T}/>'
               f'<rect x="{-gx * k:.1f}" y="{-gy * k:.1f}" width="{2 * gx * k:.1f}" height="{2 * gy * k:.1f}" fill="#181a22" stroke="#2c2f3a" stroke-width="1.5"/>'
               f'<path d="{grid}" stroke="#242733" stroke-width="1" fill="none"/></g></g>')
    for sct in range(S):
        f0, f1 = sct * per, (sct + 1) * per
        t0, t1 = f0 / K, f1 / K
        if sct == 0:
            vis = f'<animate attributeName="visibility" calcMode="discrete" keyTimes="0;{t1:.4f}" values="visible;hidden" {T}/>'
            start = "visible"
        else:
            vis = (f'<animate attributeName="visibility" calcMode="discrete" keyTimes="0;{t0:.4f};{t1:.4f}" '
                   f'values="hidden;visible;hidden" {T}/>')
            start = "hidden"
        out.append(f'<g visibility="{start}">{vis}')
        mid = 2 * math.pi * (f0 + f1) / 2 / K
        order = sorted(bars, key=lambda bz: sum(p[0] for p in bz[0]) * math.sin(mid) + sum(p[1] for p in bz[0]) * math.cos(mid))
        frames = list(range(f0, f1 + 1))
        kt = [0.0] + [f / K for f in frames] + [1.0]
        kts = ";".join(f"{t:.4f}" for t in kt)
        for base, z, col in order:
            acx = sum(p[0] for p in base) / 4
            acy = sum(p[1] for p in base) / 4
            for e in range(4):
                n = (e + 1) % 4
                mx = (base[e][0] + base[n][0]) / 2 - acx
                my = (base[e][1] + base[n][1]) / 2 - acy
                # sector edges sit on multiples of 45 degrees and faces only flip on multiples
                # of 90, so a face hidden in the middle of the sector stays hidden all sector
                if mx * math.sin(mid) + my * math.cos(mid) <= 0:
                    continue
                vals, fills = [], []
                for f in frames:
                    a = 2 * math.pi * f / K
                    te, tn = proj(*base[e], z, a), proj(*base[n], z, a)
                    if mx * math.sin(a) + my * math.cos(a) > 1e-6:
                        vals.append(pts([te, tn, proj(*base[n], 0, a), proj(*base[e], 0, a)]))
                        light = 0.55 + 0.25 * (mx * math.cos(a) - my * math.sin(a)) / 0.42
                    else:
                        vals.append(pts([te, tn, tn, te]))
                        light = 0.55
                    fills.append(shade(col, max(.3, min(.8, light))))
                vv = ";".join([vals[0]] + vals + [vals[-1]])
                ff = ";".join([fills[0]] + fills + [fills[-1]])
                out.append(f'<polygon points="{vals[0]}" fill="{fills[0]}"><animate attributeName="points" keyTimes="{kts}" values="{vv}" {T}/>'
                           f'<animate attributeName="fill" keyTimes="{kts}" values="{ff}" {T}/></polygon>')
            tv = [pts([proj(px, py, z, 2 * math.pi * f / K) for px, py in base]) for f in frames]
            out.append(f'<polygon points="{tv[0]}" fill="{col}"><animate attributeName="points" keyTimes="{kts}" '
                       f'values="{";".join([tv[0]] + tv + [tv[-1]])}" {T}/></polygon>')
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
    with open(os.path.join(outdir, "contributions-3d-turntable.svg"), "w") as f:
        f.write(draw_3d_spin(cal, today))


if __name__ == "__main__":
    main()
