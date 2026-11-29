"""Rebuild the "Repositories" section of README.md as a row of repo cards.

Any public repo you own that has the topic `featured` gets a card. Add or
remove the topic on GitHub (repo page > gear next to "About" > Topics) and the
README follows on the next run. Standard library only.
"""
import hashlib
import html
import json
import os
import re
import sys
import textwrap
import urllib.request

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "AnkitGumaste")
TOPIC = os.environ.get("FEATURED_TOPIC", "featured")
TOKEN = os.environ.get("GITHUB_TOKEN")
README = os.environ.get("README_PATH", "README.md")
CARD_DIR = os.environ.get("CARD_DIR", "assets/cards")
START, END = "<!--REPOS:START-->", "<!--REPOS:END-->"

W, H = 480, 132
INK, BLUE = "#0F1626", "#5B8CFF"
LANG_COLORS = {
    "MATLAB": "#E16737", "Verilog": "#B2B7F8", "SystemVerilog": "#DAE1C2", "VHDL": "#ADB2CB",
    "Python": "#3572A5", "Tcl": "#E4CC98", "C": "#8A8A8A", "C++": "#F34B7D",
    "JavaScript": "#F1E05A", "HTML": "#E34C26", "CSS": "#8B5CF6", "Shell": "#89E051",
}


def fetch_repos():
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{OWNER}/repos?per_page=100&type=owner&page={page}"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.load(resp)
        repos += batch
        if len(batch) < 100:
            return repos
        page += 1


def esc(text):
    return html.escape(text, quote=True)


def card_svg(repo):
    name = repo["name"]
    name = name if len(name) <= 38 else name[:37] + "…"
    desc = (repo.get("description") or "").strip()
    lines = textwrap.wrap(desc, 58, max_lines=2, placeholder="…") if desc else []
    lang = repo.get("language")
    color = LANG_COLORS.get(lang, BLUE)
    topics = [t for t in repo.get("topics", []) if t != TOPIC][:3]
    topic_txt = "  ".join("#" + t for t in topics)[:28]
    stars = repo.get("stargazers_count", 0)

    if lines:
        body = "".join(
            f'<text class="d" x="24" y="{62 + 20 * i}">{esc(l)}</text>' for i, l in enumerate(lines)
        )
    else:
        body = '<text class="d dim" x="24" y="62">No description yet</text>'

    foot = ""
    if lang:
        foot += f'<circle cx="29" cy="111" r="5" fill="{color}"/><text class="m" x="40" y="115">{esc(lang)}'
        foot += f"   ★ {stars}</text>" if stars else "</text>"
    elif stars:
        foot += f'<text class="m" x="24" y="115">★ {stars}</text>'
    if topic_txt:
        foot += f'<text class="m dim" x="{W - 22}" y="115" text-anchor="end">{esc(topic_txt)}</text>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(repo["name"])}">
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs>
<style>
.n{{font:700 19px 'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif;fill:#F3F6FF}}
.d{{font:400 14px 'Segoe UI','Inter','Helvetica Neue',Arial,sans-serif;fill:#9AA8CC}}
.m{{font:500 12px 'JetBrains Mono','SF Mono',Consolas,'Liberation Mono',monospace;fill:#C7D2F0}}
.dim{{fill:#6E7BA3}}
</style>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{INK}"/><rect width="5" height="{H}" fill="{color}"/></g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{BLUE}" stroke-opacity=".35"/>
<text class="n" x="24" y="36">{esc(name)}</text>
{body}
{foot}
</svg>'''


def build(repos):
    picked = [r for r in repos if TOPIC in r.get("topics", []) and not r.get("fork") and not r.get("archived")]
    picked.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    files, links = {}, []
    for r in picked:
        svg = card_svg(r)
        fname = f"{r['name']}-{hashlib.sha1(svg.encode()).hexdigest()[:8]}.svg"
        files[fname] = svg
        alt = esc(f"{r['name']}: {(r.get('description') or 'no description yet').strip()}")
        links.append(f'<a href="{esc(r["html_url"])}"><img src="{CARD_DIR}/{fname}" width="49%" alt="{alt}" /></a>')
    return ("\n".join(links) if links else "Repos will show up here soon."), files


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        sys.exit(f"Markers {START} / {END} not found in {README}")
    md, files = build(fetch_repos())

    os.makedirs(CARD_DIR, exist_ok=True)
    for old in os.listdir(CARD_DIR):  # drop cards for repos that are no longer featured or changed
        if old.endswith(".svg") and old not in files:
            os.remove(os.path.join(CARD_DIR, old))
    for fname, svg in files.items():
        with open(os.path.join(CARD_DIR, fname), "w", encoding="utf-8") as f:
            f.write(svg)

    block = f"{START}\n{md}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
