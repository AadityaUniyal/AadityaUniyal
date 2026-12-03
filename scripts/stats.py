"""Live GitHub stats card (light + dark), rebuilt by .github/workflows/stats.yml every 6 hours.

    python scripts/stats.py [out_dir]          (default: assets/)

Standard library only. Reads the public contribution calendar and the public repos API;
uses GITHUB_TOKEN when set (the workflow sets it) to avoid the anonymous rate limit.
"""
import json
import os
import re
import sys
import urllib.request
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from theme import MONO, SANS, THEMES, card, close_svg, esc, open_svg, pop, prompt  # noqa: E402

USER = "AadityaUniyal"
UA = {"User-Agent": "profile-stats-card"}


def get(url, api=False):
    headers = dict(UA)
    if api:
        headers["Accept"] = "application/vnd.github+json"
        if os.environ.get("GITHUB_TOKEN"):
            headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
        return r.read().decode("utf-8")


def contributions():
    html = get(f"https://github.com/users/{USER}/contributions")
    cells = {}
    for m in re.finditer(r'<td[^>]*data-date="(\d{4}-\d\d-\d\d)"[^>]*>', html):
        tag = m.group(0)
        cid = re.search(r'id="([^"]+)"', tag).group(1)
        lvl = int(re.search(r'data-level="(\d)"', tag).group(1))
        cells[cid] = [date.fromisoformat(m.group(1)), lvl, 0]
    for m in re.finditer(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]+)</tool-tip>', html):
        if m.group(1) in cells:
            n = re.match(r"\s*([\d,]+) contribution", m.group(2))
            cells[m.group(1)][2] = int(n.group(1).replace(",", "")) if n else 0
    days = sorted(cells.values())
    if len(days) < 300:
        raise SystemExit(f"calendar parse failed: {len(days)} days")
    return days


def streaks(days):
    longest = run = 0
    for _, _, n in days:
        run = run + 1 if n else 0
        longest = max(longest, run)
    cur, i = 0, len(days) - 1
    if days[i][2] == 0:          # today not committed yet: streak still alive from yesterday
        i -= 1
    while i >= 0 and days[i][2]:
        cur += 1
        i -= 1
    return cur, longest


def repos():
    out, page = [], 1
    while True:
        batch = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&page={page}", api=True))
        out += batch
        if len(batch) < 100:
            return [r for r in out if not r.get("fork")]
        page += 1


def card_svg(t, days, rp, now):
    W, H = 1200, 520
    total = sum(n for _, _, n in days)
    cur, longest = streaks(days)
    best = max(days, key=lambda d: d[2])
    stars = sum(r.get("stargazers_count", 0) for r in rp)
    langs = Counter(r["language"] for r in rp if r.get("language"))
    p = [open_svg(W, H, t, "GitHub activity, updated automatically",
                  f"{total} contributions in the last year. Current streak {cur} days, longest {longest} days. "
                  f"Best day {best[2]} contributions on {best[0]:%d %b %Y}. {len(rp)} public repositories, {stars} stars. "
                  f"Updated {now:%d %b %Y %H:%M} UTC.")]
    p.append(prompt(48, 58, "git log --since='1 year ago'", "live", t))
    p.append(f'<circle cx="1158" cy="52" r="6" fill="{t["be"]}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>'
             f'<text x="1142" y="58" font-family="{MONO}" font-size="15" fill="{t["muted"]}" text-anchor="end">updated {now:%d %b %Y, %H:%M} UTC</text>')

    tiles = [(f"{total:,}", "contributions, 1 year", "be"),
             (f"{cur}", "day streak, now", "ai"),
             (f"{longest}", "day longest streak", "main"),
             (f"{best[2]}", f"best day · {best[0]:%d %b}", "pu"),
             (f"{len(rp)}", f"public repos · ★ {stars}", "yl")]
    for i, (big, lab, key) in enumerate(tiles):
        x, y = 48 + i * 226, 86
        p.append(pop(0.15 + i * 0.12))
        p.append(card(x, y, 200, 108, t, off=5))
        p.append(f'<text x="{x + 18}" y="{y + 56}" font-family="{SANS}" font-size="40" font-weight="800" fill="{t[key]}" letter-spacing="-1">{esc(big)}</text>')
        p.append(f'<text x="{x + 18}" y="{y + 86}" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{esc(lab)}</text>')
        p.append('</g></g>')

    # heatmap: columns are weeks, rows are weekdays (Sunday first), same as GitHub
    x0, y0, c, g = 46, 252, 17, 4
    first = days[0][0]
    offset = (first.weekday() + 1) % 7
    alphas = (None, 0.32, 0.55, 0.78, 1.0)
    weeks = {}
    for d, lvl, n in days:
        k = (d - first).days + offset
        weeks.setdefault(k // 7, []).append((k % 7, d, lvl, n))
    seen_month = None
    for wk, cells in sorted(weeks.items()):
        x = x0 + wk * (c + g)
        m = cells[0][1].month
        if m != seen_month and cells[0][1].day <= 7:
            p.append(f'<text x="{x}" y="{y0 - 12}" font-family="{MONO}" font-size="15" fill="{t["muted"]}">{cells[0][1]:%b}</text>')
        seen_month = m
        p.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{0.6 + wk * 0.025:.3f}s" dur="0.3s" fill="freeze"/>')
        for row, d, lvl, n in cells:
            y = y0 + row * (c + g)
            fill = t["grid"] if lvl == 0 else t["be"]
            op = "" if lvl == 0 else f' opacity="{alphas[lvl]}"'
            p.append(f'<rect x="{x}" y="{y}" width="{c}" height="{c}" rx="4" fill="{fill}"{op}><title>{n} on {d:%d %b}</title></rect>')
        p.append('</g>')
    last_row, last_d, _, _ = weeks[max(weeks)][-1]
    lx, ly = x0 + max(weeks) * (c + g), y0 + last_row * (c + g)
    p.append(f'<rect x="{lx - 3}" y="{ly - 3}" width="{c + 6}" height="{c + 6}" rx="6" fill="none" stroke="{t["ai"]}" stroke-width="2.5">'
             f'<animate attributeName="opacity" values="1;0.2;1" dur="1.6s" repeatCount="indefinite"/></rect>')

    # languages (primary language of each public, non-fork repo) + legend
    yb = 430
    top = langs.most_common(5)
    other = sum(langs.values()) - sum(n for _, n in top)
    if other:
        top.append(("other", other))
    total_l = sum(n for _, n in top) or 1
    keys = ("main", "ai", "be", "pu", "yl", "muted")
    p.append(f'<text x="48" y="{yb - 10}" font-family="{MONO}" font-size="15" fill="{t["muted"]}">languages across my repos</text>')
    p.append(f'<clipPath id="bar"><rect x="48" y="{yb}" width="700" height="16" rx="8"/></clipPath><g clip-path="url(#bar)">')
    x = 48.0
    for i, (lang, n) in enumerate(top):
        w = 700 * n / total_l
        p.append(f'<rect x="{x:.1f}" y="{yb}" width="0" height="16" fill="{t[keys[i]]}">'
                 f'<animate attributeName="width" from="0" to="{w + 0.5:.1f}" begin="{2.0 + i * 0.12:.2f}s" dur="0.4s" fill="freeze"/></rect>')
        x += w
    p.append('</g>')
    x = 48
    for i, (lang, n) in enumerate(top):
        label = f"{lang} {round(100 * n / total_l)}%"
        p.append(f'<circle cx="{x + 6}" cy="{yb + 44}" r="6" fill="{t[keys[i]]}"/>'
                 f'<text x="{x + 18}" y="{yb + 50}" font-family="{SANS}" font-size="16" fill="{t["ink"]}">{esc(label)}</text>')
        x += 30 + len(label) * 8.6
    # legend for the heatmap
    lx = 1152 - 5 * 21 - 50
    p.append(f'<text x="{lx - 10}" y="{yb + 13}" font-family="{MONO}" font-size="14" fill="{t["muted"]}" text-anchor="end">less</text>')
    for k in range(5):
        fill = t["grid"] if k == 0 else t["be"]
        op = "" if k == 0 else f' opacity="{alphas[k]}"'
        p.append(f'<rect x="{lx + k * 21}" y="{yb}" width="17" height="17" rx="4" fill="{fill}"{op}/>')
    p.append(f'<text x="{lx + 5 * 21 + 4}" y="{yb + 13}" font-family="{MONO}" font-size="14" fill="{t["muted"]}">more</text>')
    p.append(f'<text x="1152" y="{yb + 50}" font-family="{MONO}" font-size="14" fill="{t["muted"]}" text-anchor="end">refreshes every 6 hours</text>')
    p.append(close_svg(W, H, t))
    return "".join(p)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(parents=True, exist_ok=True)
    days, rp, now = contributions(), repos(), datetime.now(timezone.utc)
    for name, t in THEMES.items():
        (out / f"stats-{name}.svg").write_text(card_svg(t, days, rp, now), encoding="utf-8")
    print(f"stats: {sum(d[2] for d in days)} contributions, {len(rp)} repos -> {out}")


if __name__ == "__main__":
    main()
