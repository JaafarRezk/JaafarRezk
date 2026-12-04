#!/usr/bin/env python3
"""Generate the animated SVG assets used by the profile README.

Run from the repository root:  python3 scripts/build_assets.py
Every asset is written in a dark and a light variant to assets/.
Edit the DATA section below to update content.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

# ----------------------------------------------------------------- DATA ----
NAME = "Jaafar Rezk"
ROLE = "FULL-STACK ENGINEER"
TAGLINES = [
    "Designing resilient backend systems",
    "Shipping fast, measurable products",
    "Turning 800 ms calls into 5 ms cache hits",
]
CHIPS = ["3+ years", "NestJS · Laravel · Next.js", "Damascus, Syria"]

METRICS = [  # label, before, after, unit, better ("lower" | "higher")
    ("API response time", 480, 290, "ms", "lower"),
    ("Queue throughput", 150, 420, "jobs/min", "higher"),
    ("CI/CD deploy time", 18, 6, "min", "lower"),
    ("Backend latency (Ajwaa)", 620, 480, "ms", "lower"),
]
CACHE_HIT = 95

TIMELINE = [  # period, role, company, highlight
    ("2025 – now", "Full-Stack Developer", "MITEMAVERICK", "AI bilingual search · 3-tier cache"),
    ("2025 – now", "Full-Stack Developer", "Codify", "−40% latency · 2.8× throughput"),
    ("2024", "Full-Stack Developer", "Ajwaa Tourism & Travel", "+11% conversion · −35% DB load"),
    ("2024", "Back-End Developer", "Ather Company", "Laravel APIs · WebSockets"),
    ("2023", "Laravel Developer", "Maizny Company", "−25% API time · OAuth2"),
]

# --------------------------------------------------------------- THEMES ----
THEMES = {
    "dark": dict(
        bg1="#0D1117", bg2="#0F1A26", border="#30363D", grid="#FFFFFF", gridop=".035",
        title="#F0F6FC", body="#C9D1D9", sub="#8B949E", muted="#6E7681",
        card="#161B22", stroke="#30363D", track="#21262D",
        a1="#2DD4BF", a2="#60A5FA", a3="#A78BFA", glow=".22",
    ),
    "light": dict(
        bg1="#FFFFFF", bg2="#F2F6FA", border="#D0D7DE", grid="#0D1117", gridop=".04",
        title="#0D1117", body="#24292F", sub="#57606A", muted="#8C959F",
        card="#FFFFFF", stroke="#D0D7DE", track="#EAEEF2",
        a1="#0D9488", a2="#2563EB", a3="#7C3AED", glow=".12",
    ),
}
SANS = "font-family=\"-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif\""
MONO = "font-family=\"ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace\""
MONO_W = 0.602  # average monospace glyph width per px of font size


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def defs(t, w, h, extra=""):
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{w}" y2="{h}" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0">
      <stop stop-color="{t['a1']}"/><stop offset=".5" stop-color="{t['a2']}"/><stop offset="1" stop-color="{t['a3']}"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0v24" stroke="{t['grid']}" stroke-opacity="{t['gridop']}"/>
    </pattern>
    <clipPath id="frame"><rect width="{w}" height="{h}" rx="16"/></clipPath>
    {extra}
  </defs>"""


def frame(t, w, h, body, extra_defs="", title="", desc=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-labelledby="t d">
  <title id="t">{esc(title)}</title>
  <desc id="d">{esc(desc)}</desc>
  {defs(t, w, h, extra_defs)}
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
    {body}
  </g>
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="15.5" stroke="{t['border']}"/>
</svg>
"""


# --------------------------------------------------------------- HEADER ----
def header(t):
    w, h = 1200, 330
    extra = f"""<linearGradient id="nameGrad" x1="0" y1="0" x2="600" y2="0" gradientUnits="userSpaceOnUse">
      <stop stop-color="{t['title']}"/><stop offset=".45" stop-color="{t['title']}"/>
      <stop offset=".55" stop-color="{t['a1']}"/><stop offset=".65" stop-color="{t['title']}"/>
      <stop offset="1" stop-color="{t['title']}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-700 0;700 0" dur="7s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="orb"><stop stop-color="{t['a2']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['a2']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="orb2"><stop stop-color="{t['a1']}" stop-opacity="{t['glow']}"/><stop offset="1" stop-color="{t['a1']}" stop-opacity="0"/></radialGradient>"""

    # rotating typed taglines
    fs, x0, y = 19, 72, 228
    cycle = 4.5
    total = cycle * len(TAGLINES)
    clips, lines = [], []
    for i, line in enumerate(TAGLINES):
        tw = len(line) * fs * MONO_W + 4
        a, b = i / len(TAGLINES), (i + 1) / len(TAGLINES)
        type_end = a + (b - a) * 0.45
        hold_end = a + (b - a) * 0.88
        kt = f"0;{a:.4f};{type_end:.4f};{hold_end:.4f};{b:.4f};1"
        clips.append(f"""<clipPath id="tl{i}"><rect x="{x0}" y="{y-22}" height="30" width="0">
      <animate attributeName="width" values="0;0;{tw:.1f};{tw:.1f};0;0" keyTimes="{kt}" dur="{total}s" repeatCount="indefinite"/>
    </rect></clipPath>""")
        lines.append(f"""<g clip-path="url(#tl{i})"><text x="{x0}" y="{y}" fill="{t['body']}" {MONO} font-size="{fs}">{esc(line)}</text></g>
    <rect y="{y-17}" width="10" height="21" rx="1" fill="{t['a1']}" opacity="0">
      <animate attributeName="x" values="{x0};{x0};{x0+tw:.1f};{x0+tw:.1f};{x0};{x0}" keyTimes="{kt}" dur="{total}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;1;1;0;0" keyTimes="0;{a:.4f};{(a+0.001):.4f};{(b-0.002):.4f};{b:.4f};1" calcMode="discrete" dur="{total}s" repeatCount="indefinite"/>
    </rect>""")
    extra += "\n    " + "\n    ".join(clips)

    chips, cx = [], 72
    for c in CHIPS:
        cw = len(c) * 12.5 * MONO_W + 28
        chips.append(f"""<rect x="{cx}" y="258" width="{cw:.1f}" height="28" rx="14" fill="{t['card']}" stroke="{t['stroke']}"/>
    <text x="{cx + cw/2:.1f}" y="276.5" text-anchor="middle" fill="{t['sub']}" {MONO} font-size="12.5">{esc(c)}</text>""")
        cx += cw + 10

    # cache-layer visual
    layers = [("L1", "In-memory LRU", "1–5 ms"), ("L2", "Redis", "10–50 ms"), ("L3", "Queued AI service", "200–800 ms")]
    cards, ys = [], []
    for i, (k, label, lat) in enumerate(layers):
        yy = 92 + i * 66
        ys.append(yy + 24)
        cards.append(f"""<rect x="836" y="{yy}" width="300" height="48" rx="10" fill="{t['card']}" stroke="{t['stroke']}"/>
    <rect x="836" y="{yy}" width="300" height="48" rx="10" stroke="{t['a1']}" stroke-opacity="0">
      <animate attributeName="stroke-opacity" values="0;.9;0" dur="{[1.6, 4.8, 9.6][i]}s" begin="{[0.55, 2.9, 7.4][i]}s" repeatCount="indefinite"/>
    </rect>
    <text x="856" y="{yy+30}" fill="{t['a1']}" {MONO} font-size="13" font-weight="600">{k}</text>
    <text x="886" y="{yy+30}" fill="{t['body']}" {SANS} font-size="15" font-weight="500">{label}</text>
    <text x="1120" y="{yy+30}" text-anchor="end" fill="{t['sub']}" {MONO} font-size="12">{lat}</text>
    <circle cx="806" cy="{yy+24}" r="5" fill="{t['card']}" stroke="{t['a1']}" stroke-width="2"/>""")
    rail = f"""<text x="806" y="52" text-anchor="middle" fill="{t['muted']}" {MONO} font-size="11" letter-spacing="1">REQ</text>
    <path d="M806 62V{ys[-1]}" stroke="{t['stroke']}" stroke-width="2" stroke-dasharray="4 4">
      <animate attributeName="stroke-dashoffset" values="16;0" dur="1s" repeatCount="indefinite"/>
    </path>"""
    packets = ""
    for target, dur, begin, col in [(ys[0], 1.6, 0, t["a1"]), (ys[1], 4.8, 0.8, t["a2"]), (ys[2], 9.6, 2.0, t["a3"])]:
        packets += f"""<circle cx="806" cy="62" r="4" fill="{col}" opacity="0">
      <animate attributeName="cy" values="62;{target};{target}" keyTimes="0;.35;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.05;.35;.45;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>
    </circle>"""

    body = f"""<rect x="760" width="440" height="{h}" fill="url(#grid)"/>
    <circle cx="1080" cy="40" r="240" fill="url(#orb)">
      <animate attributeName="cx" values="1080;980;1080" dur="14s" repeatCount="indefinite"/>
    </circle>
    <circle cx="120" cy="330" r="260" fill="url(#orb2)">
      <animate attributeName="cy" values="330;290;330" dur="11s" repeatCount="indefinite"/>
    </circle>
    <circle cx="78" cy="90" r="4" fill="{t['a1']}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
    <text x="92" y="95" fill="{t['a1']}" {MONO} font-size="14" letter-spacing="2.5">{ROLE}</text>
    <text x="69" y="162" fill="url(#nameGrad)" {SANS} font-size="62" font-weight="750" letter-spacing="-1.8">{esc(NAME)}</text>
    <rect x="72" y="184" width="0" height="3" rx="1.5" fill="url(#ac)">
      <animate attributeName="width" from="0" to="190" dur="1.2s" begin=".3s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/>
    </rect>
    {"".join(lines)}
    {"".join(chips)}
    {rail}
    {"".join(cards)}
    {packets}
    <text x="836" y="306" fill="{t['muted']}" {MONO} font-size="11" letter-spacing="1">CACHE-FIRST SEARCH · ~{CACHE_HIT}% HIT RATE</text>"""
    return frame(t, w, h, body, extra, f"{NAME} — Full-Stack Engineer",
                 "Animated header: name, rotating taglines and a three-layer cache diagram.")


# --------------------------------------------------------------- IMPACT ----
def impact(t):
    w, h = 1200, 400
    # donut
    r, cx, cy = 92, 200, 212
    circ = 2 * 3.14159265 * r
    hit = circ * CACHE_HIT / 100
    donut = f"""<text x="64" y="58" fill="{t['title']}" {SANS} font-size="20" font-weight="650">Engineering impact</text>
    <text x="64" y="82" fill="{t['sub']}" {SANS} font-size="14">Measured before / after, in production</text>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t['track']}" stroke-width="18"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" stroke="url(#ring)" stroke-width="18" stroke-linecap="round"
            stroke-dasharray="0 {circ:.1f}" transform="rotate(-90 {cx} {cy})">
      <animate attributeName="stroke-dasharray" from="0 {circ:.1f}" to="{hit:.1f} {circ:.1f}" dur="1.8s" begin=".2s" fill="freeze"
               calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/>
    </circle>
    <text x="{cx}" y="{cy+8}" text-anchor="middle" fill="{t['title']}" {SANS} font-size="44" font-weight="750">{CACHE_HIT}%</text>
    <text x="{cx}" y="{cy+34}" text-anchor="middle" fill="{t['sub']}" {SANS} font-size="13">served from cache</text>
    <path d="M400 70V350" stroke="{t['stroke']}"/>"""

    bars = ""
    x0, bw = 470, 560
    for i, (label, before, after, unit, better) in enumerate(METRICS):
        y = 70 + i * 76
        mx = max(before, after)
        wb, wa = bw * before / mx, bw * after / mx
        if better == "lower":
            delta = f"−{round((before-after)/before*100)}%"
        else:
            delta = f"{after/before:.1f}×"
        d = 0.35 + i * 0.25
        bars += f"""<text x="{x0}" y="{y}" fill="{t['body']}" {SANS} font-size="15" font-weight="600">{esc(label)}</text>
    <text x="{x0+bw+80}" y="{y}" text-anchor="end" fill="{t['a1']}" {MONO} font-size="15" font-weight="700" opacity="0">{delta}
      <animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d+1:.2f}s" fill="freeze"/></text>
    <rect x="{x0}" y="{y+12}" width="{wb:.1f}" height="10" rx="5" fill="{t['track']}"/>
    <text x="{x0+wb+10:.1f}" y="{y+21}" fill="{t['muted']}" {MONO} font-size="11.5">{before} {unit}</text>
    <rect x="{x0}" y="{y+28}" width="0" height="10" rx="5" fill="url(#ac)">
      <animate attributeName="width" from="0" to="{wa:.1f}" dur="1.1s" begin="{d:.2f}s" fill="freeze" calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/>
    </rect>
    <text x="{x0+wa+10:.1f}" y="{y+37}" fill="{t['body']}" {MONO} font-size="11.5" font-weight="600" opacity="0">{after} {unit}
      <animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{d+.9:.2f}s" fill="freeze"/></text>"""
    legend = f"""<rect x="{x0}" y="362" width="18" height="8" rx="4" fill="{t['track']}"/>
    <text x="{x0+26}" y="370" fill="{t['sub']}" {SANS} font-size="12">Before</text>
    <rect x="{x0+90}" y="362" width="18" height="8" rx="4" fill="url(#ac)"/>
    <text x="{x0+116}" y="370" fill="{t['sub']}" {SANS} font-size="12">After</text>
    <text x="{x0+bw+80}" y="370" text-anchor="end" fill="{t['muted']}" {SANS} font-size="12">+ 25–45% faster SQL on 1.2M+ row tables</text>"""
    extra = f"""<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient>"""
    return frame(t, w, h, donut + bars + legend, extra, "Engineering impact",
                 "Charts: 95% cache hit rate; API 480→290 ms; queue 150→420 jobs/min; deploys 18→6 min; backend 620→480 ms.")


# --------------------------------------------------------- ARCHITECTURE ----
def architecture(t):
    w, h = 1200, 300
    nodes = [  # x, label, sub, latency
        (60, "Request", "client / SSR", ""),
        (290, "L1 · LRU", "in-memory", "1–5 ms"),
        (520, "L2 · Redis", "shared cache", "10–50 ms"),
        (750, "BullMQ", "rate-limited queue", ""),
        (980, "L3 · AI", "transliteration", "200–800 ms"),
    ]
    nw, nh, ny = 160, 76, 112
    body = f"""<rect width="{w}" height="{h}" fill="url(#grid)"/>
    <text x="60" y="52" fill="{t['title']}" {SANS} font-size="20" font-weight="650">Cache-first search pipeline</text>
    <text x="60" y="76" fill="{t['sub']}" {SANS} font-size="14">Each layer absorbs traffic before it reaches a slower, more expensive one</text>"""
    for i in range(len(nodes) - 1):
        x1 = nodes[i][0] + nw
        x2 = nodes[i + 1][0]
        lbl = "miss" if i >= 1 else ""
        body += f"""<path d="M{x1} {ny+nh/2}H{x2}" stroke="{t['stroke']}" stroke-width="2" stroke-dasharray="5 5">
      <animate attributeName="stroke-dashoffset" values="20;0" dur="1s" repeatCount="indefinite"/></path>
    <text x="{(x1+x2)/2}" y="{ny+nh/2-10}" text-anchor="middle" fill="{t['muted']}" {MONO} font-size="11">{lbl}</text>"""
    # write-back arc
    body += f"""<path id="wb" d="M1060 {ny+nh+32} C1060 268, 600 268, 600 {ny+nh+32}" stroke="{t['a3']}" stroke-opacity=".55" stroke-width="1.5" stroke-dasharray="4 6">
      <animate attributeName="stroke-dashoffset" values="0;20" dur="1s" repeatCount="indefinite"/></path>
    <text x="830" y="286" text-anchor="middle" fill="{t['a3']}" {MONO} font-size="11">write-back → next request hits cache</text>"""
    for x, label, sub, lat in nodes:
        body += f"""<rect x="{x}" y="{ny}" width="{nw}" height="{nh}" rx="12" fill="{t['card']}" stroke="{t['stroke']}"/>
    <text x="{x+nw/2}" y="{ny+32}" text-anchor="middle" fill="{t['title']}" {SANS} font-size="16" font-weight="650">{esc(label)}</text>
    <text x="{x+nw/2}" y="{ny+52}" text-anchor="middle" fill="{t['sub']}" {SANS} font-size="12.5">{esc(sub)}</text>
    <text x="{x+nw/2}" y="{ny+nh+22}" text-anchor="middle" fill="{t['a1']}" {MONO} font-size="12">{lat}</text>"""
    # packets: most stop at L1, fewer reach L2, rare reach AI
    cyv = ny + nh / 2
    for end, dur, begin, col, n in [(290, 1.4, 0, t["a1"], 3), (520, 3.2, .5, t["a2"], 1), (980, 6.4, 1.2, t["a3"], 1)]:
        for k in range(n):
            b = begin + k * dur / n
            body += f"""<circle cx="{60+nw}" cy="{cyv}" r="5" fill="{col}" opacity="0">
      <animate attributeName="cx" values="{60+nw};{end};{end}" keyTimes="0;.6;1" dur="{dur}s" begin="{b:.2f}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.05;.6;.7;1" dur="{dur}s" begin="{b:.2f}s" repeatCount="indefinite"/>
    </circle>"""
    body += f"""<circle r="4" fill="{t['a3']}" opacity="0">
      <set attributeName="opacity" to="1" begin="1s"/>
      <animateMotion dur="3.2s" begin="1s" repeatCount="indefinite" keyPoints="0;1;1" keyTimes="0;.8;1" calcMode="linear"><mpath href="#wb"/></animateMotion>
    </circle>"""
    return frame(t, w, h, body, "", "Cache-first search pipeline",
                 "Animated diagram: Request → in-memory LRU → Redis → BullMQ → AI service, with write-back.")


# ------------------------------------------------------------- TIMELINE ----
def timeline(t):
    w, row = 1200, 74
    h = 100 + row * len(TIMELINE)
    body = f"""<text x="60" y="52" fill="{t['title']}" {SANS} font-size="20" font-weight="650">Experience</text>
    <path d="M226 88V{h-40}" stroke="{t['stroke']}" stroke-width="2"/>
    <path d="M226 88V88" stroke="url(#vline)" stroke-width="2">
      <animate attributeName="d" from="M226 88V88" to="M226 88V{h-40}" dur="{0.4*len(TIMELINE)+.4:.1f}s" fill="freeze"/></path>"""
    for i, (period, role, company, hl) in enumerate(TIMELINE):
        y = 100 + i * row
        b = 0.2 + i * 0.4
        current = "now" in period
        pulse = f"""<circle cx="226" cy="{y+12}" r="7" stroke="{t['a1']}" fill="none">
        <animate attributeName="r" values="7;15" dur="1.8s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".8;0" dur="1.8s" repeatCount="indefinite"/></circle>""" if current else ""
        body += f"""<g opacity="0">
      <animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{b:.1f}s" fill="freeze"/>
      <animateTransform attributeName="transform" type="translate" from="16 0" to="0 0" dur=".5s" begin="{b:.1f}s" fill="freeze"/>
      <text x="196" y="{y+17}" text-anchor="end" fill="{t['sub']}" {MONO} font-size="13">{esc(period)}</text>
      {pulse}
      <circle cx="226" cy="{y+12}" r="7" fill="{t['bg1']}" stroke="{t['a1'] if current else t['muted']}" stroke-width="2.5"/>
      <text x="256" y="{y+18}" fill="{t['title']}" {SANS} font-size="17" font-weight="650">{esc(company)}</text>
      <text x="256" y="{y+42}" fill="{t['sub']}" {SANS} font-size="14">{esc(role)}</text>
      <text x="1140" y="{y+18}" text-anchor="end" fill="{t['a1']}" {MONO} font-size="13">{esc(hl)}</text>
    </g>"""
    extra = f"""<linearGradient id="vline" x1="0" y1="88" x2="0" y2="{h-40}" gradientUnits="userSpaceOnUse"><stop stop-color="{t['a1']}"/><stop offset="1" stop-color="{t['a3']}"/></linearGradient>"""
    return frame(t, w, h, body, extra, "Experience timeline",
                 "; ".join(f"{p}: {r} at {c}" for p, r, c, _ in TIMELINE))


# --------------------------------------------------------------- FOOTER ----
def footer(t):
    w, h = 1200, 120
    waves = ""
    for i, (op, amp, dur) in enumerate([(".18", 14, 9), (".28", 10, 7), (".5", 7, 5)]):
        base = 60 + i * 14
        d1 = f"M0 {base} C300 {base-amp} 600 {base+amp} 900 {base} S1200 {base-amp} 1500 {base} V{h} H0Z"
        d2 = f"M0 {base} C300 {base+amp} 600 {base-amp} 900 {base} S1200 {base+amp} 1500 {base} V{h} H0Z"
        waves += f"""<path d="{d1}" fill="url(#ac)" fill-opacity="{op}">
      <animate attributeName="d" values="{d1};{d2};{d1}" dur="{dur}s" repeatCount="indefinite"/></path>"""
    body = waves + f"""<text x="600" y="44" text-anchor="middle" fill="{t['sub']}" {MONO} font-size="13" letter-spacing="2">THANKS FOR VISITING</text>"""
    return frame(t, w, h, body, "", "Footer", "Animated wave footer.")


def main():
    OUT.mkdir(exist_ok=True)
    for name, t in THEMES.items():
        for kind, fn in [("header", header), ("impact", impact), ("architecture", architecture),
                         ("timeline", timeline), ("footer", footer)]:
            (OUT / f"{kind}-{name}.svg").write_text(fn(t), encoding="utf-8")
    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
