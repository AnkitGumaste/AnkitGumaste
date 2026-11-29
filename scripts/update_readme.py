"""Rebuild the "Repositories" section of README.md.

Any public repo you own that has the topic `featured` is shown. Add or remove
the topic on GitHub (repo page > the gear next to "About" > Topics) and the
README follows on the next run. Standard library only.
"""
import html
import json
import os
import re
import sys
import urllib.request

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "AnkitGumaste")
TOPIC = os.environ.get("FEATURED_TOPIC", "featured")
TOKEN = os.environ.get("GITHUB_TOKEN")
README = os.environ.get("README_PATH", "README.md")
START, END = "<!--REPOS:START-->", "<!--REPOS:END-->"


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


def card(repo):
    name = html.escape(repo["name"])
    desc = html.escape(repo.get("description") or "No description yet.")
    bits = []
    if repo.get("language"):
        bits.append(f"`{repo['language']}`")
    bits += [f"`{t}`" for t in repo.get("topics", []) if t != TOPIC]
    stars = repo.get("stargazers_count", 0)
    if stars:
        bits.append(f"★ {stars}")
    meta = " ".join(bits)
    return (
        f'<td width="50%" valign="top">\n\n'
        f'**[{name}]({repo["html_url"]})**\n'
        f"<br/>{desc}\n"
        + (f"<br/>{meta}\n" if meta else "")
        + "\n</td>"
    )


def render(repos):
    picked = [r for r in repos if TOPIC in r.get("topics", []) and not r.get("fork") and not r.get("archived")]
    picked.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    if not picked:
        return "Repos will show up here soon."
    cells = [card(r) for r in picked]
    if len(cells) % 2:  # a lone last card spans the full row instead of leaving an empty bordered cell
        cells[-1] = cells[-1].replace('<td width="50%"', '<td colspan="2"', 1)
    rows, i = [], 0
    while i < len(cells):
        n = 1 if 'colspan="2"' in cells[i] else 2
        rows.append("<tr>\n" + "\n".join(cells[i:i + n]) + "\n</tr>")
        i += n
    return '<table width="100%">\n' + "\n".join(rows) + "\n</table>"


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        sys.exit(f"Markers {START} / {END} not found in {README}")
    block = f"{START}\n{render(fetch_repos())}\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print("README updated")
    else:
        print("No changes")


if __name__ == "__main__":
    main()
