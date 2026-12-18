"""Build the profile banner, in a light and a dark version.  python scripts/build.py

Modelled on the short profiles of well-known engineers (Kent C. Dodds, Anthony Fu): one banner with
the pitch and a line of highlights, then GitHub's own pinned repos show the projects.

On the right, a cartoon of me at my desk (scripts/character.py) waves, blinks and drinks coffee.
Text fades up once. Every animation starts from a visible base, so a viewer that doesn't play SVG
animation still shows the whole banner.
"""
import character
from theme import esc, write

SANS = "-apple-system, 'Segoe UI', 'Helvetica Neue', Inter, Arial, sans-serif"

# GitHub's own surface colours, so the banner sits naturally on the profile page.
THEMES = {
    "light": dict(card="#f6f8fa", edge="#d0d7de", ink="#1f2328", muted="#59636e", accent="#0969da",
                  blob="#ddf4ff", lid="#d8dee4", lid_edge="#afb8c1", desk="#a07a58", mug="#f28c38",
                  steam="#8c959f", bubble="#ffffff"),
    "dark": dict(card="#161b22", edge="#30363d", ink="#f0f6fc", muted="#9198a1", accent="#4493f8",
                 blob="#1b2a3e", lid="#9aa4ae", lid_edge="#6e7681", desk="#7a5c43", mug="#f28c38",
                 steam="#9198a1", bubble="#0d1117"),
}

# Internship and hackathon figures from the earlier profile; LeetCode from the Dec 2026 snapshot (607).
HIGHLIGHTS = ["Interned at Cenlub Systems and FlyRank AI", "Top 19% of 15,593, Goldman Sachs hackathon", "600+ LeetCode"]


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
    desc = ("Aaditya Uniyal. I build AI agents and the backends they run on. B.Tech CSE '28 at Graphic Era University, "
            "Lead of GDG on Campus GEU. " + ". ".join(HIGHLIGHTS) + ". A cartoon of Aaditya at a laptop waves hello.")
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">'
         f'<title id="title">Aaditya Uniyal</title><desc id="desc">{esc(desc)}</desc>'
         f'<defs>{character.defs(t)}<clipPath id="frame"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>'
         f'<g clip-path="url(#frame)"><rect width="{W}" height="{H}" fill="{t["card"]}"/>']

    # ── left: who I am ──
    p.append(rise(0.05))
    p.append(text(64, 92, "Hi, I'm Aaditya Uniyal", 22, t["muted"], 600))
    p.append('</g></g>')
    p.append(rise(0.2, dy=18))
    p.append(text(62, 158, f'I build <tspan fill="{t["accent"]}">AI agents</tspan>', 56, t["ink"], 800, -1.6))
    p.append(text(62, 222, "and the backends", 56, t["ink"], 800, -1.6))
    p.append(text(62, 286, "they run on.", 56, t["ink"], 800, -1.6))
    p.append('</g></g>')
    p.append(rise(0.5))
    p.append(text(64, 330, "B.Tech CSE '28, Graphic Era University · Lead, GDG on Campus GEU", 17, t["muted"]))
    p.append('</g></g>')
    # highlights as small chips, two rows so they stay clear of the desk
    rows = [[HIGHLIGHTS[0], HIGHLIGHTS[2]], [HIGHLIGHTS[1]]]
    n = 0
    for r, row in enumerate(rows):
        x, y = 64, 354 + r * 46
        for h in row:
            w = len(h) * 7.1 + 28
            p.append(rise(0.7 + n * 0.1, dy=8))
            p.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{t["bubble"]}" stroke="{t["edge"]}" stroke-width="1.5"/>'
                     + text(x + 14, y + 22, esc(h), 14, t["ink"], 600))
            p.append('</g></g>')
            x += w + 10
            n += 1

    # ── right: me at my desk ──
    p.append(character.draw(t))

    p.append(f'</g><rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="none" stroke="{t["edge"]}" stroke-width="2"/></svg>\n')
    return "".join(p)


if __name__ == "__main__":
    for name, t in THEMES.items():
        write(f"banner-{name}.svg", banner(name, t))
    print("built")
