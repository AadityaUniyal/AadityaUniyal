"""Shared look for every image on the profile: paper card, git colours, terminal prompts."""
import base64
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = Path(__file__).resolve().parent / "icons"

SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'Cascadia Code', 'JetBrains Mono', Consolas, 'Courier New', monospace"

THEMES = {
    "light": dict(bg="#fbf7ef", card="#ffffff", ink="#1f2328", muted="#59636e", grid="#e6dccb", line="#d9cfbe",
                  main="#3b6fe0", ai="#ef6a49", be="#1f9d63", pu="#8250df", yl="#c58a00", pk="#d6409f",
                  main_t="#e3ebff", ai_t="#ffe3da", be_t="#d6f2e4", pu_t="#ece2ff", yl_t="#fbefcc", pk_t="#fde1f1",
                  term="#1f2328", term_edge="#1f2328", term_text="#e6edf3", shadow="#1f2328", edge="#1f2328"),
    "dark": dict(bg="#12161c", card="#181d24", ink="#eef1f4", muted="#9aa4ae", grid="#222a33", line="#2d3640",
                 main="#79a2ff", ai="#ff8d70", be="#45d195", pu="#b392f0", yl="#e3b341", pk="#f778ba",
                 main_t="#1d2a44", ai_t="#3a2420", be_t="#16342a", pu_t="#2a2142", yl_t="#3a3016", pk_t="#3d1d31",
                 term="#0b0e12", term_edge="#3a4450", term_text="#e6edf3", shadow="#000000", edge="#3a4450"),
}


def esc(s):
    return escape(str(s), quote=True)


def w_est(text, size, mono=False, bold=False):
    """Rough rendered width of a string, used to size pills and tags."""
    if mono:
        return len(text) * size * 0.6
    k = 0.56 if bold else 0.52
    return len(text) * size * k


def open_svg(w, h, t, title, desc, extra_defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{esc(title)}</title>\n<desc id="desc">{esc(desc)}</desc>\n'
            f'<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.3" fill="{t["grid"]}"/></pattern>'
            f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="18"/></clipPath>{extra_defs}</defs>\n'
            f'<g clip-path="url(#frame)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>'
            f'<rect width="{w}" height="{h}" fill="url(#dots)"/>\n')


def close_svg(w, h, t):
    return (f'</g><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="18" fill="none" '
            f'stroke="{t["line"]}" stroke-width="2"/>\n</svg>\n')


def prompt(x, y, cmd, comment, t, size=22):
    """`$ git ...  # comment` - the section title used everywhere."""
    s = (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{t["ink"]}">'
         f'<tspan fill="{t["be"]}" font-weight="700">$</tspan> <tspan font-weight="700">{esc(cmd)}</tspan>')
    if comment:
        s += f'<tspan fill="{t["muted"]}">  # {esc(comment)}</tspan>'
    return s + '</text>'


def card(x, y, w, h, t, fill=None, rx=14, stroke=None, off=6):
    """Cartoon card: solid offset shadow + outlined body."""
    return (f'<rect x="{x + off}" y="{y + off}" width="{w}" height="{h}" rx="{rx}" fill="{t["shadow"]}" opacity="0.9"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or t["card"]}" '
            f'stroke="{stroke or t["edge"]}" stroke-width="2.5"/>')


def pill(x, y, text, fill, ink, size=15, mono=True, stroke=None, h=None, bold=True):
    h = h or size + 15
    w = w_est(text, size, mono=mono, bold=bold) + 24
    st = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{fill}"{st}/>'
            f'<text x="{x + w / 2:.0f}" y="{y + h / 2 + size * 0.36:.1f}" font-family="{MONO if mono else SANS}" '
            f'font-size="{size}" font-weight="{700 if bold else 400}" fill="{ink}" text-anchor="middle">{esc(text)}</text>'), w


def pop(delay, dy=14, dur=0.35):
    """Opens two groups (close with '</g></g>') that fade + slide their content in once.

    Delays are halved so nothing stays blank for long when a reader scrolls past quickly.
    The content is visible by default and the animation hides it only while it runs, so a viewer
    that doesn't play SVG animation (an app, a link preview) still shows everything.
    """
    delay *= 0.5
    total = delay + dur
    k = f"{delay / total:.3f}"
    timing = f'keyTimes="0;{k};1" dur="{total:.2f}s" fill="freeze" calcMode="spline" keySplines="0 0 1 1;0.2 0.8 0.2 1"'
    return (f'<g><animate attributeName="opacity" values="0;0;1" {timing}/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 {dy};0 {dy};0 0" {timing}/>')


def data_uri(path, mime):
    # LF line endings, so a Windows checkout (autocrlf) builds the same bytes as CI
    data = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return f"data:{mime};base64," + base64.b64encode(data).decode()


def icon(name, theme, x, y, size):
    p = ICONS / f"{name}-{theme}.svg"
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="{data_uri(p, "image/svg+xml")}"/>'


def mono_tile(text, x, y, size, fill, ink, edge):
    """Stand-in icon for tools without a logo (LLM agents, RAG, XGBoost...)."""
    fs = size * (0.36 if len(text) > 2 else 0.44)
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * 0.22:.1f}" fill="{fill}" stroke="{edge}" stroke-width="2"/>'
            f'<text x="{x + size / 2}" y="{y + size / 2 + fs * 0.36:.1f}" font-family="{MONO}" font-size="{fs:.1f}" '
            f'font-weight="800" fill="{ink}" text-anchor="middle">{esc(text)}</text>')


def write(name, content):
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / name).write_text(content, encoding="utf-8")
