#!/usr/bin/env python3
"""Build animated GitHub analytics SVGs (stats, languages, activity) from the GraphQL API.

Usage:  GITHUB_TOKEN=... python3 scripts/github_stats.py <login> <out_dir>
Run daily by .github/workflows/profile.yml; results are published to the `output` branch.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_assets import MONO, SANS, THEMES, esc, frame  # noqa: E402

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    pullRequests { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar { totalContributions weeks { contributionDays { contributionCount } } }
    }
  }
}"""


def fetch(login: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if "errors" in payload:
        raise SystemExit(payload["errors"])
    return payload["data"]["user"]


def fmt(n: int) -> str:
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def stats_svg(t, u):
    cc = u["contributionsCollection"]
    repos = u["repositories"]
    items = [
        ("Contributions · last year", cc["contributionCalendar"]["totalContributions"]),
        ("Commits · last year", cc["totalCommitContributions"] + cc["restrictedContributionsCount"]),
        ("Pull requests", u["pullRequests"]["totalCount"]),
        ("Public repositories", repos["totalCount"]),
        ("Stars earned", sum(n["stargazerCount"] for n in repos["nodes"])),
        ("Followers", u["followers"]["totalCount"]),
    ]
    w, h = 590, 300
    body = f"""<text x="36" y="48" fill="{t['title']}" {SANS} font-size="18" font-weight="650">GitHub stats</text>"""
    for i, (label, val) in enumerate(items):
        col, row = i % 2, i // 2
        x, y = 36 + col * 268, 76 + row * 72
        b = 0.15 + i * 0.12
        body += f"""<g opacity="0">
      <animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{b:.2f}s" fill="freeze"/>
      <animateTransform attributeName="transform" type="translate" from="0 10" to="0 0" dur=".5s" begin="{b:.2f}s" fill="freeze"/>
      <rect x="{x}" y="{y}" width="250" height="60" rx="10" fill="{t['card']}" stroke="{t['stroke']}"/>
      <rect x="{x}" y="{y+14}" width="3" height="32" rx="1.5" fill="url(#ac)"/>
      <text x="{x+18}" y="{y+37}" fill="{t['title']}" {SANS} font-size="24" font-weight="700">{fmt(val)}</text>
      <text x="{x+236}" y="{y+36}" text-anchor="end" fill="{t['sub']}" {SANS} font-size="12.5">{esc(label)}</text>
    </g>"""
    return frame(t, w, h, body, "", "GitHub stats", "; ".join(f"{l}: {v}" for l, v in items))


def languages_svg(t, u):
    totals: dict = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            prev = totals.get(name, (0, e["node"]["color"] or t["muted"]))
            totals[name] = (prev[0] + e["size"], prev[1])
    top = sorted(totals.items(), key=lambda kv: -kv[1][0])[:8]
    whole = sum(v[0] for _, v in top) or 1
    w, h = 590, 300
    body = f"""<text x="36" y="48" fill="{t['title']}" {SANS} font-size="18" font-weight="650">Most used languages</text>
    <clipPath id="barclip"><rect x="36" y="72" width="518" height="12" rx="6"/></clipPath>
    <rect x="36" y="72" width="518" height="12" rx="6" fill="{t['track']}"/>"""
    x, seg = 36.0, ""
    for i, (name, (size, color)) in enumerate(top):
        sw = 518 * size / whole
        seg += f"""<rect x="{x:.1f}" y="72" width="0" height="12" fill="{color}">
      <animate attributeName="width" from="0" to="{sw:.1f}" dur=".6s" begin="{0.2+i*0.12:.2f}s" fill="freeze"/></rect>"""
        x += sw
    body += f'<g clip-path="url(#barclip)">{seg}</g>'
    for i, (name, (size, color)) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 36 + col * 268, 124 + row * 40
        body += f"""<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{0.4+i*0.1:.2f}s" fill="freeze"/>
      <circle cx="{lx+6}" cy="{ly-5}" r="6" fill="{color}"/>
      <text x="{lx+22}" y="{ly}" fill="{t['body']}" {SANS} font-size="14" font-weight="500">{esc(name)}</text>
      <text x="{lx+250}" y="{ly}" text-anchor="end" fill="{t['sub']}" {MONO} font-size="13">{size/whole*100:.1f}%</text></g>"""
    return frame(t, w, h, body, "", "Most used languages",
                 ", ".join(f"{n} {s/whole*100:.1f}%" for n, (s, _) in top))


def activity_svg(t, u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    vals = [sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in weeks]
    total = sum(vals)
    w, h = 1200, 320
    x0, x1, y0, y1 = 70, 1150, 250, 90
    mx = max(vals) or 1
    step = (x1 - x0) / max(len(vals) - 1, 1)
    pts = [(x0 + i * step, y0 - (y0 - y1) * v / mx) for i, v in enumerate(vals)]
    # smooth path (Catmull-Rom → Bézier)
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0, p1, p2 = pts[max(i - 1, 0)], pts[i], pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        c1y, c2y = min(c1[1], y0), min(c2[1], y0)
        d += f" C{c1[0]:.1f} {c1y:.1f} {c2[0]:.1f} {c2y:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    area = d + f" L{x1} {y0} L{x0} {y0} Z"
    grid = "".join(
        f"""<path d="M{x0} {y0-(y0-y1)*k/4:.1f}H{x1}" stroke="{t['stroke']}" stroke-opacity=".6" stroke-dasharray="2 6"/>
    <text x="{x0-12}" y="{y0-(y0-y1)*k/4+4:.1f}" text-anchor="end" fill="{t['muted']}" {MONO} font-size="11">{round(mx*k/4)}</text>"""
        for k in range(5))
    peak_i = max(range(len(vals)), key=lambda i: vals[i])
    px, py = pts[peak_i]
    extra = f"""<linearGradient id="area" x1="0" y1="{y1}" x2="0" y2="{y0}" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t['a1']}" stop-opacity=".35"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></linearGradient>
    <linearGradient id="lineg" x1="{x0}" y1="0" x2="{x1}" y2="0" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient>
    <clipPath id="reveal"><rect x="0" y="0" width="0" height="{h}">
      <animate attributeName="width" from="0" to="{w}" dur="2.2s" begin=".2s" fill="freeze" calcMode="spline" keySplines=".3 .6 .3 1" keyTimes="0;1"/></rect></clipPath>"""
    body = f"""<text x="70" y="48" fill="{t['title']}" {SANS} font-size="20" font-weight="650">Contribution activity</text>
    <text x="70" y="72" fill="{t['sub']}" {SANS} font-size="14">{total} contributions in the last year · weekly totals</text>
    {grid}
    <g clip-path="url(#reveal)">
      <path d="{area}" fill="url(#area)"/>
      <path d="{d}" stroke="url(#lineg)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    </g>
    <g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".4s" begin="2.2s" fill="freeze"/>
      <circle cx="{px:.1f}" cy="{py:.1f}" r="5" fill="{t['bg1']}" stroke="{t['a2']}" stroke-width="2.5"/>
      <circle cx="{px:.1f}" cy="{py:.1f}" r="5" stroke="{t['a2']}">
        <animate attributeName="r" values="5;14" dur="1.8s" begin="2.2s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".8;0" dur="1.8s" begin="2.2s" repeatCount="indefinite"/></circle>
      <text x="{px:.1f}" y="{py-16:.1f}" text-anchor="middle" fill="{t['body']}" {MONO} font-size="12">peak · {vals[peak_i]}</text>
    </g>
    <text x="{x0}" y="{y0+30}" fill="{t['muted']}" {MONO} font-size="11">52 weeks ago</text>
    <text x="{x1}" y="{y0+30}" text-anchor="end" fill="{t['muted']}" {MONO} font-size="11">this week</text>"""
    return frame(t, w, h, body, extra, "Contribution activity", f"{total} contributions in the last year")


def main():
    login, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    user = fetch(login, os.environ["GITHUB_TOKEN"])
    for name, t in THEMES.items():
        for kind, fn in [("stats", stats_svg), ("languages", languages_svg), ("activity", activity_svg)]:
            (out / f"{kind}-{name}.svg").write_text(fn(t, user), encoding="utf-8")
    print("wrote", sorted(p.name for p in out.glob("*.svg")))


if __name__ == "__main__":
    main()
