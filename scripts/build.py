"""Build every static section image (light + dark).  python scripts/build.py

Live numbers (contributions, streaks, repos) come from scripts/stats.py instead.
"""
from theme import MONO, SANS, THEMES, card, close_svg, esc, icon, mono_tile, open_svg, pill, pop, prompt, w_est, write



# ───────────────────────────── links (tag-shaped chips) ─────────────────────────────
LINKS = [("portfolio", "ai"), ("linkedin", "main"), ("email", "be")]


def link_chip(name, key, t):
    w, h = 236, 64
    col, fill = t[key], t[key + "_t"]
    d = f"M10,{h / 2} L32,8 H{w - 14} q6,0 6,6 V{h - 14} q0,6 -6,6 H32 Z"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{name}">'
            f'<path d="{d}" transform="translate(4,4)" fill="{t["shadow"]}" opacity="0.9"/>'
            f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle cx="34" cy="{h / 2}" r="5" fill="{t["bg"]}" stroke="{col}" stroke-width="2"/>'
            f'<text x="54" y="{h / 2 + 7}" font-family="{MONO}" font-size="20" font-weight="700" fill="{t["ink"]}">{name}'
            f'<tspan fill="{col}"> ↗</tspan></text></svg>')


# ───────────────────────────── impact: git diff --stat ─────────────────────────────
IMPACT = [
    ("cenlub/rfq-agents", "−70%", "manual RFQ work", "multi-agent LLM pipeline", "ai", 7),
    ("cenlub/auditor-agent", "−40%", "manual verification", "agent checks specs first", "ai", 4),
    ("hackathon/goldman-sachs", "Top 19%", "of 15,593 participants", "Engineering Hackathon", "main", 8),
    ("leetcode/solutions", "600+", "problems solved", "data structures + algos", "be", 10),
]


def impact(t):
    W, H = 1200, 320
    p = [open_svg(W, H, t, "Impact in numbers",
                  "Cenlub Systems: multi-agent LLM pipeline cut manual RFQ processing by 70%; auditor agent cut manual "
                  "verification by 40%. Top 19% of 15,593 at the Goldman Sachs Engineering Hackathon. 600+ LeetCode problems solved.")]
    p.append(prompt(48, 58, "git diff --stat", "what changed when I shipped", t))
    for i, (path, big, label, sub, key, n) in enumerate(IMPACT):
        x, y, w, h = 48 + i * 282, 88, 258, 196
        d = 0.2 + i * 0.18
        p.append("<g><g>")  # static: the numbers must be readable the moment the image loads
        p.append(card(x, y, w, h, t))
        p.append(f'<text x="{x + 20}" y="{y + 32}" font-family="{MONO}" font-size="15" fill="{t["muted"]}">{esc(path)}</text>')
        p.append(f'<text x="{x + 18}" y="{y + 90}" font-family="{SANS}" font-size="50" font-weight="800" fill="{t[key]}" letter-spacing="-1">{esc(big)}</text>')
        p.append(f'<text x="{x + 20}" y="{y + 120}" font-family="{SANS}" font-size="18" font-weight="700" fill="{t["ink"]}">{esc(label)}</text>')
        p.append(f'<text x="{x + 20}" y="{y + 144}" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{esc(sub)}</text>')
        for k in range(10):
            sx = x + 20 + k * 21
            if k < n:
                p.append(f'<rect x="{sx}" y="{y + 162}" width="16" height="16" rx="4" fill="{t[key]}" opacity="0.15">'
                         f'<animate attributeName="opacity" from="0.15" to="1" begin="{d + 0.5 + k * 0.08:.2f}s" dur="0.2s" fill="freeze"/></rect>')
            else:
                p.append(f'<rect x="{sx}" y="{y + 162}" width="16" height="16" rx="4" fill="{t["grid"]}"/>')
        p.append('</g></g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── how my stack fits together ─────────────────────────────
def node(x, y, w, h, label, key, items, t, name, delay, isz=48):
    """A system box: tag-style label on its top edge, logos spread across it, names underneath."""
    col = t[key]
    out = [pop(delay, dy=10), card(x, y, w, h, t)]
    lw = w_est(label, 15, mono=True) + 24
    out.append(f'<rect x="{x + 16}" y="{y - 15}" width="{lw:.0f}" height="30" rx="15" fill="{t[key + "_t"]}" stroke="{col}" stroke-width="2.5"/>'
               f'<text x="{x + 16 + lw / 2:.0f}" y="{y + 5}" font-family="{MONO}" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{esc(label)}</text>')
    slot = w / len(items)
    for i, (ic, nm) in enumerate(items):
        cx = x + slot * (i + 0.5)
        iy = y + 26
        if ic.startswith("#"):
            out.append(mono_tile(ic[1:], cx - isz / 2, iy, isz, t[key + "_t"], col, t["edge"]))
        else:
            out.append(icon(ic, name, cx - isz / 2, iy, isz))
        out.append(f'<text x="{cx:.0f}" y="{y + h - 16}" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nm)}</text>')
    out.append('</g></g>')
    return "".join(out)


def flow(d, col, t, width=3.5, speed=0.9, reverse=False):
    """A connector whose dashes keep moving along it."""
    a, b = (0, 24) if reverse else (24, 0)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="10 8">'
            f'<animate attributeName="stroke-dashoffset" from="{a}" to="{b}" dur="{speed}s" repeatCount="indefinite"/></path>')


def architecture(name, t):
    W, H = 1200, 660
    p = [open_svg(W, H, t, "How my stack fits together",
                  "The systems I build, end to end. A user hits a Next.js and React frontend; requests go to FastAPI or "
                  "Spring Boot APIs; slow work is queued on RabbitMQ; workers run LLM agents, RAG, LightGBM and OpenCV; "
                  "results stream back over SSE. Data lives in PostgreSQL, Redis and ChromaDB. Written in Python, Java, "
                  "TypeScript and C++. Shipped with git push, GitHub Actions CI, Docker, and deployed to Azure, Google Cloud, "
                  "Vercel and Render.")]
    p.append(prompt(48, 58, "git show main:architecture", "how my stack fits together", t))

    ROW = 190
    # traffic first, so the boxes sit on top of it and requests look like they pass through
    p.append(flow(f"M118,{ROW} H1150", t["muted"], t))
    for k, col in enumerate((t["main"], t["ai"], t["be"])):
        b = 0.8 + k * 1.3
        p.append(f'<circle r="7" fill="{col}" stroke="{t["edge"]}" stroke-width="2" opacity="0"><set attributeName="opacity" to="1" begin="{b}s"/>'
                 f'<animateMotion path="M118,{ROW} H1150" dur="3.9s" begin="{b}s" repeatCount="indefinite"/></circle>')
    # results stream back over SSE
    p.append(flow("M995,262 V300 H250 V262", t["be"], t, width=3, reverse=False))
    p.append(f'<rect x="490" y="287" width="270" height="26" rx="13" fill="{t["bg"]}"/>'
             f'<text x="625" y="306" font-family="{MONO}" font-size="15" fill="{t["be"]}" text-anchor="middle">← results stream back · SSE</text>')
    # reads and writes
    p.append(flow("M520,262 V352", t["yl"], t, width=3))
    p.append(flow("M1080,262 V352", t["yl"], t, width=3))

    # you
    p.append(pop(0.2, dy=10))
    p.append(f'<rect x="44" y="156" width="70" height="56" rx="8" fill="{t["card"]}" stroke="{t["edge"]}" stroke-width="2.5"/>'
             f'<path d="M44,172 H114" stroke="{t["edge"]}" stroke-width="2"/>'
             f'<circle cx="54" cy="164" r="2.5" fill="{t["ai"]}"/><circle cx="62" cy="164" r="2.5" fill="{t["yl"]}"/><circle cx="70" cy="164" r="2.5" fill="{t["be"]}"/>'
             f'<path d="M66,186 l8,16 l3,-6 l6,-2 Z" fill="{t["ink"]}"/>'
             f'<text x="79" y="238" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["muted"]}" text-anchor="middle">user</text></g></g>')

    p.append(node(150, 122, 200, 140, "frontend", "pk", [("nextjs", "Next.js"), ("react", "React")], t, name, 0.35))
    p.append(node(390, 122, 230, 140, "api", "be", [("fastapi", "FastAPI"), ("spring", "Spring Boot")], t, name, 0.5))
    p.append(node(660, 122, 130, 140, "queue", "pu", [("rabbitmq", "RabbitMQ")], t, name, 0.65))
    p.append(node(830, 122, 330, 140, "ai workers", "ai",
                  [("#LLM", "agents"), ("#RAG", "RAG"), ("#GBM", "LightGBM"), ("opencv", "OpenCV")], t, name, 0.8))
    p.append(node(40, 352, 310, 130, "written in", "main",
                  [("python", "Python"), ("java", "Java"), ("ts", "TS"), ("cpp", "C++")], t, name, 0.95, isz=44))
    p.append(node(390, 352, 770, 130, "data", "yl",
                  [("postgres", "PostgreSQL"), ("redis", "Redis · cache"), ("#Ch", "ChromaDB · vectors")], t, name, 1.1, isz=44))

    # ship it: a CI/CD line drawn like a branch, with a commit riding along it
    Y = 572
    p.append(f'<path d="M60,{Y} H1150" stroke="{t["main"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1090" stroke-dashoffset="1090">'
             f'<animate attributeName="stroke-dashoffset" from="1090" to="0" begin="1.2s" dur="1.2s" fill="freeze"/></path>')
    lw = w_est("ship", 15, mono=True) + 24
    p.append(f'<rect x="44" y="{Y - 15}" width="{lw:.0f}" height="30" rx="15" fill="{t["main_t"]}" stroke="{t["main"]}" stroke-width="2.5"/>'
             f'<text x="{44 + lw / 2:.0f}" y="{Y + 5}" font-family="{MONO}" font-size="15" font-weight="700" fill="{t["main"]}" text-anchor="middle">ship</text>')
    # the commit travels behind the step icons, showing between them
    p.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="2.6s"/>'
             f'<circle r="9" fill="{t["bg"]}" stroke="{t["ai"]}" stroke-width="4"/>'
             f'<animateMotion path="M140,{Y} H1150" dur="5s" begin="2.6s" repeatCount="indefinite"/></g>')
    steps = [("#git", "git push"), ("githubactions", "CI tests"), ("docker", "container"),
             ("azure", "Azure"), ("gcp", "Google Cloud"), ("#▲", "Vercel"), ("#R", "Render")]
    for i, (ic, nm) in enumerate(steps):
        cx = 220 + i * 150
        p.append(pop(1.4 + i * 0.12, dy=8))
        p.append(f'<rect x="{cx - 22 + 4}" y="{Y - 22 + 4}" width="44" height="44" rx="10" fill="{t["shadow"]}" opacity="0.85"/>')
        if ic.startswith("#"):
            p.append(mono_tile(ic[1:], cx - 22, Y - 22, 44, t["main_t"], t["main"], t["edge"]))
        else:
            p.append(icon(ic, name, cx - 22, Y - 22, 44))
            p.append(f'<rect x="{cx - 22}" y="{Y - 22}" width="44" height="44" rx="10" fill="none" stroke="{t["edge"]}" stroke-width="2"/>')
        p.append(f'<text x="{cx}" y="{Y + 48}" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(nm)}</text>')
        p.append('</g></g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── other projects ─────────────────────────────
# Every number here comes from the project's own README, measured on held-out or real data.
PROJECTS = [
    dict(key="quorum", branch="ai/quorum", col="ai", title="Quorum",
         line="Invoice verification that refuses to guess.",
         big="−45%", small="human field checks, held-out test", pills=["live demo"],
         icons=["nextjs", "fastapi", "postgres", "rabbitmq", "redis"]),
    dict(key="darkstori", branch="ml/darkstori", col="yl", title="Darkstori",
         line="Plans tonight's discounts on near-expiry dark-store stock.",
         big="−8.6%", small="forecast error vs baseline, real data", pills=["live demo"],
         icons=["python", "fastapi", "postgres", "redis", "react"]),
    dict(key="minicloud", branch="backend/minicloud", col="be", title="MiniCloud",
         line="A small AWS you run locally: IAM, EC2, S3 and Lambda.",
         big="282 tests", small="IAM policy checked on every call", pills=["CI on Actions"],
         icons=["java", "spring", "docker", "githubactions"]),
    dict(key="barrierlens", branch="a11y/barrierlens", col="pu", title="BarrierLens",
         line="Finds keyboard traps on real web pages, with proof.",
         big="1.00", small="precision, all 4 detectors (19 pages)", pills=["GitHub Action"],
         icons=["ts", "nextjs", "postgres", "docker", "githubactions"]),
    dict(key="smarty", branch="ai/smarty", col="pk", title="Smarty",
         line="Log Indian meals in Hinglish; a calorie coach adapts.",
         big="94% vs 76%", small="meal parser vs baseline (49 items)", pills=["live demo"],
         icons=["react", "ts", "fastapi", "postgres"]),
]


def project(pr, name, t, idx):
    W, H = 1200, 200
    col = t[pr["col"]]
    p = [open_svg(W, H, t, pr["title"], f'{pr["title"]}: {pr["line"]} {pr["big"]}, {pr["small"]}.')]
    # lane coming off main
    p.append(f'<path d="M60,0 V{H}" stroke="{t["main"]}" stroke-width="5" opacity="0.35"/>')
    p.append(f'<path d="M60,30 C60,{H / 2} 60,{H / 2} 92,{H / 2}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    p.append(f'<circle cx="92" cy="{H / 2}" r="11" fill="{t["bg"]}" stroke="{col}" stroke-width="4"/>')
    p.append(pop(0.15 + idx * 0.1, dy=10))
    p.append(f'<text x="124" y="46" font-family="{MONO}" font-size="16" font-weight="700" fill="{col}">{esc(pr["branch"])}</text>')
    x = 124 + w_est(pr["branch"], 16, mono=True) + 16
    for pl in pr["pills"]:
        live = pl == "live demo"
        s, w = pill(x, 28, ("● " if live else "") + pl, t["be_t"] if live else t[pr["col"] + "_t"],
                    t["be"] if live else t["ink"], size=13, stroke=t["be"] if live else None)
        p.append(s)
        x += w + 8
    p.append(f'<text x="122" y="94" font-family="{SANS}" font-size="36" font-weight="800" fill="{t["ink"]}" letter-spacing="-0.8">{esc(pr["title"])}</text>')
    p.append(f'<text x="124" y="126" font-family="{SANS}" font-size="19" fill="{t["muted"]}">{esc(pr["line"])}</text>')
    for i, ic in enumerate(pr["icons"]):
        p.append(icon(ic, name, 124 + i * 46, 142, 38))
    p.append(f'<text x="1150" y="104" font-family="{SANS}" font-size="40" font-weight="800" fill="{col}" text-anchor="end" letter-spacing="-1">{esc(pr["big"])}</text>')
    p.append(f'<text x="1150" y="134" font-family="{SANS}" font-size="17" fill="{t["muted"]}" text-anchor="end">{esc(pr["small"])}</text>')
    p.append(f'<text x="1150" y="176" font-family="{MONO}" font-size="15" fill="{t["muted"]}" text-anchor="end">open repo ↗</text>')
    p.append('</g></g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


def title_bar(cmd, comment, t, desc):
    W, H = 1200, 84
    return open_svg(W, H, t, cmd, desc) + prompt(48, 52, cmd, comment, t) + close_svg(W, H, t)


# ───────────────────────────── tech stack lanes ─────────────────────────────
LANES = [
    ("languages", "main", [("python", "Python", "Quorum · Darkstori"), ("java", "Java", "MiniCloud"),
                           ("cpp", "C++", "600+ LeetCode"), ("ts", "TypeScript", "BarrierLens · Smarty"), ("#SQL", "SQL", "every backend")]),
    ("ai & ml", "ai", [("#LLM", "LLM agents", "Cenlub · Quorum"), ("#RAG", "RAG", "Quorum"),
                       ("#GBM", "LightGBM", "Darkstori"), ("#AI", "Gemini · Groq", "Smarty"), ("opencv", "OpenCV", "CamerTrack")]),
    ("backend", "be", [("fastapi", "FastAPI", "Quorum · Darkstori"), ("spring", "Spring Boot", "MiniCloud"),
                       ("rabbitmq", "RabbitMQ", "Quorum"), ("flask", "Flask", "CamerTrack"), ("#SSE", "REST + SSE", "Quorum")]),
    ("data", "yl", [("postgres", "PostgreSQL", "Quorum + 3 more"), ("redis", "Redis", "Quorum · Darkstori"),
                    ("#Ch", "ChromaDB", "Quorum search")]),
    ("cloud & ops", "pu", [("docker", "Docker", "MiniCloud · Quorum"), ("githubactions", "GitHub Actions", "CI everywhere"),
                           ("azure", "Azure", "Nexus · certified"), ("gcp", "Google Cloud", "certified"), ("#▲", "Vercel + Render", "3 live demos")]),
    ("frontend", "pk", [("nextjs", "Next.js", "Quorum · BarrierLens"), ("react", "React", "Darkstori · Smarty"), ("#Lf", "Leaflet", "Nexus maps")]),
]


def stack(name, t):
    W = 1200
    top, gap = 140, 116
    H = top + gap * (len(LANES) - 1) + 100
    desc = "; ".join(f"{lane}: " + ", ".join(f"{n} ({u})" for _, n, u in items) for lane, _, items in LANES)
    p = [open_svg(W, H, t, "Tech I've shipped with", desc)]
    p.append(prompt(48, 58, "git log --stat", "tech I've shipped with, and where", t))
    last = top + gap * (len(LANES) - 1)
    p.append(f'<path d="M60,96 V{last}" stroke="{t["muted"]}" stroke-width="5" stroke-linecap="round" opacity="0.5"/>')
    for li, (lane, key, items) in enumerate(LANES):
        y = top + li * gap
        col, fill = t[key], t[key + "_t"]
        d0 = 0.2 + li * 0.15
        end = 350 + (len(items) - 1) * 185
        ln = end - 60 + 60
        p.append(f'<path d="M60,{y - 40} C60,{y} 60,{y} 100,{y} H{end}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" '
                 f'stroke-dasharray="{ln}" stroke-dashoffset="{ln}"><animate attributeName="stroke-dashoffset" from="{ln}" to="0" '
                 f'begin="{d0:.2f}s" dur="0.9s" fill="freeze"/></path>')
        tw = w_est(lane, 17, mono=True) + 30
        p.append(f'<rect x="96" y="{y - 19}" width="{tw:.0f}" height="38" rx="19" fill="{fill}" stroke="{col}" stroke-width="2.5"/>'
                 f'<text x="{96 + tw / 2:.0f}" y="{y + 6}" font-family="{MONO}" font-size="17" font-weight="700" fill="{col}" text-anchor="middle">{esc(lane)}</text>')
        for i, (ic, label, used) in enumerate(items):
            cx = 350 + i * 185
            sz = 54
            p.append(pop(d0 + 0.35 + i * 0.09, dy=8))
            p.append(f'<rect x="{cx - sz / 2 + 4}" y="{y - sz / 2 + 4}" width="{sz}" height="{sz}" rx="12" fill="{t["shadow"]}" opacity="0.85"/>')
            if ic.startswith("#"):
                p.append(mono_tile(ic[1:], cx - sz / 2, y - sz / 2, sz, fill, col, t["edge"]))
            else:
                p.append(icon(ic, name, cx - sz / 2, y - sz / 2, sz))
                p.append(f'<rect x="{cx - sz / 2}" y="{y - sz / 2}" width="{sz}" height="{sz}" rx="12" fill="none" stroke="{t["edge"]}" stroke-width="2"/>')
            p.append(f'<text x="{cx}" y="{y + 52}" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(label)}</text>')
            p.append(f'<text x="{cx}" y="{y + 73}" font-family="{SANS}" font-size="15.5" fill="{t["muted"]}" text-anchor="middle">{esc(used)}</text>')
            p.append('</g></g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── certifications (git tags) ─────────────────────────────
CERTS = [
    ("oracle", "cert/oracle-agentic-ai", "Agentic AI Foundations Associate", "Oracle · Aug 2026"),
    ("fabric", "cert/ms-dp-700", "Fabric Data Engineer Associate", "Microsoft · Aug 2026"),
    ("azure", "cert/ms-az-900", "Azure Fundamentals", "Microsoft · Oct 2026"),
    ("gcp", "cert/gcp-foundations", "Cloud Computing Foundations", "Google Cloud · Aug 2026"),
]


def issuer_logo(kind, x, y, s, name):
    if kind == "oracle":
        return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="12" fill="#ffffff" stroke="#c74634" stroke-width="2"/>'
                f'<rect x="{x + 9}" y="{y + s / 2 - 11}" width="{s - 18}" height="22" rx="11" fill="none" stroke="#c74634" stroke-width="6"/>')
    if kind == "fabric":
        q = (s - 22) / 2
        cols = ("#f25022", "#7fba00", "#00a4ef", "#ffb900")
        out = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="12" fill="#ffffff" stroke="#a0a7b0" stroke-width="2"/>'
        for k, c in enumerate(cols):
            out += f'<rect x="{x + 9 + (k % 2) * (q + 4)}" y="{y + 9 + (k // 2) * (q + 4)}" width="{q}" height="{q}" fill="{c}"/>'
        return out
    return icon(kind, name, x, y, s)


def cert(c, name, t):
    kind, tagname, title, meta = c
    W, H = 600, 128
    d = f"M14,{H / 2} L44,12 H{W - 22} q8,0 8,8 V{H - 22} q0,8 -8,8 H44 Z"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}, {esc(meta)}, verified">'
            f'<path d="{d}" transform="translate(6,6)" fill="{t["shadow"]}" opacity="0.9"/>'
            f'<path d="{d}" fill="{t["card"]}" stroke="{t["edge"]}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle cx="46" cy="{H / 2}" r="7" fill="{t["bg"]}" stroke="{t["edge"]}" stroke-width="2.5"/>'
            + issuer_logo(kind, 72, H / 2 - 30, 60, name) +
            f'<text x="152" y="44" font-family="{MONO}" font-size="15" fill="{t["muted"]}">{esc(tagname)}</text>'
            f'<text x="152" y="76" font-family="{SANS}" font-size="22" font-weight="800" fill="{t["ink"]}">{esc(title)}</text>'
            f'<text x="152" y="104" font-family="{SANS}" font-size="17" fill="{t["muted"]}">{esc(meta)} · '
            f'<tspan fill="{t["be"]}" font-weight="700">verify ✓</tspan></text></svg>')


# ───────────────────────────── footer terminal ─────────────────────────────
def footer(t):
    W, H = 1200, 300
    p = [open_svg(W, H, t, "Let's build something",
                  "git checkout -b build-with-aaditya. Email aaditya.uniyal22@gmail.com or find me on LinkedIn.")]
    tx, ty, tw, th = 170, 40, 860, 214
    p.append(f'<g transform="rotate(-1.5 {tx + tw / 2} {ty + th / 2})">')
    p.append(f'<rect x="{tx + 8}" y="{ty + 9}" width="{tw}" height="{th}" rx="16" fill="{t["shadow"]}" opacity="0.9"/>'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="16" fill="{t["term"]}" stroke="{t["term_edge"]}" stroke-width="2.5"/>'
             f'<circle cx="{tx + 24}" cy="{ty + 22}" r="6" fill="#ff5f57"/><circle cx="{tx + 44}" cy="{ty + 22}" r="6" fill="#febc2e"/>'
             f'<circle cx="{tx + 64}" cy="{ty + 22}" r="6" fill="#28c840"/>'
             f'<text x="{tx + tw - 20}" y="{ty + 27}" font-family="{MONO}" font-size="13" fill="#7d8590" text-anchor="end">~/aaditya</text>')
    lines = [
        ('<tspan fill="#3fb950">$</tspan> git checkout -b build-with-aaditya', 0.2),
        ('<tspan fill="#9aa4ae">Switched to a new branch \'</tspan><tspan fill="#79c0ff">build-with-aaditya</tspan><tspan fill="#9aa4ae">\'</tspan>', 0.8),
        ('<tspan fill="#3fb950">$</tspan> git commit -m <tspan fill="#ffa657">"backend + AI engineering, let\'s talk"</tspan>', 1.1),
        ('<tspan fill="#9aa4ae">→</tspan> <tspan fill="#e6edf3" font-weight="700">aaditya.uniyal22@gmail.com</tspan>', 1.8),
    ]
    for i, (txt, b) in enumerate(lines):
        y = ty + 70 + i * 36
        cid = f"type{i}"
        p.append(f'<clipPath id="{cid}"><rect x="{tx}" y="{y - 22}" width="0" height="32">'
                 f'<animate attributeName="width" from="0" to="{tw}" begin="{b}s" dur="{0.55 if i in (0, 2) else 0.2}s" fill="freeze"/></rect></clipPath>'
                 f'<text x="{tx + 26}" y="{y}" font-family="{MONO}" font-size="19" fill="#e6edf3" clip-path="url(#{cid})">{txt}</text>')
    cy = ty + 70 + 3 * 36
    p.append(f'<rect x="{tx + 26 + 29 * 11.4:.0f}" y="{cy - 17}" width="11" height="22" fill="#e6edf3" opacity="0">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" begin="2s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    p.append('</g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


if __name__ == "__main__":
    for name, t in THEMES.items():
        for ln, key in LINKS:
            write(f"link-{ln}-{name}.svg", link_chip(ln, key, t))
        write(f"impact-{name}.svg", impact(t))
        write(f"arch-{name}.svg", architecture(name, t))
        write(f"title-projects-{name}.svg", title_bar("git branch -a", "things I've built", t,
                                                      "Projects: Quorum, Darkstori, MiniCloud, BarrierLens, Smarty"))
        for i, pr in enumerate(PROJECTS):
            write(f"proj-{pr['key']}-{name}.svg", project(pr, name, t, i))
        write(f"stack-{name}.svg", stack(name, t))
        write(f"title-certs-{name}.svg", title_bar("git tag -l 'cert/*'", "click one to verify it", t,
                                                   "Certifications, each linked to its verification page"))
        for c in CERTS:
            write(f"cert-{c[0]}-{name}.svg", cert(c, name, t))
        write(f"footer-{name}.svg", footer(t))
    print("built")
