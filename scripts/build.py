"""Build every static section image (light + dark).  python scripts/build.py

Live numbers (contributions, streaks, repos) come from scripts/stats.py instead.
"""
from theme import MONO, SANS, THEMES, card, close_svg, esc, icon, mono_tile, open_svg, pill, pop, prompt, w_est, write

import character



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


# ───────────────────────────── whoami: me, waving, with the short version ─────────────────────────────
# colours the cartoon needs that the shared palette doesn't have
CHAR = {
    "light": dict(lid="#d8dee4", lid_edge="#afb8c1", desk="#a07a58", mug="#f28c38", steam="#8c959f"),
    "dark": dict(lid="#9aa4ae", lid_edge="#6e7681", desk="#7a5c43", mug="#f28c38", steam="#9198a1"),
}
CHIPS = [[("interned · Cenlub Systems", "be"), ("interned · FlyRank AI", "main")],
         [("−70% manual RFQ work at Cenlub", "ai"), ("600+ LeetCode", "pu")]]


def whoami(name, t):
    W, H = 1200, 340
    ct = dict(t, **CHAR[name], accent=t["main"], blob=t["main_t"], bubble=t["card"])
    p = [open_svg(W, H, t, "whoami",
                  "About Aaditya: I build AI agents and measure if they work. B.Tech CSE '28 at Graphic Era University, "
                  "Lead of GDG on Campus GEU. Interned at Cenlub Systems, where a multi-agent LLM pipeline cut manual RFQ "
                  "work by 70%, and at FlyRank AI. 600+ LeetCode problems. A cartoon of Aaditya at a laptop waves hello.",
                  extra_defs=character.defs(ct))]
    p.append(prompt(48, 58, "whoami", "the short version", t))
    p.append(pop(0.15, dy=12))
    p.append(f'<text x="48" y="128" font-family="{SANS}" font-size="44" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">'
             f'I build <tspan fill="{t["ai"]}">AI agents</tspan></text>'
             f'<text x="48" y="178" font-family="{SANS}" font-size="44" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">'
             f'and measure if they work.</text></g></g>')
    p.append(pop(0.35, dy=8))
    p.append(f'<text x="50" y="214" font-family="{SANS}" font-size="18" fill="{t["muted"]}">'
             f"B.Tech CSE '28, Graphic Era University · Lead, GDG on Campus GEU</text></g></g>")
    n = 0
    for r, row in enumerate(CHIPS):
        x = 48
        for label, key in row:
            p.append(pop(0.5 + n * 0.1, dy=6))
            s, w = pill(x, 236 + r * 44, label, t[key + "_t"], t[key], size=14, stroke=t[key])
            p.append(s + '</g></g>')
            x += w + 10
            n += 1
    # me at my desk, scaled down to sit on the right
    p.append(f'<g transform="translate(232,6) scale(0.78)">{character.draw(ct)}</g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── how my stack fits together ─────────────────────────────
def flow(d, col, t, width=3.5, speed=0.9, reverse=False):
    """A connector whose dashes keep moving along it."""
    a, b = (0, 24) if reverse else (24, 0)
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-dasharray="10 8">'
            f'<animate attributeName="stroke-dashoffset" from="{a}" to="{b}" dur="{speed}s" repeatCount="indefinite"/></path>')


def architecture(name, t):
    """One request, end to end: a packet rides the rail through each part of the stack, every
    station lights up as it passes, and the result streams back underneath over SSE."""
    W, H = 1200, 262
    RY, BY = 140, 226            # the request rail and the return line
    X0, X1, XR = 96, 1065, 1164  # user, data, where the reply turns back
    LOOP = 2 * (XR - X0) + 2 * (BY - RY)
    TURN = (XR - X0) / LOOP      # the moment the request becomes a reply
    DUR = 7.0
    p = [open_svg(W, H, t, "How my stack fits together",
                  "One request, end to end. A user hits a Next.js and React frontend, which calls FastAPI or "
                  "Spring Boot APIs; slow work is queued on RabbitMQ; workers run LLM agents, RAG, LightGBM and "
                  "OpenCV; data lives in PostgreSQL, Redis and ChromaDB; results stream back to the user over SSE.")]
    p.append(prompt(48, 50, "git show main:architecture", "one request, end to end", t))

    # rails first, so the stations sit on top and the request passes through them
    p.append(flow(f"M{X0},{RY} H{X1}", t["muted"], t, width=3))
    p.append(flow(f"M{X1},{RY} H{XR} V{BY} H{X0} V{RY + 23}", t["be"], t, width=3))
    lab = "results stream back · SSE"
    lw = w_est(lab, 14, mono=True) + 24
    p.append(f'<rect x="{(X0 + X1) / 2 - lw / 2:.0f}" y="{BY - 13}" width="{lw:.0f}" height="26" rx="13" fill="{t["bg"]}" stroke="{t["be"]}" stroke-width="2"/>'
             f'<text x="{(X0 + X1) / 2:.0f}" y="{BY + 5}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["be"]}" text-anchor="middle">← {esc(lab)}</text>')

    # the request: drawn at the user, then carried round the loop; it changes colour on the way back
    p.append(f'<g transform="translate({X0},{RY})">'
             f'<circle r="15" fill="{t["main"]}" opacity="0.25"><animate attributeName="fill" values="{t["main"]};{t["be"]}" keyTimes="0;{TURN:.3f}" dur="{DUR}s" calcMode="discrete" repeatCount="indefinite"/></circle>'
             f'<circle r="8" fill="{t["main"]}" stroke="{t["bg"]}" stroke-width="2.5"><animate attributeName="fill" values="{t["main"]};{t["be"]}" keyTimes="0;{TURN:.3f}" dur="{DUR}s" calcMode="discrete" repeatCount="indefinite"/></circle>'
             f'<animateMotion path="M0,0 H{XR - X0} V{BY - RY} H0 Z" dur="{DUR}s" repeatCount="indefinite" calcMode="linear"/></g>')

    def lit(x, y, w, h, col, frac):
        """A ring that flashes when the request reaches this station."""
        a, c = max(frac - 0.015, 0.001), min(frac + 0.05, 0.999)
        return (f'<rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" rx="18" fill="none" stroke="{col}" stroke-width="3" opacity="0">'
                f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{a:.3f};{frac:.3f};{c:.3f};1" dur="{DUR}s" repeatCount="indefinite"/></rect>')

    S, G, PAD, CH = 38, 8, 12, 64
    stations = [
        ("frontend", "pk", 270, [("nextjs", ""), ("react", "")], "Next.js · React"),
        ("api", "be", 475, [("fastapi", ""), ("spring", "")], "FastAPI · Spring Boot"),
        ("queue", "pu", 650, [("rabbitmq", "")], "RabbitMQ"),
        ("ai workers", "ai", 850, [("#LLM", ""), ("#RAG", ""), ("#GBM", ""), ("opencv", "")], "agents · RAG · LightGBM · OpenCV"),
        ("data", "yl", X1, [("postgres", ""), ("redis", ""), ("#Ch", "")], "Postgres · Redis · Chroma"),
    ]
    for i, (tag, key, cx, items, names) in enumerate(stations):
        col = t[key]
        iw = len(items) * S + (len(items) - 1) * G
        cw = iw + 2 * PAD
        x, y = cx - cw / 2, RY - CH / 2
        p.append(pop(0.2 + i * 0.12, dy=8))
        p.append(card(x, y, cw, CH, t))
        p.append(lit(x, y, cw, CH, col, (cx - X0) / LOOP))
        for j, (ic, _) in enumerate(items):
            ix = x + PAD + j * (S + G)
            if ic.startswith("#"):
                p.append(mono_tile(ic[1:], ix, RY - S / 2, S, t[key + "_t"], col, t["edge"]))
            else:
                p.append(icon(ic, name, ix, RY - S / 2, S))
        tw = w_est(tag, 13, mono=True) + 20
        p.append(f'<rect x="{cx - tw / 2:.0f}" y="{y - 12:.0f}" width="{tw:.0f}" height="24" rx="12" fill="{t[key + "_t"]}" stroke="{col}" stroke-width="2"/>'
                 f'<text x="{cx}" y="{y + 5:.0f}" font-family="{MONO}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{esc(tag)}</text>')
        p.append(f'<text x="{cx}" y="{RY + CH / 2 + 24:.0f}" font-family="{SANS}" font-size="14" font-weight="700" fill="{t["ink"]}" text-anchor="middle">{esc(names)}</text>')
        p.append('</g></g>')

    # you: a small browser window; it lights up when the result arrives back
    bx, bw, bh = X0 - 30, 60, 46
    p.append(pop(0.1, dy=8))
    p.append(f'<rect x="{bx}" y="{RY - bh / 2}" width="{bw}" height="{bh}" rx="8" fill="{t["card"]}" stroke="{t["edge"]}" stroke-width="2.5"/>'
             f'<path d="M{bx},{RY - bh / 2 + 13} H{bx + bw}" stroke="{t["edge"]}" stroke-width="2"/>'
             f'<circle cx="{bx + 9}" cy="{RY - bh / 2 + 7}" r="2.3" fill="{t["ai"]}"/><circle cx="{bx + 16}" cy="{RY - bh / 2 + 7}" r="2.3" fill="{t["yl"]}"/><circle cx="{bx + 23}" cy="{RY - bh / 2 + 7}" r="2.3" fill="{t["be"]}"/>'
             f'<path d="M{X0 - 6},{RY - 4} l8,15 l3,-6 l6,-2 Z" fill="{t["ink"]}"/>')
    p.append(lit(bx, RY - bh / 2, bw, bh, t["be"], (LOOP - (BY - RY)) / LOOP))
    p.append(f'<text x="{X0}" y="{RY - bh / 2 - 10:.0f}" font-family="{MONO}" font-size="14" font-weight="700" fill="{t["muted"]}" text-anchor="middle">you</text></g></g>')
    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── other projects ─────────────────────────────
# Every number here comes from the project's own README, measured on held-out or real data.
PROJECTS = [
    dict(key="quorum", branch="ai/quorum", col="ai", title="Quorum",
         line="Invoice verification that refuses to guess.",
         big="−45%", small="human field checks, held-out test (n=326)", pills=["live demo"],
         icons=["nextjs", "fastapi", "postgres", "rabbitmq", "redis"]),
    dict(key="darkstori", branch="ml/darkstori", col="yl", title="Darkstori",
         line="Plans tonight's discounts on near-expiry dark-store stock.",
         big="−8.6%", small="forecast error (WAPE) vs 7-day average", pills=["live demo"],
         icons=["python", "fastapi", "postgres", "redis", "react"]),
    dict(key="minicloud", branch="backend/minicloud", col="be", title="MiniCloud",
         line="A small AWS you run locally: IAM, EC2, S3 and Lambda.",
         big="282 tests", small="IAM policies enforced on every call", pills=["CI on Actions"],
         icons=["java", "spring", "docker", "githubactions"]),
    dict(key="barrierlens", branch="a11y/barrierlens", col="pu", title="BarrierLens",
         line="Tests if a web page works by keyboard alone, with proof.",
         big="1.00", small="precision, 4 detectors, 19 labelled pages", pills=["GitHub Action"],
         icons=["ts", "nextjs", "postgres", "docker", "githubactions"]),
    dict(key="smarty", branch="ai/smarty", col="pk", title="Smarty",
         line="Gym trainer and diet planner, built for Indian food.",
         big="94% vs 76%", small="meal parser vs alias-only baseline, 49 items", pills=["live demo"],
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
        write(f"whoami-{name}.svg", whoami(name, t))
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
