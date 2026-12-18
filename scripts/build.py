"""Build every image on the profile (light + dark).  python scripts/build.py

The page is deliberately short, for a reader with a minute to spare:
one animated hero (who I am, what I've done, the tech I use), the links, and the top projects.
"""
import math

from theme import MONO, SANS, THEMES, close_svg, esc, icon, mono_tile, open_svg, pill, pop, prompt, w_est, write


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


# ───────────────────────────── hero: who, what I've done, tech orbit ─────────────────────────────
CHIPS = [("B.Tech CSE '28 · GEU", "main"), ("Lead · GDG on Campus GEU", "be"), ("Dehradun, India", "pu")]

# (big number, colour, what, detail). Internship, RFQ and hackathon figures carried over from the earlier
# profile; LeetCode from the Dec 2026 snapshot (607 solved); certifications as listed
# in the profile's history (Oracle x3, Microsoft x2, Google Cloud x1).
DONE = [
    ("2", "pu", "internships in 2026", "Cenlub Systems · FlyRank AI"),
    ("−70%", "ai", "manual RFQ work at Cenlub", "with a multi-agent LLM pipeline"),
    ("Top 19%", "main", "of 15,593 participants", "Goldman Sachs Engineering Hackathon"),
    ("600+", "be", "LeetCode problems solved", "data structures and algorithms"),
    ("6", "yl", "cloud and AI certifications", "Microsoft · Google Cloud · Oracle"),
]

# Rings of the tech orbit: (icon or #text tile, label). Inner = languages and AI, outer = what I ship on.
INNER = [("python", "Python"), ("#LLM", "LLM agents"), ("java", "Java"), ("ts", "TypeScript"),
         ("#RAG", "RAG"), ("cpp", "C++")]
OUTER = [("fastapi", "FastAPI"), ("nextjs", "Next.js"), ("postgres", "PostgreSQL"), ("docker", "Docker"),
         ("spring", "Spring Boot"), ("react", "React"), ("redis", "Redis"), ("azure", "Azure"),
         ("rabbitmq", "RabbitMQ"), ("#GBM", "LightGBM"), ("githubactions", "Actions"), ("gcp", "Google Cloud")]


def orbit_item(ic, label, x, y, size, key, t, name, period):
    """One logo on a ring. The ring turns; this counter-turns so the logo and its label stay upright."""
    s = size
    out = [f'<g transform="translate({x:.1f} {y:.1f})"><g>'
           f'<animateTransform attributeName="transform" type="rotate" from="0" to="{-360 if period > 0 else 360}" '
           f'dur="{abs(period)}s" repeatCount="indefinite"/>',
           f'<rect x="{-s / 2 + 3}" y="{-s / 2 + 3}" width="{s}" height="{s}" rx="{s * 0.24:.1f}" fill="{t["shadow"]}" opacity="0.85"/>']
    if ic.startswith("#"):
        out.append(mono_tile(ic[1:], -s / 2, -s / 2, s, t[key + "_t"], t[key], t["edge"]))
    else:
        out.append(icon(ic, name, -s / 2, -s / 2, s))
        out.append(f'<rect x="{-s / 2}" y="{-s / 2}" width="{s}" height="{s}" rx="{s * 0.24:.1f}" fill="none" stroke="{t["edge"]}" stroke-width="2"/>')
    out.append(f'<text x="0" y="{s / 2 + 17}" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{t["ink"]}" '
               f'text-anchor="middle" stroke="{t["bg"]}" stroke-width="4" paint-order="stroke">{esc(label)}</text>')
    out.append('</g></g>')
    return "".join(out)


def ring(items, cx, cy, r, size, key, t, name, period):
    """A ring of logos that turns once every |period| seconds (negative = anticlockwise)."""
    a, b = (0, 360) if period > 0 else (360, 0)
    out = [f'<g><animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" to="{b} {cx} {cy}" '
           f'dur="{abs(period)}s" repeatCount="indefinite"/>']
    for i, (ic, label) in enumerate(items):
        ang = 2 * math.pi * i / len(items) - math.pi / 2
        out.append(orbit_item(ic, label, cx + r * math.cos(ang), cy + r * math.sin(ang), size, key, t, name, period))
    out.append('</g>')
    return "".join(out)


def hero(name, t):
    W, H = 1200, 620
    desc = ("Aaditya Uniyal. I build AI agents and the backends they run on. B.Tech CSE '28 at Graphic Era University, "
            "Lead of GDG on Campus GEU, Dehradun, India. What I've done: "
            + "; ".join(f"{b} {w} ({d})" for b, _, w, d in DONE)
            + ". Tech I use: " + ", ".join(l for _, l in INNER + OUTER) + ".")
    p = [open_svg(W, H, t, "Aaditya Uniyal", desc)]

    # ── left: who I am ──
    p.append(pop(0.0, dy=8))
    p.append(prompt(56, 64, "whoami", "", t, size=19))
    p.append(f'<text x="52" y="134" font-family="{SANS}" font-size="62" font-weight="800" fill="{t["ink"]}" letter-spacing="-1.5">'
             f'Aaditya Uniyal<tspan fill="{t["ai"]}">.</tspan></text>')
    p.append(f'<text x="56" y="174" font-family="{SANS}" font-size="22" fill="{t["muted"]}">'
             f'I build <tspan fill="{t["ai"]}" font-weight="700">AI agents</tspan> and the '
             f'<tspan fill="{t["be"]}" font-weight="700">backends</tspan> they run on.</text>')
    x = 56
    for text, key in CHIPS:
        s, w = pill(x, 196, text, t[key + "_t"], t[key], size=14, stroke=t[key])
        p.append(s)
        x += w + 10
    p.append('</g></g>')

    # ── left: what I've done ──
    p.append(pop(0.3, dy=8))
    p.append(prompt(56, 282, "git log --oneline", "what I've done", t, size=17))
    p.append('</g></g>')
    for i, (big, key, what, detail) in enumerate(DONE):
        y = 302 + i * 60
        p.append(pop(0.45 + i * 0.14, dy=10))
        p.append(f'<rect x="56" y="{y + 6}" width="5" height="44" rx="2.5" fill="{t[key]}"/>')
        p.append(f'<text x="76" y="{y + 42}" font-family="{SANS}" font-size="34" font-weight="800" fill="{t[key]}" letter-spacing="-0.8">{esc(big)}</text>')
        p.append(f'<text x="238" y="{y + 24}" font-family="{SANS}" font-size="18" font-weight="700" fill="{t["ink"]}">{esc(what)}</text>')
        p.append(f'<text x="238" y="{y + 47}" font-family="{SANS}" font-size="15.5" fill="{t["muted"]}">{esc(detail)}</text>')
        p.append('</g></g>')

    # ── right: the tech orbit ──
    cx, cy, ri, ro = 930, 332, 120, 214
    p.append(pop(0.2, dy=0))
    p.append(prompt(716, 64, "ls ~/stack", "tech I ship with", t, size=17))
    for r, dash, op in ((ri, "4 7", 0.9), ((ri + ro) / 2, "1 9", 0.6), (ro, "4 7", 0.9)):
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["line"]}" stroke-width="2" '
                 f'stroke-dasharray="{dash}" stroke-linecap="round" opacity="{op}"/>')
    # two comets on the middle track
    mid = (ri + ro) / 2
    track = f"M{cx},{cy - mid} a{mid},{mid} 0 1,1 0,{2 * mid} a{mid},{mid} 0 1,1 0,{-2 * mid}"
    for col, dur, begin in ((t["ai"], 9, 0), (t["be"], 13, -6)):
        p.append(f'<circle r="5" fill="{col}"><animateMotion path="{track}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')
    # core: pulsing rings behind a solid badge
    for k in range(2):
        p.append(f'<circle cx="{cx}" cy="{cy}" r="72" fill="none" stroke="{t["ai"]}" stroke-width="2">'
                 f'<animate attributeName="r" values="72;104" dur="3s" begin="{k * 1.5}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0.7;0" dur="3s" begin="{k * 1.5}s" repeatCount="indefinite"/></circle>')
    p.append(f'<circle cx="{cx + 5}" cy="{cy + 5}" r="72" fill="{t["shadow"]}" opacity="0.85"/>'
             f'<circle cx="{cx}" cy="{cy}" r="72" fill="{t["card"]}" stroke="{t["edge"]}" stroke-width="2.5"/>'
             f'<text x="{cx}" y="{cy - 4}" font-family="{SANS}" font-size="23" font-weight="800" fill="{t["ai"]}" text-anchor="middle">AI agents</text>'
             f'<text x="{cx}" y="{cy + 24}" font-family="{SANS}" font-size="19" font-weight="800" fill="{t["be"]}" text-anchor="middle">+ backends</text>')
    p.append(ring(INNER, cx, cy, ri, 44, "ai", t, name, 48))
    p.append(ring(OUTER, cx, cy, ro, 42, "main", t, name, -80))
    p.append('</g></g>')

    p.append(close_svg(W, H, t))
    return "".join(p)


# ───────────────────────────── top projects ─────────────────────────────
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


if __name__ == "__main__":
    for name, t in THEMES.items():
        write(f"hero-{name}.svg", hero(name, t))
        for ln, key in LINKS:
            write(f"link-{ln}-{name}.svg", link_chip(ln, key, t))
        write(f"title-projects-{name}.svg", title_bar("git branch -a", "top projects, click one to open it", t,
                                                      "Top projects: Quorum, Darkstori, MiniCloud, BarrierLens, Smarty"))
        for i, pr in enumerate(PROJECTS):
            write(f"proj-{pr['key']}-{name}.svg", project(pr, name, t, i))
    print("built")
