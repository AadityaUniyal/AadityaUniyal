"""Build the profile banner, in a light and a dark version.  python scripts/build.py

Modelled on the short profiles of well-known engineers (Kent C. Dodds, Anthony Fu): one banner with
the pitch, photo and a line of highlights, then GitHub's own pinned repos show the projects.

The illustration is an AI agent wired to the stack it runs on: logo tiles float gently and small
pulses travel along the wires. Text fades up once. Every animation starts from a visible base, so a
viewer that doesn't play SVG animation still shows the whole banner.
"""
import base64
import math
from pathlib import Path

from theme import esc, icon, write

SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Inter, Arial, sans-serif"
PHOTO = Path(__file__).resolve().parent / "photo.jpg"

# GitHub's own surface colours, so the banner sits naturally on the profile page.
THEMES = {
    "light": dict(card="#f6f8fa", edge="#d0d7de", ink="#1f2328", muted="#59636e", accent="#0969da",
                  wire="#c8d1da", tile="#ffffff", shadow="#1f2328"),
    "dark": dict(card="#161b22", edge="#30363d", ink="#f0f6fc", muted="#9198a1", accent="#4493f8",
                 wire="#3d444d", tile="#0d1117", shadow="#000000"),
}

# Internship and hackathon figures from the earlier profile; LeetCode from the Dec 2026 snapshot (607).
HIGHLIGHTS = "Interned at Cenlub Systems and FlyRank AI  ·  Top 19% of 15,593, Goldman Sachs hackathon  ·  600+ LeetCode"

# Tiles around the agent: (icon, angle in degrees, tilt)
STACK = [("python", -150, -8), ("fastapi", -90, 6), ("spring", -30, -5),
         ("postgres", 30, 7), ("docker", 90, -6), ("nextjs", 150, 5)]


def rise(delay, dy=14, dur=0.8):
    """Open two groups (close with '</g></g>'): a soft fade-up, played once, visible without animation."""
    total = delay + dur
    k = f"{delay / total:.3f}"
    tm = f'keyTimes="0;{k};1" dur="{total:.2f}s" fill="freeze" calcMode="spline" keySplines="0 0 1 1;0.22 1 0.36 1"'
    return (f'<g><animate attributeName="opacity" values="0;0;1" {tm}/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 {dy};0 {dy};0 0" {tm}/>')


def text(x, y, s, size, fill, weight=400, ls=None):
    l = f' letter-spacing="{ls}"' if ls is not None else ""
    return f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" fill="{fill}"{l}>{s}</text>'


def banner(name, t):
    W, H = 1200, 456
    photo = "data:image/jpeg;base64," + base64.b64encode(PHOTO.read_bytes()).decode()
    desc = ("Aaditya Uniyal. I build AI agents and the backends they run on. B.Tech CSE '28 at Graphic Era University, "
            "Lead of GDG on Campus GEU. " + HIGHLIGHTS.replace("  ", " ") + ". Illustration: an AI agent connected to "
            "Python, FastAPI, Spring Boot, PostgreSQL, Docker and Next.js.")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">'
         f'<title id="title">Aaditya Uniyal</title><desc id="desc">{esc(desc)}</desc>'
         f'<defs><clipPath id="face"><circle cx="100" cy="316" r="36"/></clipPath></defs>'
         f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{t["card"]}" stroke="{t["edge"]}" stroke-width="2"/>']

    # ── left: the pitch ──
    p.append(rise(0.1, dy=18))
    p.append(text(64, 118, f'I build <tspan fill="{t["accent"]}">AI agents</tspan>', 54, t["ink"], 700, -1.4))
    p.append(text(64, 180, "and the backends", 54, t["ink"], 700, -1.4))
    p.append(text(64, 242, "they run on.", 54, t["ink"], 700, -1.4))
    p.append('</g></g>')
    p.append(rise(0.45))
    p.append(f'<circle cx="100" cy="316" r="38" fill="{t["edge"]}"/>'
             f'<image href="{photo}" x="64" y="280" width="72" height="72" clip-path="url(#face)" preserveAspectRatio="xMidYMid slice"/>')
    p.append(text(152, 310, "Aaditya Uniyal", 24, t["ink"], 700, -0.3))
    p.append(text(152, 338, "B.Tech CSE '28, Graphic Era University · Lead, GDG on Campus GEU", 16, t["muted"]))
    p.append('</g></g>')
    p.append(rise(0.7, dy=8))
    p.append(f'<rect x="64" y="380" width="660" height="1" fill="{t["edge"]}"/>')
    p.append(text(64, 412, esc(HIGHLIGHTS), 15, t["muted"], 500).replace("<text ", '<text xml:space="preserve" ', 1))
    p.append('</g></g>')

    # ── right: an agent wired to its stack ──
    cx, cy, rx, ry, s = 965, 228, 150, 132, 58
    spots = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)), ic, tilt) for ic, a, tilt in STACK]
    p.append(rise(0.3, dy=0, dur=1.0))
    for i, (x, y, _, _) in enumerate(spots):
        p.append(f'<path d="M{cx},{cy} L{x:.1f},{y:.1f}" stroke="{t["wire"]}" stroke-width="2" stroke-linecap="round"/>')
        out = i % 2 == 0  # alternate direction: requests out, results back
        a, b = ((cx, cy), (x, y)) if out else ((x, y), (cx, cy))
        p.append(f'<circle r="4" fill="{t["accent"]}"><animateMotion path="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" '
                 f'dur="2.2s" begin="{0.6 + i * 0.37:.2f}s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" '
                 f'keySplines="0.45 0 0.55 1"/></circle>')
    for i, (x, y, ic, tilt) in enumerate(spots):
        dur = 4.6 + (i % 3) * 0.7
        p.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -7;0 0" dur="{dur:.1f}s" '
                 f'begin="-{i * 0.8:.1f}s" repeatCount="indefinite" calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>'
                 f'<g transform="rotate({tilt} {x:.1f} {y:.1f})">'
                 f'<rect x="{x - s / 2 + 3:.1f}" y="{y - s / 2 + 4:.1f}" width="{s}" height="{s}" rx="14" fill="{t["shadow"]}" opacity="0.12"/>'
                 f'<rect x="{x - s / 2 - 6:.1f}" y="{y - s / 2 - 6:.1f}" width="{s + 12}" height="{s + 12}" rx="16" fill="{t["tile"]}" stroke="{t["edge"]}" stroke-width="1.5"/>'
                 + icon(ic, name, x - s / 2, y - s / 2, s) + '</g></g>')
    # the agent at the centre, breathing slowly
    p.append(f'<circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="{t["accent"]}" stroke-width="1.5" opacity="0.5">'
             f'<animate attributeName="r" values="46;64;46" dur="4s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.5;0;0.5" dur="4s" repeatCount="indefinite"/></circle>'
             f'<rect x="{cx - 44}" y="{cy - 44}" width="88" height="88" rx="24" fill="{t["accent"]}"/>'
             f'<path d="M{cx},{cy - 22} C{cx + 3},{cy - 6} {cx + 6},{cy - 3} {cx + 22},{cy} C{cx + 6},{cy + 3} {cx + 3},{cy + 6} {cx},{cy + 22} '
             f'C{cx - 3},{cy + 6} {cx - 6},{cy + 3} {cx - 22},{cy} C{cx - 6},{cy - 3} {cx - 3},{cy - 6} {cx},{cy - 22} Z" fill="#ffffff"/>')
    p.append('</g></g>')

    p.append('</svg>\n')
    return "".join(p)


if __name__ == "__main__":
    for name, t in THEMES.items():
        write(f"banner-{name}.svg", banner(name, t))
    print("built")
