#!/usr/bin/env python3
"""Plain-text copies of the site's docs, for AI assistants and for people.

Reads ai-docs.json (next to this file) and writes, all static:
  - <page>.md beside each listed page: the page's main text as Markdown, with
    absolute links and image URLs, so it can be pasted into any AI chat;
  - llms.txt at the site root: an index in the llmstxt.org shape;
  - one llms-full.txt per section that names one: every page of it, joined.

Needs pandoc (Homebrew). No network, no state. Run from anywhere:
    python3 website/tools/build-ai-docs.py           # write
    python3 website/tools/build-ai-docs.py --check   # exit 1 if a file is stale
    python3 tools/build-ai-docs.py tools/other.json  # another site's config

The same script runs on Seth's other app sites; only ai-docs.json differs.
"""
import html as htmllib
import json
import re
import urllib.parse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# The config: the first argument that ends in .json, else ai-docs.json beside this file.
CFG_PATH = next((Path(a).resolve() for a in sys.argv[1:] if a.endswith(".json")), HERE / "ai-docs.json")
CFG = json.loads(CFG_PATH.read_text())
ROOT = (CFG_PATH.parent / CFG.get("root", "..")).resolve()
BASE = CFG["base"].rstrip("/")

# Cut before conversion: page chrome, the dark twin of each screenshot, the
# copy-for-AI bar itself, and anything a reader of plain text can't use.
STRIP = [
    r"<script\b.*?</script>",
    r"<style\b.*?</style>",
    r"<svg\b.*?</svg>",
    r"<noscript\b.*?</noscript>",
    r"<button\b.*?</button>",
    r'<img\b[^>]*class="shot-dark"[^>]*>',
    r'<div\b[^>]*class="ai-share"[^>]*>.*?</div>',
    r'<aside\b[^>]*class="doc-toc"[^>]*>.*?</aside>',
    r'<a\b[^>]*class="backtop"[^>]*>.*?</a>',
] + CFG.get("strip", [])


def git_date(path: Path) -> str:
    """The last commit date of a page, or today if it has changes not yet committed."""
    rel = str(path)
    dirty = subprocess.run(["git", "status", "--porcelain", "--", rel], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    if not dirty:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
        if d:
            return d
    return subprocess.run(["date", "+%Y-%m-%d"], capture_output=True, text=True).stdout.strip()


def absolute(url: str, page_url: str) -> str:
    """A link or image in the page, made absolute so it works outside the site."""
    url = url.strip()
    if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I):  # https:, mailto:, tel:
        return url
    url = re.sub(r"\?v=\d+$", "", url)
    url = re.sub(r"\?v=\d+#", "#", url)
    if url.startswith("#"):
        return page_url + url
    if url.startswith("/"):
        return BASE + url
    folder = page_url.rsplit("/", 1)[0]
    parts = (folder + "/" + url).split("/")
    out = []
    for p in parts:
        if p == "..":
            out.pop()
        elif p != ".":
            out.append(p)
    return "/".join(out)


def to_markdown(page: dict) -> str:
    src = ROOT / page["file"]
    html = src.read_text()
    m = re.search(r"<main\b[^>]*>(.*)</main>", html, re.S) or re.search(r"<body\b[^>]*>(.*)</body>", html, re.S)
    body = m.group(1)
    for pat in STRIP + page.get("strip", []):
        body = re.sub(pat, "", body, flags=re.S | re.I)
    # Inline tags that touch ("<b>1</b><span>purchase") read as one word in plain text.
    body = re.sub(r"(</(?:b|strong|span|em|i|small)>)(?=<(?:span|b|strong|em|i|small)\b)", r"\1 ", body)
    md = subprocess.run(
        ["pandoc", "-f", "html-native_divs-native_spans", "-t", "gfm-raw_html", "--wrap=none"],
        input=body, capture_output=True, text=True, check=True).stdout
    page_url = BASE + page["url"]
    # The page's own first heading is replaced by the title line below.
    md = re.sub(r"\A(.*?)^# .*?\n", r"\1", md, count=1, flags=re.S | re.M)
    md = re.sub(r"\]\(([^)\s]+)(\s+\"[^\"]*\")?\)",
                lambda x: "](" + absolute(x.group(1), page_url) + (x.group(2) or "") + ")", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    head = [f"# {page['title']}", "",
            f"Source: {page_url} · Updated {git_date(src)} · {CFG['name']}",
            ""]
    if CFG.get("page_note"):
        head += ["> " + CFG["page_note"], ""]
    return "\n".join(head) + "\n" + md + "\n"


def md_path(page: dict) -> Path:
    return ROOT / re.sub(r"\.html$", ".md", page["file"])


def md_url(page: dict) -> str:
    return BASE + "/" + re.sub(r"\.html$", ".md", page["file"])


SHARE = re.compile(r"<!-- ai-share -->.*?<!-- /ai-share -->", re.S)
ALT = re.compile(r'<link rel="alternate" type="text/markdown"[^>]*>')


def share_bar(page: dict) -> str:
    """The Copy for AI bar each page carries between its ai-share markers.

    Copy for AI fetches the page's own .md (same site) into the clipboard; Open in
    Claude only carries the page's public URL in the prompt, never anything of the
    reader's. No cookies, no third-party script."""
    md = md_url(page)
    rel = urllib.parse.urlparse(md).path          # site-absolute: /redsynth/how.md
    llms = urllib.parse.urlparse(BASE).path + "/llms.txt"
    prompt = CFG["prompt"].format(md=md, title=page["title"], name=CFG["name"])
    claude = "https://claude.ai/new?q=" + urllib.parse.quote(prompt, safe="")
    e = htmllib.escape
    return ('<!-- ai-share --><div class="ai-share" data-md="' + e(rel) + '">'
            '<span class="ai-share-h">' + e(CFG.get("bar_label", "Ask an AI about this page")) + '</span>'
            '<button type="button" class="ai-btn primary" data-copy-ai>Copy for AI</button>'
            '<a class="ai-btn" href="' + e(claude) + '" target="_blank" rel="noopener">Open in Claude</a>'
            '<a class="ai-link" href="' + e(rel) + '">Markdown</a>'
            '<a class="ai-link" href="' + e(llms) + '">llms.txt</a>'
            '<a class="ai-link" href="' + e(CFG["how_url"]) + '">How this works</a>'
            '</div><!-- /ai-share -->')


def llms_txt(sections) -> str:
    out = [f"# {CFG['name']}", "", "> " + CFG["summary"], ""]
    out += CFG.get("facts", [])
    if CFG.get("facts"):
        out.append("")
    for s in sections:
        out += [f"## {s['title']}", ""]
        if s.get("full"):
            out.append(f"- [Everything in this section, one file]({BASE}/{s['full']}): "
                       f"all {len(s.get('pages', []))} pages below, joined")
        for p in s.get("pages", []):
            out.append(f"- [{p['title']}]({md_url(p)}): {p['desc']}")
        for l in s.get("links", []):
            out.append(f"- [{l['title']}]({l['url'] if l['url'].startswith('http') else BASE + l['url']}): {l['desc']}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def full_txt(section, mds) -> str:
    head = [f"# {CFG['name']}: {section['title']} (all pages)", "",
            "> " + CFG["summary"], "",
            f"Index of every page: {BASE}/llms.txt", ""]
    return "\n".join(head) + "\n" + "\n\n---\n\n".join(mds) + "\n"


def main() -> int:
    if CFG_PATH.name == "ai-docs-wattbench.json":
        raise SystemExit('MOVED 2026-12-24: the WattBench pages now live in the thewattbench-site repo (thewattbench.com) and the Wildcat Mesh pages in wildcatmesh-site (wildcatmesh.com). The .html files here only forward to the new addresses, and this script would overwrite them. Change the new repos instead.')
    check = "--check" in sys.argv
    files = {}
    missing = []
    sections = CFG["sections"]
    for s in sections:
        mds = []
        for p in s.get("pages", []):
            if not (ROOT / p["file"]).exists():
                print("missing: " + p["file"])
                missing.append(p)
                continue
            md = to_markdown(p)
            files[md_path(p)] = md
            mds.append(md.strip())
        if s.get("full"):
            files[ROOT / s["full"]] = full_txt(s, mds)
    files[ROOT / "llms.txt"] = llms_txt(sections)

    # Refresh the bar in every page that carries the markers (put them in by hand once).
    for s in sections:
        for p in s.get("pages", []):
            src = ROOT / p["file"]
            if not src.exists():
                continue
            html = files.get(src, src.read_text())
            if SHARE.search(html):
                html = SHARE.sub(lambda _: share_bar(p), html, count=1)
                # The page names its Markdown twin, for tools that look for one.
                alt = '<link rel="alternate" type="text/markdown" href="' + md_url(p) + '" />'
                if ALT.search(html):
                    html = ALT.sub(alt, html, count=1)
                elif re.search(r'<link rel="canonical"', html):
                    html = re.sub(r'(\n(\s*)<link rel="canonical"[^>]*>)', lambda m: m.group(1) + "\n" + m.group(2) + alt, html, count=1)
                else:  # a page with no canonical link: just before </head>
                    html = html.replace("</head>", alt + "</head>", 1)
                files[src] = html

    stale = []
    for path, text in files.items():
        old = path.read_text() if path.exists() else None
        if old != text:
            stale.append(path)
            if not check:
                path.write_text(text)
    words = sum(len(t.split()) for p, t in files.items() if p.name.endswith("full.txt"))
    for path in stale:
        print(("stale: " if check else "wrote: ") + str(path.relative_to(ROOT)))
    print(f"{len(files)} files, {len(stale)} {'stale' if check else 'changed'}; "
          f"llms-full files hold {words:,} words")
    return 1 if (missing or (check and stale)) else 0


if __name__ == "__main__":
    sys.exit(main())
