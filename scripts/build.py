"""Build every image on the profile, in a light and a dark version.  python scripts/build.py

Quiet, product-page style: centred type, lots of space, one blue accent, no glow. Backgrounds
match GitHub's own page colours, so the hero blends into the profile in both themes.
Motion is limited to a soft fade-up on load and a slow scrolling strip of logos.

Every animation starts from a visible base: SMIL hides things only while it runs, so the GitHub
app or a link preview that doesn't play SVG animation still shows the whole picture.
"""
from theme import esc, icon, write

SANS = "-apple-system, 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', Inter, Arial, sans-serif"

THEMES = {
    "light": dict(bg="#ffffff", soft="#f5f5f7", ink="#1d1d1f", muted="#6e6e73", line="#d2d2d7",
                  accent="#0071e3", on_accent="#ffffff", logo=0.75),
    "dark": dict(bg="#0d1117", soft="#161b22", ink="#f5f5f7", muted="#a1a1a6", line="#30363d",
                 accent="#2997ff", on_accent="#ffffff", logo=1),
}


def svg_open(w, h, title, desc, t, fill, defs="", rx=28):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="title desc"><title id="title">{esc(title)}</title><desc id="desc">{esc(desc)}</desc>'
            f'<defs>{defs}<clipPath id="frame"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>'
            f'<g clip-path="url(#frame)"><rect width="{w}" height="{h}" fill="{fill}"/>')


def svg_close():
    return '</g></svg>\n'


def rise(delay, dy=16, dur=0.9):
    """Open two groups (close with '</g></g>'): a soft fade-up, played once, visible without animation."""
    total = delay + dur
    k = f"{delay / total:.3f}"
    tm = f'keyTimes="0;{k};1" dur="{total:.2f}s" fill="freeze" calcMode="spline" keySplines="0 0 1 1;0.22 1 0.36 1"'
    return (f'<g><animate attributeName="opacity" values="0;0;1" {tm}/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 {dy};0 {dy};0 0" {tm}/>')


def text(x, y, s, size, fill, weight=400, anchor="middle", ls=None, extra=""):
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{l}{extra}>{s}</text>')


# ───────────────────────────── hero ─────────────────────────────
# Internship, RFQ and hackathon figures carried over from the earlier profile; LeetCode from the
# Dec 2026 snapshot (607 solved); certifications: Oracle x3, Microsoft x2, Google Cloud x1.
STATS = [
    ("2", "internships", "Cenlub · FlyRank AI"),
    ("−70%", "manual RFQ work", "LLM agents at Cenlub"),
    ("Top 19%", "of 15,593", "Goldman Sachs hackathon"),
    ("600+", "LeetCode", "problems solved"),
    ("6", "certifications", "Microsoft · GCP · Oracle"),
]

TECH = [("python", "Python"), ("java", "Java"), ("ts", "TypeScript"), ("cpp", "C++"), ("fastapi", "FastAPI"),
        ("spring", "Spring Boot"), ("nextjs", "Next.js"), ("react", "React"), ("postgres", "PostgreSQL"),
        ("redis", "Redis"), ("rabbitmq", "RabbitMQ"), ("docker", "Docker"), ("githubactions", "GitHub Actions"),
        ("azure", "Azure"), ("gcp", "Google Cloud")]


def hero(name, t):
    W, H = 1200, 640
    cx = W / 2
    desc = ("Aaditya Uniyal. Software engineer, AI and backend. I build AI agents and the backends they run on. "
            "B.Tech CSE '28 at Graphic Era University, Lead of GDG on Campus GEU. "
            + "; ".join(f"{b} {l} ({s})" for b, l, s in STATS)
            + ". Tech I work with: LLM agents, RAG, " + ", ".join(n for _, n in TECH) + ".")
    step, size = 132, 40
    span = step * len(TECH)
    defs = (f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
            f'<stop offset="0.14" stop-color="#fff"/><stop offset="0.86" stop-color="#fff"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<mask id="edges"><rect x="0" y="500" width="{W}" height="120" fill="url(#fade)"/></mask>'
            f'<filter id="mono"><feColorMatrix type="saturate" values="0"/></filter>')
    p = [svg_open(W, H, "Aaditya Uniyal", desc, t, t["bg"], defs)]

    p.append(rise(0.05))
    p.append(text(cx, 104, "Software engineer · AI and backend", 19, t["muted"], 500, ls=0.2))
    p.append('</g></g>')
    p.append(rise(0.2, dy=20))
    p.append(text(cx, 196, "Aaditya Uniyal", 88, t["ink"], 700, ls=-2.6))
    p.append('</g></g>')
    p.append(rise(0.4))
    p.append(text(cx, 254, f'I build <tspan fill="{t["accent"]}">AI agents</tspan> and the backends they run on.',
                  30, t["ink"], 500, ls=-0.4))
    p.append(text(cx, 292, "B.Tech CSE '28, Graphic Era University · Lead, GDG on Campus GEU", 17, t["muted"]))
    p.append('</g></g>')

    # stats: big quiet numbers separated by hairlines
    col_w = 1040 / len(STATS)
    x0 = (W - 1040) / 2
    for i, (big, label, sub) in enumerate(STATS):
        x = x0 + col_w * (i + 0.5)
        p.append(rise(0.6 + i * 0.08, dy=12))
        p.append(text(f"{x:.0f}", 394, esc(big), 46, t["ink"], 600, ls=-1.2))
        p.append(text(f"{x:.0f}", 424, esc(label), 16, t["ink"], 600))
        p.append(text(f"{x:.0f}", 446, esc(sub), 14, t["muted"]))
        p.append('</g></g>')
        if i:
            lx = x0 + col_w * i
            p.append(f'<rect x="{lx:.0f}" y="352" width="1" height="100" fill="{t["line"]}"/>')

    # slow, endless strip of monochrome logos, faded at both edges
    p.append(rise(1.1, dy=0))
    p.append(f'<g mask="url(#edges)"><g>'
             f'<animateTransform attributeName="transform" type="translate" values="0 0;{-span} 0" dur="{len(TECH) * 3}s" repeatCount="indefinite"/>')
    for rep in range(2):
        for j, (ic, label) in enumerate(TECH):
            x = 60 + rep * span + j * step
            p.append(f'<g filter="url(#mono)" opacity="{t['logo']}">{icon(ic, name, x - size / 2, 520, size)}</g>')
            p.append(text(x, 586, esc(label), 13.5, t["muted"], 500))
    p.append('</g></g>')
    p.append('</g></g>')

    p.append(svg_close())
    return "".join(p)


# ───────────────────────────── project cards ─────────────────────────────
# Every number comes from the project's own README, measured on held-out or real data.
PROJECTS = [
    dict(key="quorum", tag="AI · Document verification", title="Quorum", live=True,
         lines=["Reads invoices, ties every field to the page,", "and only auto-approves what it can verify."],
         big="−45%", small="human field checks, held-out test"),
    dict(key="darkstori", tag="ML · Pricing", title="Darkstori", live=True,
         lines=["Plans tonight's discounts on near-expiry", "stock in quick-commerce dark stores."],
         big="−8.6%", small="forecast error vs baseline, real data"),
    dict(key="minicloud", tag="Backend · Cloud", title="MiniCloud", live=False,
         lines=["A small AWS you run on one machine:", "IAM, EC2, S3 and Lambda, in Java."],
         big="282", small="tests; IAM checked on every call"),
    dict(key="barrierlens", tag="Web · Accessibility", title="BarrierLens", live=False,
         lines=["Finds keyboard traps on real web pages", "in Chromium, with proof that replays."],
         big="1.00", small="precision, all 4 detectors (19 pages)"),
    dict(key="smarty", tag="AI · Health", title="Smarty", live=True,
         lines=["Log Indian meals in Hinglish; a calorie", "coach adapts the plan to your progress."],
         big="94%", small="meal parser accuracy (baseline 76%)"),
]

CARD_W, CARD_H = 600, 340


def project(pr, name, t, idx):
    W, H = CARD_W, CARD_H
    p = [svg_open(W, H, pr["title"], f'{pr["title"]}: {" ".join(pr["lines"])} {pr["big"]} {pr["small"]}.', t, t["soft"])]
    p.append(rise(0.1 + idx * 0.08, dy=10))
    tag = esc(pr["tag"]) + (f' · <tspan fill="{t["accent"]}">Live demo</tspan>' if pr["live"] else "")
    p.append(text(40, 66, tag, 15, t["muted"], 600, "start"))
    p.append(text(38, 120, esc(pr["title"]), 42, t["ink"], 700, "start", -1.2))
    for i, ln in enumerate(pr["lines"]):
        p.append(text(40, 160 + i * 27, esc(ln), 19, t["muted"], 400, "start"))
    p.append(text(38, 262, esc(pr["big"]), 44, t["accent"], 600, "start", -1.2))
    p.append(text(40, 292, esc(pr["small"]), 15, t["muted"], 400, "start"))
    p.append(text(W - 40, 292, "View project ›", 16, t["accent"], 600, "end"))
    p.append('</g></g>')
    p.append(svg_close())
    return "".join(p)


def more_card(name, t):
    W, H = CARD_W, CARD_H
    p = [svg_open(W, H, "Full case studies", "How each project was built, tested and measured, at aadityauniyal.vercel.app.", t, t["soft"])]
    p.append(rise(0.5, dy=10))
    p.append(text(W / 2, 150, "Full case studies.", 40, t["ink"], 700, ls=-1.2))
    p.append(text(W / 2, 190, "How each project was built, tested and measured.", 19, t["muted"]))
    p.append(text(W / 2, 250, "aadityauniyal.vercel.app ›", 17, t["accent"], 600))
    p.append('</g></g>')
    p.append(svg_close())
    return "".join(p)


def title(name, t):
    W, H = 1200, 150
    p = [svg_open(W, H, "Selected work", "Selected work. Click a project to open it.", t, t["bg"], rx=0)]
    p.append(rise(0.1, dy=10))
    p.append(text(W / 2, 82, "Selected work.", 48, t["ink"], 700, ls=-1.6))
    p.append(text(W / 2, 120, "Click a project to open it.", 18, t["muted"]))
    p.append('</g></g>')
    p.append(svg_close())
    return "".join(p)


LINKS = [("portfolio", "Portfolio", True), ("linkedin", "LinkedIn", False), ("email", "Email", False)]


def link_button(label, filled, t):
    w, h = 200, 56
    fill = t["accent"] if filled else t["bg"]
    ink = t["on_accent"] if filled else t["accent"]
    stroke = t["accent"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{(h - 2) / 2}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{w / 2}" y="{h / 2 + 6}" font-family="{SANS}" font-size="17" font-weight="600" fill="{ink}" text-anchor="middle">'
            f'{esc(label)} ›</text></svg>')


if __name__ == "__main__":
    for name, t in THEMES.items():
        write(f"hero-{name}.svg", hero(name, t))
        write(f"title-{name}.svg", title(name, t))
        for i, pr in enumerate(PROJECTS):
            write(f"proj-{pr['key']}-{name}.svg", project(pr, name, t, i))
        write(f"proj-more-{name}.svg", more_card(name, t))
        for key, label, filled in LINKS:
            write(f"link-{key}-{name}.svg", link_button(label, filled, t))
    print("built")
