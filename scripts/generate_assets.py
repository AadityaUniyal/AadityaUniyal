"""Generate project-card and timeline SVGs for the GitHub profile README."""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
(OUT / "cards").mkdir(parents=True, exist_ok=True)

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace"


def text_w(s, size, mono=False):
    # rough width estimate, good enough for pill sizing
    return len(s) * size * (0.61 if mono else 0.56)


CARDS = [
    dict(
        file="quorum.svg", accent="#58a6ff", accent2="#a371f7",
        label="01 · FLAGSHIP · DOCUMENT AI", title="Quorum", live=True,
        tagline=["Distributed document intelligence: upload PDFs,",
                 "audit AI extractions, and ask questions with RAG."],
        bullets=["Async OCR + extraction on RabbitMQ workers",
                 "Multi-agent consensus audit; weak results go to humans",
                 "Semantic search on ChromaDB, answers streamed via SSE"],
        chips=["FastAPI", "Next.js", "RabbitMQ", "PostgreSQL", "ChromaDB", "Redis"],
    ),
    dict(
        file="mini-aws.svg", accent="#f0883e", accent2="#f778ba",
        label="02 · CLOUD PLATFORM · TEAM BUILD", title="Mini-AWS", live=False,
        tagline=["A self-hosted AWS built from scratch: compute,",
                 "storage, networking, databases and serverless."],
        bullets=["Owned the IAM and Lambda modules",
                 "Functions run in isolated Docker containers on S3 events",
                 "Failed instances auto-recover; CI on GitHub Actions"],
        chips=["Java", "Spring Boot", "Docker", "GitHub Actions"],
    ),
    dict(
        file="darkstori.svg", accent="#3fb950", accent2="#58a6ff",
        label="03 · GEOSPATIAL ML", title="Darkstori", live=True,
        tagline=["Ranks where delivery companies should open their",
                 "next dark store, from demand and competitor data."],
        bullets=["Benchmarked XGBoost, Random Forest, Prophet",
                 "85%+ forecast accuracy on 20+ features (test set)",
                 "Redis caching and background jobs for heavy queries"],
        chips=["Python", "FastAPI", "PostgreSQL", "Redis", "XGBoost"],
    ),
    dict(
        file="nexus.svg", accent="#a371f7", accent2="#f778ba",
        label="04 · LOGISTICS · REAL-TIME", title="Nexus", live=True,
        tagline=["Autonomous logistics and spatial-intelligence",
                 "platform with an AI copilot."],
        bullets=["Real-time 3D GIS for spatial intelligence",
                 "Deterministic what-if simulation engine",
                 "Voice copilot: Groq LLaMA 3.3 with Gemini failover"],
        chips=["TypeScript", "3D GIS", "Groq", "Gemini"],
    ),
]


def card(c):
    W, H = 600, 340
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">{escape(c["title"])}</title>
  <desc id="d">{escape(" ".join(c["tagline"]))} {escape(" ".join(b + "." for b in c["bullets"]))} Stack: {escape(", ".join(c["chips"]))}.</desc>
  <defs>
    <linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="{c["accent"]}"/><stop offset="1" stop-color="{c["accent2"]}"/></linearGradient>
    <radialGradient id="glow"><stop offset="0" stop-color="{c["accent"]}" stop-opacity="0.22"/><stop offset="1" stop-color="{c["accent"]}" stop-opacity="0"/></radialGradient>
    <clipPath id="clip"><rect width="{W}" height="{H}" rx="18"/></clipPath>
  </defs>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .in {{ opacity: 0; animation: in 0.7s ease-out forwards; }}
    .i2 {{ animation-delay: 0.12s; }} .i3 {{ animation-delay: 0.24s; }} .i4 {{ animation-delay: 0.36s; }} .i5 {{ animation-delay: 0.48s; }}
    @keyframes in {{ from {{ opacity: 0; transform: translateX(-8px); }} to {{ opacity: 1; transform: translateX(0); }} }}
    .live {{ animation: live 1.6s ease-in-out infinite; }}
    @keyframes live {{ 50% {{ opacity: 0.3; }} }}
  </style>
  <g clip-path="url(#clip)">
    <rect width="{W}" height="{H}" fill="#0d1117"/>
    <circle cx="{W - 40}" cy="30" r="220" fill="url(#glow)"/>
    <rect width="{W}" height="5" fill="url(#bar)"/>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="#30363d"/>
  <text class="mono in" x="32" y="46" font-size="12.5" letter-spacing="1.5" fill="{c["accent"]}">{escape(c["label"])}</text>
  <text class="sans in i2" x="30" y="92" font-size="36" font-weight="800" fill="#f0f6fc">{escape(c["title"])}</text>''']
    if c["live"]:
        out.append(f'''  <g class="sans">
    <rect x="{W - 104}" y="26" width="74" height="28" rx="14" fill="#0f2a17" stroke="#238636"/>
    <circle class="live" cx="{W - 86}" cy="40" r="4.5" fill="#3fb950"/>
    <text x="{W - 74}" y="45" font-size="13" font-weight="700" fill="#3fb950">LIVE</text>
  </g>''')
    y = 124
    for line in c["tagline"]:
        out.append(f'  <text class="sans in i3" x="32" y="{y}" font-size="17.5" fill="#8b949e">{escape(line)}</text>')
        y += 24
    y += 16
    for b in c["bullets"]:
        out.append(f'  <g class="in i4"><path d="M34 {y - 9} l5 5 l9 -10" fill="none" stroke="{c["accent"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text class="sans" x="58" y="{y}" font-size="16.5" fill="#c9d1d9">{escape(b)}</text></g>')
        y += 30
    x, cy = 32, H - 50
    chips = []
    for ch in c["chips"]:
        w = text_w(ch, 13, mono=True) + 22
        chips.append(f'<rect x="{x:.0f}" y="{cy}" width="{w:.0f}" height="28" rx="8" fill="#161b22" stroke="#30363d"/>'
                     f'<text x="{x + w / 2:.0f}" y="{cy + 19}" text-anchor="middle">{escape(ch)}</text>')
        x += w + 8
    out.append(f'  <g class="mono in i5" font-size="13" fill="#c9d1d9">' + "".join(chips) + "</g>")
    out.append("</svg>\n")
    (OUT / "cards" / c["file"]).write_text("\n".join(out), encoding="utf-8")
    if x > W - 24:
        print(f"WARNING: chips overflow on {c['file']} ({x:.0f}px)")
    for b in c["bullets"] + c["tagline"]:
        if 58 + text_w(b, 16.5) > W - 24:
            print(f"WARNING: long line on {c['file']}: {b!r} ~{58 + text_w(b, 16.5):.0f}px")


# ── Experience timeline (Gantt) ──────────────────────────────────────
MONTHS = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
X0, X1 = 360, 1170
MW = (X1 - X0) / len(MONTHS)
NOW = X0 + (8 + 3 / 31) * MW  # 3 Dec 2026


def mx(idx):
    return X0 + idx * MW


ROWS = [
    ("ENGINEERING", None),
    (("Cenlub Systems (ANSWRS)", "AI Engineering Intern"), (1, 5, False, "#58a6ff")),
    (("FlyRank AI", "Backend AI Intern"), (2, 5, False, "#a371f7")),
    ("COMMUNITY & LEADERSHIP", None),
    (("GDG on Campus GEU", "Organizer (Lead)"), (6, None, True, "#3fb950")),
    (("AWS Student Builder Group GEU", "Technical Associate"), (1, None, True, "#f0883e")),
    (("Google", "Student Ambassador"), (0, 7, False, "#d29922")),
    (("GirlScript Summer of Code", "Program Ambassador"), (0, 5, False, "#f778ba")),
]


def timeline():
    y = 70
    body = []
    delay = 0.0
    for left, bar in ROWS:
        if bar is None:
            y += 14
            body.append(f'<text class="mono" x="32" y="{y}" font-size="14" letter-spacing="1.8" fill="#8b949e">{escape(left)}</text>')
            y += 18
            continue
        org, role = left
        start, end, present, color = bar
        x_end = NOW if present else mx(end)
        x_start = mx(start)
        body.append(f'<text class="sans" x="32" y="{y + 21}" font-size="18" font-weight="600" fill="#e6edf3">{escape(org)}</text>')
        body.append(f'<rect class="bar" style="animation-delay:{delay:.2f}s" x="{x_start:.1f}" y="{y}" width="{x_end - x_start:.1f}" height="32" rx="16" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-opacity="0.8"/>')
        body.append(f'<text class="sans lbl" style="animation-delay:{delay + 0.5:.2f}s" x="{x_start + 14:.1f}" y="{y + 22}" font-size="15.5" font-weight="600" fill="{color}">{escape(role)}</text>')
        if present:
            body.append(f'<circle class="pulse" cx="{x_end:.1f}" cy="{y + 16}" r="6" fill="{color}"/>')
        y += 46
        delay += 0.12
    H = y + 18
    grid = []
    for i, m in enumerate(MONTHS):
        grid.append(f'<line x1="{mx(i):.1f}" y1="44" x2="{mx(i):.1f}" y2="{H - 16}" stroke="#ffffff" stroke-opacity="0.05"/>')
        grid.append(f'<text class="mono" x="{mx(i) + MW / 2:.1f}" y="36" font-size="15" text-anchor="middle" fill="#8b949e">{m}</text>')
    grid.append(f'<line x1="{NOW:.1f}" y1="44" x2="{NOW:.1f}" y2="{H - 16}" stroke="#58a6ff" stroke-opacity="0.6" stroke-dasharray="4 5"/>')
    grid.append(f'<text class="mono" x="{NOW:.1f}" y="{H - 2}" font-size="14" text-anchor="middle" fill="#58a6ff">now</text>')
    grid.append(f'<text class="mono" x="32" y="36" font-size="15" fill="#8b949e">2026</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H + 8}" viewBox="0 0 1200 {H + 8}" role="img" aria-labelledby="t d">
  <title id="t">Experience timeline, 2026</title>
  <desc id="d">Engineering: AI Engineering Intern at Cenlub Systems, May to Aug 2026; Backend AI Intern at FlyRank AI, Jun to Aug 2026. Community and leadership: GDG on Campus GEU Campus Organizer (Lead), Oct 2026 to present; AWS Student Builder Group GEU Technical Associate, May 2026 to present; Google Student Ambassador, Apr to Oct 2026; GirlScript Summer of Code Program Ambassador, Apr to Aug 2026.</desc>
  <style>
    .sans {{ font-family: {SANS}; }}
    .mono {{ font-family: {MONO}; }}
    .bar {{ transform-box: fill-box; transform-origin: left center; transform: scaleX(0); animation: grow 0.9s cubic-bezier(.2,.8,.2,1) forwards; }}
    @keyframes grow {{ to {{ transform: scaleX(1); }} }}
    .lbl {{ opacity: 0; animation: fade 0.5s ease-out forwards; }}
    @keyframes fade {{ to {{ opacity: 1; }} }}
    .pulse {{ animation: pulse 1.8s ease-in-out infinite; }}
    @keyframes pulse {{ 50% {{ opacity: 0.25; }} }}
  </style>
  <rect x="0.5" y="0.5" width="1199" height="{H + 7}" rx="18" fill="#0d1117" stroke="#30363d"/>
  {chr(10).join("  " + g for g in grid)}
  {chr(10).join("  " + b for b in body)}
</svg>
'''
    (OUT / "timeline.svg").write_text(svg, encoding="utf-8")


for c in CARDS:
    card(c)
timeline()
print("ok")



