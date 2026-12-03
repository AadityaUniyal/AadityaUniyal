"""Generate the animated SVGs used by the GitHub profile README.

Usage:  python scripts/generate_assets.py assets

Everything is self-contained SVG (CSS + SMIL animation, no scripts, no web
fonts), so GitHub renders it safely through its image proxy.
"""
import math
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "assets")
OUT.mkdir(parents=True, exist_ok=True)

SANS = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', Consolas, 'Courier New', monospace"
BLUE, VIOLET, SKY, LILAC = "#58a6ff", "#a371f7", "#79c0ff", "#d2a8ff"
INK, PANEL, LINE, TEXT, MUTED = "#070b14", "#0d1117", "#30363d", "#f0f6fc", "#8b949e"


def w_est(s, size, mono=False):
    return len(s) * size * (0.62 if mono else 0.56)


# ════════════════════════════════════════════════════════════════════
#  HERO
# ════════════════════════════════════════════════════════════════════
def hero():
    W, H = 1200, 470
    rnd = random.Random(7)
    p = []
    a = p.append

    a(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Aaditya Uniyal — AI Engineer</title>
<desc id="d">Aaditya Uniyal, AI Engineer working on agentic AI, distributed backends and cloud. Lead of GDG on Campus GEU. Skills: LLM agents, RAG, vector databases, FastAPI, RabbitMQ, Spring Boot, Docker, Python, Java, PostgreSQL, Redis, AWS, Azure, Google Cloud.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#05080f"/><stop offset="1" stop-color="#0c1424"/></linearGradient>
  <radialGradient id="auroraA"><stop offset="0" stop-color="#1f6feb" stop-opacity="0.55"/><stop offset="1" stop-color="#1f6feb" stop-opacity="0"/></radialGradient>
  <radialGradient id="auroraB"><stop offset="0" stop-color="#8957e5" stop-opacity="0.5"/><stop offset="1" stop-color="#8957e5" stop-opacity="0"/></radialGradient>
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
  <linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="-700" y1="0" x2="0" y2="0">
    <stop offset="0" stop-color="{SKY}"/><stop offset="0.44" stop-color="{SKY}"/>
    <stop offset="0.5" stop-color="#ffffff"/>
    <stop offset="0.56" stop-color="{LILAC}"/><stop offset="1" stop-color="{LILAC}"/>
    <animate attributeName="x1" values="-700;-700;640" keyTimes="0;0.35;1" dur="5s" begin="2.6s" repeatCount="indefinite"/>
    <animate attributeName="x2" values="0;0;1340" keyTimes="0;0.35;1" dur="5s" begin="2.6s" repeatCount="indefinite"/>
  </linearGradient>
  <radialGradient id="core"><stop offset="0" stop-color="#ffffff"/><stop offset="0.35" stop-color="{SKY}"/><stop offset="1" stop-color="#1f3a8a"/></radialGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="softglow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
  <linearGradient id="fadeEdges" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.08" stop-color="#fff"/><stop offset="0.92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="tickerMask"><rect x="0" y="{H - 62}" width="{W}" height="62" fill="url(#fadeEdges)"/></mask>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="26"/></clipPath>
  <clipPath id="roleReveal"><rect x="60" y="225" width="0" height="50"><animate attributeName="width" from="0" to="640" begin="2.1s" dur="1.3s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1"/></rect></clipPath>
</defs>
<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <circle cx="980" cy="120" r="330" fill="url(#auroraA)"><animateTransform attributeName="transform" type="translate" values="0 0;-90 50;0 0" dur="16s" repeatCount="indefinite"/></circle>
  <circle cx="380" cy="470" r="320" fill="url(#auroraB)"><animateTransform attributeName="transform" type="translate" values="0 0;110 -40;0 0" dur="19s" repeatCount="indefinite"/></circle>''')

    # starfield
    for _ in range(80):
        x, y = rnd.uniform(10, W - 10), rnd.uniform(10, H - 80)
        r = rnd.choice([0.6, 0.8, 1.0, 1.3, 1.6])
        d = rnd.uniform(2.5, 6.5)
        b = rnd.uniform(0, 5)
        a(f'  <circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="0.15"><animate attributeName="opacity" values="0.1;0.85;0.1" dur="{d:.1f}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

    # ── constellation (right) ──
    cx, cy = 925, 205
    nodes = [
        (760, 92, "LLM Agents"), (925, 46, "RAG"), (1090, 92, "FastAPI"),
        (1118, 218, "RabbitMQ"), (1060, 338, "Vector DB"), (790, 338, "Spring Boot"),
        (735, 218, "Docker"),
    ]
    a('  <g fill="none">')
    paths = []
    for i, (nx, ny, _) in enumerate(nodes):
        mx, my = (cx + nx) / 2, (cy + ny) / 2
        dx, dy = nx - cx, ny - cy
        L = math.hypot(dx, dy)
        qx, qy = mx - dy / L * 28, my + dx / L * 28
        d = f"M{cx},{cy} Q{qx:.1f},{qy:.1f} {nx},{ny}"
        paths.append(d)
        a(f'    <path id="p{i}" d="{d}" stroke="url(#edge)" stroke-opacity="0.55" stroke-width="1.6" stroke-dasharray="320" stroke-dashoffset="320">'
          f'<animate attributeName="stroke-dashoffset" from="320" to="0" begin="{2.3 + i * 0.12:.2f}s" dur="0.9s" fill="freeze"/></path>')
    a('  </g>')

    # packets travelling along edges
    for i in range(len(nodes)):
        for k, rev in enumerate((False, True)):
            dur = 2.2 + (i % 3) * 0.5 + k * 0.4
            begin = 3.4 + i * 0.25 + k * 1.1
            col = SKY if not rev else LILAC
            kp = ' keyPoints="1;0" keyTimes="0;1" calcMode="linear"' if rev else ""
            a(f'  <circle r="3.6" fill="{col}" filter="url(#glow)" opacity="0"><set attributeName="opacity" to="1" begin="{begin:.2f}s"/>'
              f'<animateMotion dur="{dur:.1f}s" begin="{begin:.2f}s" repeatCount="indefinite"{kp}><mpath xlink:href="#p{i}"/></animateMotion></circle>')

    # core + rings
    a(f'''  <g>
    <circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{SKY}" stroke-opacity="0.7"><animate attributeName="r" values="40;125" dur="3.2s" begin="2.8s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.7;0" dur="3.2s" begin="2.8s" repeatCount="indefinite"/></circle>
    <circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="url(#edge)" stroke-width="2" stroke-dasharray="14 10" opacity="0.9"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/></circle>
    <circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{LILAC}" stroke-width="1.4" stroke-dasharray="2 9" stroke-linecap="round" opacity="0.8"><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="26s" repeatCount="indefinite"/></circle>
    <circle cx="{cx}" cy="{cy}" r="40" fill="url(#core)" filter="url(#glow)"><animate attributeName="r" values="0;44;40" keyTimes="0;0.7;1" dur="0.9s" begin="1.9s" fill="freeze"/></circle>
    <text class="sans" x="{cx}" y="{cy + 9}" font-size="26" font-weight="800" fill="#0b1530" text-anchor="middle" opacity="0">AU<animate attributeName="opacity" from="0" to="1" begin="2.5s" dur="0.4s" fill="freeze"/></text>
  </g>''')

    # node pills
    for i, (nx, ny, label) in enumerate(nodes):
        w = w_est(label, 16, mono=True) + 30
        b = 2.6 + i * 0.12
        a(f'''  <g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{b:.2f}s" dur="0.5s" fill="freeze"/>
    <rect x="{nx - w / 2:.1f}" y="{ny - 19}" width="{w:.1f}" height="38" rx="19" fill="{PANEL}" stroke="url(#edge)" stroke-width="1.6"/>
    <circle cx="{nx - w / 2 + 16:.1f}" cy="{ny}" r="4" fill="{SKY if i % 2 == 0 else LILAC}"><animate attributeName="opacity" values="1;0.3;1" dur="{1.6 + i * 0.2:.1f}s" repeatCount="indefinite"/></circle>
    <text class="mono" x="{nx + 6:.1f}" y="{ny + 5.5}" font-size="16" fill="{TEXT}" text-anchor="middle">{escape(label)}</text>
  </g>''')

    # ── identity (left) ──
    a(f'''  <text class="mono" x="64" y="120" font-size="19" fill="{SKY}" opacity="0">hello, world — I'm<animate attributeName="opacity" from="0" to="1" begin="0.2s" dur="0.6s" fill="freeze"/></text>
  <text class="sans" x="60" y="196" font-size="78" font-weight="800" fill="{BLUE}" opacity="0.6" filter="url(#softglow)" letter-spacing="-1.5">Aaditya Uniyal<animate attributeName="opacity" values="0;0;0.55;0.25;0.55" keyTimes="0;0.3;0.5;0.75;1" dur="6s" begin="1.6s" repeatCount="indefinite"/></text>
  <text class="sans" x="60" y="196" font-size="78" font-weight="800" fill="none" stroke="url(#edge)" stroke-width="1.6" stroke-dasharray="900" stroke-dashoffset="900" letter-spacing="-1.5">Aaditya Uniyal<animate attributeName="stroke-dashoffset" from="900" to="0" begin="0.3s" dur="2s" fill="freeze" calcMode="spline" keySplines="0.4 0 0.2 1" keyTimes="0;1"/></text>
  <text class="sans" x="60" y="196" font-size="78" font-weight="800" fill="url(#shine)" opacity="0" letter-spacing="-1.5">Aaditya Uniyal<animate attributeName="opacity" from="0" to="1" begin="1.6s" dur="0.9s" fill="freeze"/></text>
  <g clip-path="url(#roleReveal)">
    <text class="sans" x="64" y="256" font-size="25" fill="#c9d1d9" textLength="590" lengthAdjust="spacingAndGlyphs">AI Engineer  ·  Agentic AI  ·  Distributed Backends  ·  Cloud</text>
  </g>
  <rect x="662" y="234" width="3" height="28" fill="{SKY}" opacity="0"><set attributeName="opacity" to="1" begin="3.4s"/><animate attributeName="opacity" values="1;0;1" dur="1s" begin="3.4s" calcMode="discrete" repeatCount="indefinite"/></rect>''')

    # GDG lead pill with comet border
    px, py, pw, ph = 64, 292, 318, 46
    perim = 2 * (pw + ph)
    a(f'''  <g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="3.1s" dur="0.6s" fill="freeze"/>
    <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="23" fill="{PANEL}" stroke="{LINE}"/>
    <rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="23" fill="none" stroke="url(#edge)" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="110 {perim - 110}" filter="url(#glow)"><animate attributeName="stroke-dashoffset" from="0" to="-{perim}" dur="3.2s" repeatCount="indefinite"/></rect>
    <circle cx="{px + 24}" cy="{py + 17}" r="5" fill="#4285F4"/><circle cx="{px + 36}" cy="{py + 17}" r="5" fill="#EA4335"/>
    <circle cx="{px + 24}" cy="{py + 29}" r="5" fill="#FBBC05"/><circle cx="{px + 36}" cy="{py + 29}" r="5" fill="#34A853"/>
    <text class="sans" x="{px + 54}" y="{py + 30}" font-size="18" fill="{TEXT}"><tspan font-weight="700">Lead</tspan><tspan fill="{MUTED}">  ·  </tspan>GDG on Campus GEU</text>
  </g>''')

    # ── bottom ticker ──
    items = ["Python", "Java", "TypeScript", "FastAPI", "Spring Boot", "Next.js", "RabbitMQ",
             "PostgreSQL", "Redis", "ChromaDB", "Docker", "GitHub Actions", "AWS", "Azure", "Google Cloud", "LLM Agents", "RAG"]
    sep = "   ◆   "
    line = sep.join(items) + sep
    TL = round(w_est(line, 18, mono=True))
    a(f'''  <rect x="0" y="{H - 62}" width="{W}" height="62" fill="#05080f" fill-opacity="0.75"/>
  <rect x="0" y="{H - 62}" width="{W}" height="1.5" fill="url(#edge)" opacity="0.7"/>
  <g mask="url(#tickerMask)" opacity="0"><animate attributeName="opacity" from="0" to="1" begin="3.4s" dur="0.8s" fill="freeze"/>
    <g><animateTransform attributeName="transform" type="translate" from="0 0" to="-{TL} 0" dur="38s" repeatCount="indefinite"/>
      <text class="mono" x="0" y="{H - 24}" font-size="18" fill="{MUTED}" textLength="{TL}" lengthAdjust="spacing" xml:space="preserve">{escape(line)}</text>
      <text class="mono" x="{TL}" y="{H - 24}" font-size="18" fill="{MUTED}" textLength="{TL}" lengthAdjust="spacing" xml:space="preserve">{escape(line)}</text>
    </g>
  </g>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="26" fill="none" stroke="url(#edge)" stroke-opacity="0.45" stroke-width="1.5"/>
</svg>
''')
    (OUT / "hero.svg").write_text("\n".join(p), encoding="utf-8")


# ════════════════════════════════════════════════════════════════════
#  WHAT I BUILD — three animated pillars
# ════════════════════════════════════════════════════════════════════
PILLARS = [
    dict(title="Agentic AI & RAG",
         lines=["Multi-agent LLM pipelines,", "auditor agents, RAG and", "vector search."],
         proof="−70% manual work @ Cenlub"),
    dict(title="Event-driven backends",
         lines=["FastAPI & Spring Boot", "services, async queues,", "caching and live streaming."],
         proof="Quorum · RabbitMQ + SSE"),
    dict(title="Cloud & DevOps",
         lines=["Docker isolation, CI/CD", "pipelines, IAM, serverless —", "AWS · Azure · GCP · OCI."],
         proof="Mini-AWS · IAM + Lambda"),
]


def pillar_art(i, ox):
    """Return the animated illustration for pillar i, panel origin x=ox."""
    s = []
    if i == 0:  # agents passing messages + auditor
        A, B, C = (ox + 110, 72), (ox + 270, 72), (ox + 190, 150)
        tri = f"M{A[0]},{A[1]} L{B[0]},{B[1]} L{C[0]},{C[1]} Z"
        s.append(f'<path id="tri" d="{tri}" fill="none" stroke="url(#edge)" stroke-opacity="0.45" stroke-width="1.6" stroke-dasharray="5 6"/>')
        for k, (dur, beg, col) in enumerate([(3.0, 0, SKY), (3.0, 1.0, LILAC), (3.0, 2.0, "#ffffff")]):
            s.append(f'<circle r="4.5" fill="{col}" filter="url(#glow)"><animateMotion dur="{dur}s" begin="{beg}s" repeatCount="indefinite"><mpath xlink:href="#tri"/></animateMotion></circle>')
        for (x, y, lab, col) in [(A[0], A[1], "agent", BLUE), (B[0], B[1], "agent", VIOLET)]:
            s.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{PANEL}" stroke="{col}" stroke-width="2"/>'
                     f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{col}"><animate attributeName="r" values="22;38" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values="0.8;0" dur="2.4s" repeatCount="indefinite"/></circle>'
                     f'<text class="mono" x="{x}" y="{y + 5}" font-size="13" fill="{TEXT}" text-anchor="middle">{lab}</text>')
        x, y = C
        s.append(f'<circle cx="{x}" cy="{y}" r="24" fill="{PANEL}" stroke="url(#edge)" stroke-width="2.4"/>'
                 f'<path d="M{x - 10},{y} l7,7 l13,-14" fill="none" stroke="#ffffff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="32" stroke-dashoffset="32">'
                 f'<animate attributeName="stroke-dashoffset" values="32;0;0;32" keyTimes="0;0.25;0.8;1" dur="3s" repeatCount="indefinite"/></path>'
                 f'<text class="mono" x="{x}" y="{y + 44}" font-size="13" fill="{MUTED}" text-anchor="middle">auditor</text>')
    elif i == 1:  # queue → workers
        y = 100
        s.append(f'<rect x="{ox + 40}" y="{y - 26}" width="230" height="52" rx="26" fill="none" stroke="url(#edge)" stroke-opacity="0.6" stroke-width="1.6"/>')
        s.append(f'<text class="mono" x="{ox + 155}" y="{y - 38}" font-size="13" fill="{MUTED}" text-anchor="middle">queue</text>')
        s.append(f'<path id="lane" d="M{ox + 50},{y} L{ox + 300},{y}" fill="none"/>')
        for k in range(5):
            col = SKY if k % 2 == 0 else LILAC
            s.append(f'<rect x="-11" y="-11" width="22" height="22" rx="5" fill="{col}" fill-opacity="0.9" filter="url(#glow)">'
                     f'<animateMotion dur="3.2s" begin="{k * 0.64:.2f}s" repeatCount="indefinite"><mpath xlink:href="#lane"/></animateMotion>'
                     f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" dur="3.2s" begin="{k * 0.64:.2f}s" repeatCount="indefinite"/></rect>')
        for k, wy in enumerate((y - 34, y, y + 34)):
            s.append(f'<circle cx="{ox + 325}" cy="{wy}" r="12" fill="{PANEL}" stroke="{BLUE if k != 1 else VIOLET}" stroke-width="2">'
                     f'<animate attributeName="fill" values="{PANEL};#1f3a8a;{PANEL}" dur="1.9s" begin="{k * 0.63:.2f}s" repeatCount="indefinite"/></circle>')
        s.append(f'<text class="mono" x="{ox + 325}" y="{y + 70}" font-size="13" fill="{MUTED}" text-anchor="middle">workers</text>')
        s.append(f'<text class="mono" x="{ox + 40}" y="{y + 50}" font-size="13" fill="{MUTED}">API →</text>')
    else:  # cluster of containers lighting up + deploy bar
        cols, rows, cw, ch, gap = 4, 2, 58, 40, 12
        gx = ox + (380 - (cols * cw + (cols - 1) * gap)) / 2
        for r in range(rows):
            for c in range(cols):
                x, y = gx + c * (cw + gap), 46 + r * (ch + gap)
                d = (r * cols + c) * 0.22
                s.append(f'<rect x="{x:.0f}" y="{y}" width="{cw}" height="{ch}" rx="8" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5">'
                         f'<animate attributeName="stroke" values="{LINE};{SKY if (r + c) % 2 == 0 else LILAC};{LINE}" dur="2.6s" begin="{d:.2f}s" repeatCount="indefinite"/></rect>'
                         f'<rect x="{x + 10:.0f}" y="{y + 12}" width="{cw - 20}" height="5" rx="2.5" fill="{MUTED}" opacity="0.5"/>'
                         f'<rect x="{x + 10:.0f}" y="{y + 23}" width="{(cw - 20) * 0.6:.0f}" height="5" rx="2.5" fill="{MUTED}" opacity="0.3"/>')
        bx, by, bw = gx, 160, cols * cw + (cols - 1) * gap
        s.append(f'<rect x="{bx:.0f}" y="{by}" width="{bw}" height="8" rx="4" fill="{LINE}"/>'
                 f'<rect x="{bx:.0f}" y="{by}" width="0" height="8" rx="4" fill="url(#edge)"><animate attributeName="width" values="0;{bw};{bw}" keyTimes="0;0.8;1" dur="3s" repeatCount="indefinite"/></rect>'
                 f'<text class="mono" x="{bx:.0f}" y="{by - 8}" font-size="13" fill="{MUTED}">deploy</text>')
    return "\n    ".join(s)


def pillars():
    W, H, PW, GAP = 1200, 420, 380, 30
    p = [f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">What I build</title>
<desc id="d">Agentic AI and RAG: multi-agent LLM pipelines, auditor agents, RAG and vector search; cut manual work by 70% at Cenlub. Event-driven backends: FastAPI and Spring Boot services, async queues, caching and live streaming; Quorum. Cloud and DevOps: Docker isolation, CI/CD pipelines, IAM, serverless on AWS, Azure, GCP and OCI; Mini-AWS.</desc>
<defs>
  <linearGradient id="edge" x1="0" x2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <radialGradient id="halo"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.16"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
</defs>
<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
</style>''']
    for i, pl in enumerate(PILLARS):
        ox = i * (PW + GAP)
        p.append(f'''<g>
  <rect x="{ox + 1}" y="1" width="{PW - 2}" height="{H - 2}" rx="22" fill="#0a0e16" stroke="{LINE}"/>
  <circle cx="{ox + PW / 2}" cy="100" r="170" fill="url(#halo)"/>
  <rect x="{ox + 1}" y="1" width="{PW - 2}" height="{H - 2}" rx="22" fill="none" stroke="url(#edge)" stroke-width="1.6" stroke-dasharray="120 {2 * (PW + H)}" opacity="0.9">
    <animate attributeName="stroke-dashoffset" from="0" to="-{2 * (PW + H)}" dur="6s" begin="{i * 2}s" repeatCount="indefinite"/></rect>
  <g>
    {pillar_art(i, ox)}
  </g>
  <text class="mono" x="{ox + 30}" y="232" font-size="15" fill="{SKY}" letter-spacing="2">0{i + 1}</text>
  <text class="sans" x="{ox + 30}" y="268" font-size="27" font-weight="800" fill="{TEXT}">{escape(pl["title"])}</text>''')
        for k, ln in enumerate(pl["lines"]):
            p.append(f'  <text class="sans" x="{ox + 30}" y="{304 + k * 27}" font-size="19.5" fill="{MUTED}">{escape(ln)}</text>')
        p.append(f'  <text class="mono" x="{ox + 30}" y="{H - 24}" font-size="15.5" fill="{LILAC}">▸ {escape(pl["proof"])}</text>\n</g>')
        for ln in pl["lines"] + [pl["title"]]:
            size = 27 if ln == pl["title"] else 19.5
            if 30 + w_est(ln, size) > PW - 16:
                print(f"WARNING: long line in pillar {i}: {ln!r} ~{30 + w_est(ln, size):.0f}px")
    p.append("</svg>\n")
    (OUT / "what-i-build.svg").write_text("\n".join(p), encoding="utf-8")


hero()
pillars()
print("ok")


