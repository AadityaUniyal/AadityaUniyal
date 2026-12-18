"""Build the profile header (light + dark) as a cartoon-style git commit graph.

Usage:  python scripts/make_header.py
Writes assets/header-light.svg and assets/header-dark.svg.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)

SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', Consolas, 'Courier New', monospace"

THEMES = {
    "light": dict(bg="#fbf7ef", ink="#1f2328", muted="#59636e", grid="#e6dccb", line="#d9cfbe",
                  main="#3b6fe0", ai="#ef6a49", be="#1f9d63",
                  main_t="#e3ebff", ai_t="#ffe3da", be_t="#d6f2e4",
                  term="#1f2328", term_edge="#1f2328", term_text="#e6edf3", shadow="#1f2328"),
    "dark": dict(bg="#12161c", ink="#eef1f4", muted="#9aa4ae", grid="#222a33", line="#2d3640",
                 main="#79a2ff", ai="#ff8d70", be="#45d195",
                 main_t="#1d2a44", ai_t="#3a2420", be_t="#16342a",
                 term="#0b0e12", term_edge="#3a4450", term_text="#e6edf3", shadow="#000000"),
}

W, H = 1200, 478
MAIN_Y, AI_Y, BE_Y = 335, 282, 388


def tag(x, y, text, date, fill, stroke, ink, muted, bg, delay):
    """A two-line git-tag shaped label (name + date) whose pointed tip sits at (x, y)."""
    w = max(len(text) * 9.0, len(date) * 7.4) + 32
    d = f"M{x},{y} L{x + 13},{y - 21} H{x + w} q5,0 5,5 V{y + 16} q0,5 -5,5 H{x + 13} Z"
    return (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur="0.4s" fill="freeze"/>'
            f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>'
            f'<circle cx="{x + 12}" cy="{y}" r="2.6" fill="{bg}" stroke="{stroke}" stroke-width="1.6"/>'
            f'<text x="{x + 22}" y="{y - 3}" font-family="{MONO}" font-size="15" font-weight="700" fill="{ink}">{text}</text>'
            f'<text x="{x + 22}" y="{y + 14}" font-family="{MONO}" font-size="12" fill="{muted}">{date}</text></g>')


def commit(x, y, color, bg, delay, head=False):
    fill = color if head else bg
    s = (f'<circle cx="{x}" cy="{y}" r="0" fill="{fill}" stroke="{color}" stroke-width="4">'
         f'<animate attributeName="r" values="0;12;9" keyTimes="0;0.6;1" begin="{delay:.2f}s" dur="0.45s" fill="freeze"/></circle>')
    if head:
        s += (f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{color}" stroke-width="2" opacity="0">'
              f'<animate attributeName="r" values="9;24" dur="2s" begin="{delay + 0.5:.2f}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0.8;0" dur="2s" begin="{delay + 0.5:.2f}s" repeatCount="indefinite"/></circle>')
    return s


def branch_path(d, color, delay, length=900):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" '
            f'stroke-dasharray="{length}" stroke-dashoffset="{length}">'
            f'<animate attributeName="stroke-dashoffset" from="{length}" to="0" begin="{delay:.2f}s" dur="1.1s" fill="freeze"/></path>')


def build(name, t):
    p = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">Aaditya Uniyal</title>
<desc id="desc">Aaditya Uniyal builds AI agents and the backends they run on. Dehradun, India. B.Tech CSE at Graphic Era University, Lead of GDG on Campus GEU. Drawn as a git commit graph: started B.Tech at GEU; built MiniCloud and Darkstori on a backend branch; built Quorum and interned at Cenlub Systems and FlyRank AI on an AI branch; merged into main as GDG Lead.</desc>
<defs>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{t["grid"]}"/></pattern>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="{t["bg"]}"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
''']
    # ── identity ──
    p.append(f'''<g font-family="{SANS}">
  <text x="56" y="112" font-size="68" font-weight="800" fill="{t["ink"]}" letter-spacing="-1.5">Aaditya Uniyal<tspan fill="{t["ai"]}">.</tspan></text>
  <text x="60" y="158" font-size="24" fill="{t["muted"]}">I build AI agents and the backends they run on.</text>
  <g font-size="16.5" fill="{t["muted"]}">
    <circle cx="66" cy="194" r="5" fill="{t["main"]}"/><text x="78" y="200">Dehradun, India</text>
    <circle cx="222" cy="194" r="5" fill="{t["be"]}"/><text x="234" y="200">B.Tech CSE '28</text>
    <circle cx="368" cy="194" r="5" fill="{t["ai"]}"/><text x="380" y="200">Lead, GDG on Campus GEU</text>
  </g>
</g>
''')
    # ── terminal sticker ──
    tx, ty, tw, th = 818, 34, 336, 156
    p.append(f'''<g transform="rotate(-3 {tx + tw / 2} {ty + th / 2})">
  <rect x="{tx + 7}" y="{ty + 8}" width="{tw}" height="{th}" rx="14" fill="{t["shadow"]}" opacity="0.9"/>
  <rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="14" fill="{t["term"]}" stroke="{t["term_edge"]}" stroke-width="2.5"/>
  <circle cx="{tx + 22}" cy="{ty + 20}" r="5.5" fill="#ff5f57"/><circle cx="{tx + 40}" cy="{ty + 20}" r="5.5" fill="#febc2e"/><circle cx="{tx + 58}" cy="{ty + 20}" r="5.5" fill="#28c840"/>
  <text x="{tx + tw - 18}" y="{ty + 25}" font-family="{MONO}" font-size="12" fill="#7d8590" text-anchor="end">~/aaditya</text>
  <g font-family="{MONO}" font-size="14.5" fill="{t["term_text"]}">
    <text x="{tx + 20}" y="{ty + 58}"><tspan fill="#3fb950">$</tspan> git status</text>
    <text x="{tx + 20}" y="{ty + 84}" fill="#9aa4ae">On branch <tspan fill="#79c0ff">main</tspan></text>
    <text x="{tx + 20}" y="{ty + 108}" fill="#9aa4ae">Ahead of plan by <tspan fill="#ffa657">2 internships</tspan>.</text>
    <text x="{tx + 20}" y="{ty + 134}"><tspan fill="#3fb950">$</tspan> <tspan>git push</tspan></text>
    <rect x="{tx + 118}" y="{ty + 121}" width="9" height="17" fill="{t["term_text"]}"><animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>
  </g>
</g>
''')
    # ── commit graph ──
    g = []
    g.append(branch_path(f"M50,{MAIN_Y} H1150", t["main"], 0.2, 1100))
    g.append(branch_path(f"M180,{MAIN_Y} C215,{MAIN_Y} 215,{BE_Y} 250,{BE_Y} H560 C595,{BE_Y} 595,{MAIN_Y} 630,{MAIN_Y}", t["be"], 0.55, 520))
    g.append(branch_path(f"M560,{MAIN_Y} C595,{MAIN_Y} 595,{AI_Y} 630,{AI_Y} H960 C995,{AI_Y} 995,{MAIN_Y} 1030,{MAIN_Y}", t["ai"], 0.9, 520))
    g.append(f'<text x="262" y="{BE_Y - 14}" font-family="{MONO}" font-size="13" font-style="italic" fill="{t["be"]}">feat/backend</text>')
    g.append(f'<text x="640" y="{AI_Y + 30}" font-family="{MONO}" font-size="13" font-style="italic" fill="{t["ai"]}">feat/ai</text>')

    commits = [
        (95, MAIN_Y, "main", "B.Tech @ GEU", "Aug 2024", "above", 0.5),
        (330, BE_Y, "be", "MiniCloud", "Jan 2026", "below", 1.0),
        (460, BE_Y, "be", "Darkstori", "Feb 2026", "below", 1.15),
        (650, AI_Y, "ai", "Quorum", "Mar 2026", "above", 1.35),
        (780, AI_Y, "ai", "Cenlub intern", "May 2026", "above", 1.5),
        (940, AI_Y, "ai", "FlyRank intern", "Jun 2026", "above", 1.65),
        (1070, MAIN_Y, "main", "GDG Lead", "Oct 2026", "above", 1.85),
    ]
    for x, y, br, label, date, pos, d in commits:
        col, fill = t[br], t[br + "_t"]
        g.append(commit(x, y, col, t["bg"], d))
        ly = y - 46 if pos == "above" else y + 46
        g.append(tag(x - 8, ly, label, date, fill, col, t["ink"], t["muted"], t["bg"], d + 0.15))
    g.append(commit(1140, MAIN_Y, t["main"], t["bg"], 2.05, head=True))
    g.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="2.2s" dur="0.4s" fill="freeze"/>'
             f'<rect x="1086" y="{MAIN_Y + 22}" width="92" height="26" rx="13" fill="{t["main"]}"/>'
             f'<text x="1132" y="{MAIN_Y + 40}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["bg"]}" text-anchor="middle">HEAD</text></g>')
    p.append("\n".join(g))
    p.append(f'''
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{t["line"]}" stroke-width="2"/>
</svg>
''')
    (OUT / f"header-{name}.svg").write_text("".join(p), encoding="utf-8")


for name, theme in THEMES.items():
    build(name, theme)
print("ok")


