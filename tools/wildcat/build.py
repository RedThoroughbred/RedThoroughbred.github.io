#!/usr/bin/env python3
"""Builds the Wildcat Mesh help pages: How-To, Troubleshooting, the chaptered guide and the glossary.

    python3 tools/wildcat/build.py            build, then check every link and anchor
    python3 tools/wildcat/build.py --check    check only (no files written)

Sources are the small text files in tools/wildcat/src/ (format: see README.md there).
Output goes into wildcat/. Standard library only.

Every link the build writes is relative, so the pages work at /wildcat/ on github.io and
at the root of a domain. Only the canonical and social-card URLs are absolute: change BASE
(or set WILDCAT_BASE) when the site moves.
"""
from __future__ import annotations
import html, json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
OUT = REPO / "wildcat"
SRC = HERE / "src"
BASE = os.environ.get("WILDCAT_BASE", "https://redthoroughbred.github.io/wildcat").rstrip("/")
STORE = "https://apps.apple.com/app/apple-store/id6816781840?pt=118946621&ct=site&mt=8"
MAIL = "redthoroughbreds@gmail.com"
CSS_V = "6"

NETS = {"mt": "Meshtastic", "mc": "MeshCore", "rn": "RNode"}
TOPICS = ["Connect", "Chat", "Games", "Nodes", "Fix"]
errors: list[str] = []


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def plain(h: str) -> str:
    """Tags out, entities decoded, whitespace folded."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


# ------------------------------------------------------------------ the little markup
def inline(s: str) -> str:
    """**UI name** (checked against the app), __lead-in__ (bold, not checked), *emphasis*, `code`, [text](link)."""
    out, pos = [], 0
    pat = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|`(.+?)`|\[([^\]]+)\]\(([^)\s]+)\)|__(.+?)__")
    for m in pat.finditer(s):
        out.append(esc(s[pos:m.start()]))
        if m.group(6) is not None:
            out.append(f'<b class="lead">{esc(m.group(6))}</b>')
        elif m.group(1) is not None:
            out.append(f"<strong>{esc(m.group(1))}</strong>")
        elif m.group(2) is not None:
            out.append(f"<em>{esc(m.group(2))}</em>")
        elif m.group(3) is not None:
            out.append(f"<code>{esc(m.group(3))}</code>")
        else:
            href = m.group(5)
            ext = ' class="ext" target="_blank" rel="noopener"' if href.startswith("http") else ""
            out.append(f'<a href="{esc(href)}"{ext}>{esc(m.group(4))}</a>')
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", plain(s).lower()).strip("-")


def render(body: str) -> str:
    """Line-based markup:
       ## Heading {#id}        ### Heading
       1. step                 (a run of numbered lines is one steps list; two-space-indented
                                lines under a step continue it)
       - item                  bullet list
       !see text               "What you'll see" box       !tip / !warn   callouts
       ? Question              then the answer lines until a blank line: one FAQ entry
       term :: meaning         a run makes a terms list
       ![alt](src "caption")   a run makes a row of phone pictures
       | a | b |               table rows; the first row is the header
       <raw html>              passed through
    """
    lines = body.strip("\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    def run(test):
        nonlocal i
        got = []
        while i < n and test(lines[i]):
            got.append(lines[i])
            i += 1
        return got

    while i < n:
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("<"):
            out.append("\n".join(run(lambda l: l.strip() != "")))
        elif ln.startswith("## ") or ln.startswith("### "):
            lvl = 2 if ln.startswith("## ") else 3
            t = ln[lvl + 1:].strip()
            m = re.search(r"\s*\{#([a-z0-9-]+)\}$", t)
            hid = m.group(1) if m else slugify(t)
            if m:
                t = t[:m.start()]
            out.append(f'<h{lvl} id="{hid}">{inline(t)}</h{lvl}>')
            i += 1
        elif re.match(r"\d+\. ", ln):
            items = []
            while i < n and (re.match(r"\d+\. ", lines[i]) or (lines[i].startswith("  ") and items)):
                if re.match(r"\d+\. ", lines[i]):
                    items.append([re.sub(r"^\d+\. ", "", lines[i])])
                else:
                    items[-1].append(lines[i].strip())
                i += 1
            lis = []
            for it in items:
                extra = "".join(f'<span class="sub">{inline(x)}</span>' for x in it[1:])
                lis.append(f"<li>{inline(it[0])}{extra}</li>")
            out.append('<ol class="steps">' + "".join(lis) + "</ol>")
        elif ln.startswith("- "):
            got = run(lambda l: l.startswith("- "))
            out.append("<ul>" + "".join(f"<li>{inline(g[2:])}</li>" for g in got) + "</ul>")
        elif ln.startswith("!see ") or ln.startswith("!tip ") or ln.startswith("!warn "):
            kind, text = ln[1:].split(" ", 1)
            out.append(f'<div class="{kind}">{inline(text)}</div>')
            i += 1
        elif ln.startswith("? "):
            qs = []
            while i < n and lines[i].startswith("? "):
                q = lines[i][2:].strip()
                i += 1
                ans = run(lambda l: l.strip() != "" and not l.startswith("? ") and not l.startswith("## "))
                while i < n and not lines[i].strip():
                    i += 1
                qs.append((q, ans))
            block = []
            for q, ans in qs:
                paras = "".join(f"<p>{inline(a)}</p>" for a in ans)
                block.append(f"<details><summary>{inline(q)}</summary>{paras}</details>")
            out.append('<div class="faq">' + "".join(block) + "</div>")
        elif " :: " in ln:
            got = run(lambda l: " :: " in l)
            rows = []
            for g in got:
                k, v = g.split(" :: ", 1)
                rows.append(f"<div><dt>{inline(k)}</dt><dd>{inline(v)}</dd></div>")
            out.append('<dl class="terms">' + "".join(rows) + "</dl>")
        elif ln.startswith("!["):
            got = run(lambda l: l.startswith("!["))
            figs = []
            for g in got:
                m = re.match(r'!\[(.*?)\]\((\S+)(?:\s+"(.*)")?\)', g)
                if not m:
                    errors.append(f"bad picture line: {g}")
                    continue
                cap = f"<figcaption>{inline(m.group(3))}</figcaption>" if m.group(3) else ""
                figs.append(f'<figure><img src="{esc(m.group(2))}" alt="{esc(m.group(1))}" loading="lazy"{img_size(m.group(2))}>{cap}</figure>')
            out.append('<div class="shots-row">' + "".join(figs) + "</div>")
        elif ln.startswith("|"):
            got = run(lambda l: l.startswith("|"))
            rows = [[c.strip() for c in g.strip().strip("|").split("|")] for g in got]
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
            out.append(f'<div class="tablewrap"><table class="t"><thead><tr>{head}</tr></thead><tbody>{trs}</tbody></table></div>')
        else:
            got = run(lambda l: l.strip() != "" and not re.match(r"(## |### |\d+\. |- |!|\? |\||<)", l) and " :: " not in l)
            out.append("<p>" + inline(" ".join(g.strip() for g in got)) + "</p>")
    return "\n".join(out)


def img_size(src: str) -> str:
    p = OUT / src.lstrip("/")
    if not p.exists():
        return ""
    try:
        d = p.read_bytes()
        if d[:8] == b"\x89PNG\r\n\x1a\n":
            w, h = int.from_bytes(d[16:20], "big"), int.from_bytes(d[20:24], "big")
            return f' width="{w}" height="{h}"'
        if d[:2] == b"\xff\xd8":
            i = 2
            while i < len(d):
                if d[i] != 0xFF:
                    i += 1
                    continue
                mk = d[i + 1]
                if mk in (0xC0, 0xC1, 0xC2):
                    h, w = int.from_bytes(d[i + 5:i + 7], "big"), int.from_bytes(d[i + 7:i + 9], "big")
                    return f' width="{w}" height="{h}"'
                i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    except Exception:
        pass
    return ""


# ------------------------------------------------------------------ sources
class Page:
    def __init__(self, path: Path, kind: str):
        raw = path.read_text()
        headtxt, _, body = raw.partition("\n---\n")
        self.meta: dict[str, str] = {}
        for ln in headtxt.split("\n"):
            if ":" in ln:
                k, v = ln.split(":", 1)
                self.meta[k.strip()] = v.strip()
        self.kind = kind
        self.slug = path.stem
        self.srcbody = body
        self.body = render(body)
        for need in ("title", "desc"):
            if need not in self.meta:
                errors.append(f"{path.name}: no {need}")
        self.title = self.meta.get("title", self.slug)
        self.desc = self.meta.get("desc", "")
        self.answer = self.meta.get("answer", "")
        self.nets = [x for x in self.meta.get("nets", "").split() if x]
        self.topic = self.meta.get("topic", "")
        self.order = int(self.meta.get("order", "500"))
        self.url = {"howto": f"/how-to/{self.slug}.html", "fix": f"/fix/{self.slug}.html",
                    "guide": f"/guide/{self.slug}.html"}.get(kind, f"/{self.slug}.html")
        for x in self.nets:
            if x not in NETS:
                errors.append(f"{path.name}: unknown network {x}")
        if kind == "howto" and self.topic not in TOPICS:
            errors.append(f"{path.name}: topic must be one of {TOPICS}")
        if len(self.desc) > 165:
            errors.append(f"{path.name}: description is {len(self.desc)} characters (165 at most)")


def load(kind: str, folder: str) -> list[Page]:
    pages = [Page(p, kind) for p in sorted((SRC / folder).glob("*.txt"))]
    pages.sort(key=lambda p: (p.order, p.slug))
    return pages


# ------------------------------------------------------------------ the frame
def rel(frm: str, to: str) -> str:
    """A site path (/how-to/x.html) as a link relative to the page at `frm`."""
    if re.match(r"(https?:|mailto:|#)", to):
        return to
    to_path, sep, frag = to.partition("#")
    depth = frm.strip("/").count("/")
    up = "../" * depth
    if to_path == "/":
        t = up or "./"
    else:
        t = up + to_path.lstrip("/")
    return t + (sep + frag if sep else "")


def relink(frm: str, page_html: str) -> str:
    """Every href and src that starts with / becomes relative to this page."""
    def fix(m):
        return f'{m.group(1)}="{rel(frm, m.group(2))}"'
    return re.sub(r'\b(href|src|poster)="(/[^"]*)"', fix, page_html)


NAV = [("/", "Home"), ("/how-to/", "How-To"), ("/guide/", "Guide"), ("/fix/", "Fix it"), ("/glossary.html", "Words")]


def header(path: str) -> str:
    def cur(href):
        on = path == href or (href != "/" and path.startswith(href)) or (href == "/guide/" and path == "/guide.html")
        return ' aria-current="page"' if on else ""
    links = "".join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    return (f'<header class="top"><a class="brand" href="/"><img src="/assets/icon.png" alt="" width="32" height="32">'
            f'<span>Wildcat Mesh</span></a><nav aria-label="Site">{links}</nav></header>')


FOOTER = f"""<footer>
<nav class="links" aria-label="Footer"><a href="/">Home</a><a href="{STORE}">App Store</a><a href="/how-to/">How-To</a><a href="/guide/">User guide</a><a href="/fix/">Troubleshooting</a><a href="/glossary.html">Mesh words</a><a href="/privacy.html">Privacy policy</a><a href="/#source">Source code</a><a href="mailto:{MAIL}?subject=Wildcat%20Mesh%20support">Support</a></nav>
<p class="made">Made by <a href="https://getwithit.io">Seth Egger</a>, an independent developer in Kentucky. Wildcat Mesh is not affiliated with or endorsed by Meshtastic LLC, the Meshtastic project or the MeshCore project.</p>
<p class="official">Official project sites: <a class="ext" href="https://meshtastic.org/" target="_blank" rel="noopener"><span class="dot mt" aria-hidden="true"></span>Meshtastic</a> <a class="ext" href="https://meshcore.io/" target="_blank" rel="noopener"><span class="dot mc" aria-hidden="true"></span>MeshCore</a> <a class="ext" href="https://reticulum.network/" target="_blank" rel="noopener"><span class="dot rt" aria-hidden="true"></span>Reticulum</a></p>
<p class="made">Meshtastic® is a registered trademark of Meshtastic LLC. Wildcat Mesh is not affiliated with Meshtastic LLC or the MeshCore project. Meshtastic software components are released under various licenses, see GitHub for details. No warranty is provided - use at your own risk.</p>
<p>Apple, the Apple logo and iPhone are trademarks of Apple Inc., registered in the U.S. and other countries and regions. App Store is a service mark of Apple Inc.</p>
<p>© 2026 Seth Egger</p>
</footer>"""


def frame(path: str, title: str, desc: str, main: str, ld: list | None = None, og_type="article",
          image="/assets/og-image.png", scripts="") -> str:
    canon = BASE + ("/" if path == "/" else path)
    canon = re.sub(r"/index\.html$", "/", canon)
    ldtxt = ""
    if ld:
        ldtxt = '<script type="application/ld+json">' + json.dumps(
            {"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    full_title = title if "Wildcat Mesh" in title else f"{title} · Wildcat Mesh"
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#09090b" media="(prefers-color-scheme: dark)"><meta name="theme-color" content="#f7f6f2" media="(prefers-color-scheme: light)">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Wildcat Mesh">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id=6816781840">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/assets/icon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/styles.css?v={CSS_V}"><link rel="stylesheet" href="/docs.css?v={CSS_V}">
{ldtxt}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
{header(path)}
<main id="main">
{main}
</main>
{FOOTER}
</div>{scripts}</body></html>
"""
    return relink(path, page)


written: dict[str, str] = {}


def emit(path: str, text: str):
    written[path] = text


# ------------------------------------------------------------------ parts
def netpills(nets: list[str]) -> str:
    cls = {"mt": "mt", "mc": "mc", "rn": "rt"}
    return "".join(f'<span class="net-pill {cls[x]}"><i></i>{NETS[x]}</span>' for x in nets)


def crumbs(items: list[tuple[str, str]]) -> str:
    bits = []
    for href, text in items:
        bits.append(f'<a href="{href}">{esc(text)}</a>' if href else f'<span aria-current="page">{esc(text)}</span>')
    return '<nav class="crumbs" aria-label="You are here">' + '<span class="sep">/</span>'.join(bits) + "</nav>"


def crumb_ld(items: list[tuple[str, str]], path: str) -> dict:
    els = []
    for n, (href, text) in enumerate(items, 1):
        url = BASE + (href if href else path)
        els.append({"@type": "ListItem", "position": n, "name": text, "item": re.sub(r"/index\.html$", "/", url)})
    return {"@type": "BreadcrumbList", "itemListElement": els}


def steps_of(body: str) -> list[str]:
    m = re.search(r'<ol class="steps">(.*?)</ol>', body, re.S)
    return [plain(x) for x in re.findall(r"<li>(.*?)</li>", m.group(1), re.S)] if m else []


def faq_of(body: str) -> list[tuple[str, str]]:
    return [(plain(q), plain(a)) for q, a in re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", body, re.S)]


def faq_ld(pairs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def hero_figure(p: Page) -> str:
    img = p.meta.get("img")
    if not img:
        return ""
    src, _, rest = img.partition("|")
    alt, _, cap = rest.partition("|")
    src = src.strip()
    if not (OUT / src.lstrip("/")).exists():
        errors.append(f"{p.slug}: picture {src} is missing")
    capt = f"<figcaption>{inline(cap.strip())}</figcaption>" if cap.strip() else ""
    return f'<figure class="shot"><img class="phone" src="{src}" alt="{esc(alt.strip())}"{img_size(src)}>{capt}</figure>'


def prevnext(prev: Page | None, nxt: Page | None, up: tuple[str, str]) -> str:
    a = f'<a class="pn prev" href="{prev.url}"><span>Before</span>{esc(prev.title)}</a>' if prev else '<span class="pn none"></span>'
    b = f'<a class="pn next" href="{nxt.url}"><span>Next</span>{esc(nxt.title)}</a>' if nxt else '<span class="pn none"></span>'
    return f'<nav class="prevnext" aria-label="More pages">{a}{b}</nav>'


def related(p: Page, by_slug: dict[str, Page]) -> str:
    want = p.meta.get("related", "").split()
    if not want:
        return ""
    links = []
    for w in want:
        t = by_slug.get(w)
        if not t:
            errors.append(f"{p.slug}: related page {w} does not exist")
            continue
        links.append(f'<li><a href="{t.url}"><span class="kind">{ {"howto": "How-To", "fix": "Fix", "guide": "Guide"}.get(t.kind, "") }</span>{esc(t.title)}</a></li>')
    return '<section class="related"><h2 id="related">Related</h2><ul class="rel">' + "".join(links) + "</ul></section>"


GETBAND = f"""<aside class="getband"><img src="/assets/icon.png" alt="" width="44" height="44" loading="lazy"><p><b>Wildcat Mesh is free on the App Store.</b> No account, no ads. No radio yet? <a href="/how-to/try-without-a-radio.html">Practice mode</a> lets you try it first.</p><a class="badge" href="{STORE}"><img src="/assets/badge-black.svg" alt="Download on the App Store" width="120" height="40" loading="lazy"></a></aside>"""

VERSION_NOTE = '<p class="asof">Checked against Wildcat Mesh 2.0.1 for iPhone. Button and screen names are written as they appear in the app.</p>'


# ------------------------------------------------------------------ page kinds
def build_task(p: Page, pages: list[Page], by_slug: dict[str, Page]):
    is_fix = p.kind == "fix"
    idx = pages.index(p)
    same = [x for x in pages if x.topic == p.topic] if not is_fix else pages
    k = same.index(p)
    prev = same[k - 1] if k > 0 else None
    nxt = same[k + 1] if k + 1 < len(same) else None
    home = ("/fix/", "Troubleshooting") if is_fix else ("/how-to/", "How-To")
    trail = [("/", "Wildcat Mesh"), home, ("", p.title)]
    tag = f'<span class="topic-pill">{esc(p.topic)}</span>' if p.topic else ""
    needs = p.meta.get("needs", "")
    needs_html = f'<p class="needs"><b>You need</b>{inline(needs)}</p>' if needs else ""
    fig = hero_figure(p)
    answer = f'<p class="answer">{inline(p.answer)}</p>' if p.answer else ""
    main = f"""<article class="task{' has-shot' if fig else ''}">
{crumbs(trail)}
<header class="task-head">
<p class="pills">{tag}{netpills(p.nets)}</p>
<h1>{esc(p.title)}</h1>
{answer}
{needs_html}
</header>
<div class="task-grid">
<div class="task-body">
{p.body}
{related(p, by_slug)}
</div>
{fig}
</div>
{VERSION_NOTE}
{prevnext(prev, nxt, home)}
{GETBAND}
</article>"""
    ld: list = [crumb_ld(trail, p.url)]
    steps = steps_of(p.body)
    if steps and not is_fix:
        how = {"@type": "HowTo", "name": p.title, "description": plain(inline(p.answer)) or p.desc,
               "step": [{"@type": "HowToStep", "position": n, "text": s} for n, s in enumerate(steps, 1)]}
        if p.meta.get("img"):
            how["image"] = BASE + p.meta["img"].split("|")[0].strip()
        ld.append(how)
    pairs = faq_of(p.body)
    if is_fix and p.answer:
        pairs = [(p.title, plain(inline(p.answer)))] + pairs
    if pairs:
        ld.append(faq_ld(pairs))
    emit(p.url, frame(p.url, p.title, p.desc, main, ld))


def row(p: Page, n: int) -> str:
    nets = " ".join(p.nets) or "all"
    dots = "".join(f'<i class="{ {"mt": "mt", "mc": "mc", "rn": "rt"}[x] }" title="{NETS[x]}"></i>' for x in p.nets)
    words = esc(" ".join([p.title, p.answer, p.meta.get("keys", ""), p.topic, " ".join(NETS[x] for x in p.nets)]).lower())
    return (f'<li data-nets="{nets}" data-topic="{esc(p.topic)}" data-words="{words}"><a href="{p.url}">'
            f'<span class="no">{n:02d}</span><span class="what"><b>{esc(p.title)}</b>'
            f'<span class="one">{inline(p.meta.get("one", p.answer))}</span></span>'
            f'<span class="tags"><span class="dots">{dots}</span><span class="tp">{esc(p.topic)}</span></span></a></li>')


INDEX_JS = """<script>
(function(){
  var q=document.getElementById('q'),rows=[].slice.call(document.querySelectorAll('.index-list li')),
      net='all',topic='all',count=document.getElementById('count'),none=document.getElementById('none');
  function apply(){
    var words=(q.value||'').toLowerCase().split(/\\s+/).filter(Boolean),shown=0;
    rows.forEach(function(r){
      var okN=net==='all'||r.dataset.nets==='all'||r.dataset.nets.split(' ').indexOf(net)>=0,
          okT=topic==='all'||r.dataset.topic===topic,
          okQ=words.every(function(w){return r.dataset.words.indexOf(w)>=0});
      r.hidden=!(okN&&okT&&okQ); if(!r.hidden)shown++;
    });
    document.querySelectorAll('.index-group').forEach(function(g){g.hidden=!g.querySelector('li:not([hidden])')});
    count.textContent=shown+(shown===1?' page':' pages'); none.hidden=shown>0;
  }
  document.querySelectorAll('.chip').forEach(function(b){b.addEventListener('click',function(){
    var set=b.dataset.set,val=b.dataset.val;
    if(set==='net')net=val;else topic=val;
    document.querySelectorAll('.chip[data-set="'+set+'"]').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    apply();
  })});
  q.addEventListener('input',apply);
  var h=new URLSearchParams(location.search);
  if(h.get('q')){q.value=h.get('q')}
  apply();
})();
</script>"""


def build_howto_index(howtos: list[Page], fixes: list[Page]):
    path = "/how-to/index.html"
    groups = []
    n = 0
    for t in TOPICS:
        items = [p for p in howtos if p.topic == t]
        lis = []
        for p in items:
            n += 1
            lis.append(row(p, n))
        if t == "Fix":
            for p in fixes:
                n += 1
                q = Page.__new__(Page)
                q.__dict__.update(p.__dict__)
                q.topic = "Fix"
                lis.append(row(q, n))
        if lis:
            groups.append(f'<section class="index-group" id="{t.lower()}"><h2><span class="no">{len(lis):02d}</span>{t}</h2><ol class="index-list">' + "".join(lis) + "</ol></section>")
    total = n
    netchips = '<button class="chip" data-set="net" data-val="all" aria-pressed="true">All radios</button>' + "".join(
        f'<button class="chip {c}" data-set="net" data-val="{k}" aria-pressed="false"><i></i>{v}</button>'
        for k, v, c in (("mt", "Meshtastic", "mt"), ("mc", "MeshCore", "mc"), ("rn", "RNode", "rt")))
    topchips = '<button class="chip" data-set="topic" data-val="all" aria-pressed="true">Everything</button>' + "".join(
        f'<button class="chip" data-set="topic" data-val="{t}" aria-pressed="false">{t}</button>' for t in TOPICS)
    main = f"""<div class="doc index-head">
{crumbs([("/", "Wildcat Mesh"), ("", "How-To")])}
<h1>How do I…?</h1>
<p class="lede">One task per page, the answer first, then every tap in order. {total} pages, each checked against the app as it ships today.</p>
<div class="finder" role="search">
<label class="vh" for="q">Search the how-tos</label>
<input id="q" type="search" placeholder="Search: region, fox, PIN, repeater…" autocomplete="off">
<div class="chiprow" aria-label="Radio">{netchips}</div>
<div class="chiprow" aria-label="Topic">{topchips}</div>
<p class="count" aria-live="polite"><span id="count">{total} pages</span></p>
</div>
</div>
{''.join(groups)}
<p id="none" class="none" hidden>Nothing matches. Try one word, or read the <a href="/guide/">guide</a>.</p>
{GETBAND}"""
    trail = [("/", "Wildcat Mesh"), ("", "How-To")]
    ld = [crumb_ld(trail, "/how-to/"),
          {"@type": "ItemList", "name": "Wildcat Mesh how-tos", "itemListElement": [
              {"@type": "ListItem", "position": i, "name": p.title, "url": BASE + p.url} for i, p in enumerate(howtos + fixes, 1)]}]
    emit(path, frame(path, "Wildcat Mesh How-To: every task, step by step",
                     "Step-by-step answers for Wildcat Mesh on iPhone: connect Meshtastic, MeshCore and RNode radios, chat, bridge networks, run a Fox Hunt and fix problems.",
                     main, ld, og_type="website", scripts=INDEX_JS))


def build_fix_index(fixes: list[Page]):
    path = "/fix/index.html"
    lis = "".join(row(p, n) for n, p in enumerate(fixes, 1))
    main = f"""<div class="doc index-head">
{crumbs([("/", "Wildcat Mesh"), ("", "Troubleshooting")])}
<h1>Something isn't working</h1>
<p class="lede">Find the line that matches what you see. Each page starts with the most likely cause, then the checks in order, and quotes the app's own messages.</p>
</div>
<section class="index-group"><ol class="index-list">{lis}</ol></section>
<div class="tip">Still stuck? Email <a href="mailto:{MAIL}?subject=Wildcat%20Mesh%20support">{MAIL}</a> with your iPhone model, iOS version, and which radio and firmware you use.</div>
{GETBAND}"""
    trail = [("/", "Wildcat Mesh"), ("", "Troubleshooting")]
    emit(path, frame(path, "Wildcat Mesh troubleshooting: fix connection, message and game problems",
                     "Radio not found, pairing fails, messages not delivered, wrong region, no GPS, a game invite that never arrives: the likely cause and the checks, in order.",
                     main, [crumb_ld(trail, "/fix/")], og_type="website"))


def toc_of(body: str) -> str:
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    if len(hs) < 3:
        return ""
    return '<ul class="toc">' + "".join(f'<li><a href="#{i}">{plain(t)}</a></li>' for i, t in hs) + "</ul>"


def build_guide(chapters: list[Page], by_slug: dict[str, Page]):
    for n, p in enumerate(chapters):
        prev = chapters[n - 1] if n else None
        nxt = chapters[n + 1] if n + 1 < len(chapters) else None
        trail = [("/", "Wildcat Mesh"), ("/guide/", "Guide"), ("", p.title)]
        side = "".join(
            f'<li{" class=on" if c is p else ""}><a href="{c.url}"><span class="no">{i:02d}</span>{esc(c.meta.get("short", c.title))}</a></li>'
            for i, c in enumerate(chapters, 1))
        main = f"""<article class="chapter-page">
{crumbs(trail)}
<div class="chap-grid">
<nav class="chap-nav" aria-label="Chapters"><details><summary>Chapter {n + 1} of {len(chapters)}</summary><ol>{side}</ol></details></nav>
<div class="chap-body">
<p class="label"><span class="no">{n + 1:02d}</span>{esc(p.meta.get("short", p.title))}</p>
<h1>{esc(p.title)}</h1>
<p class="lede">{inline(p.answer)}</p>
{toc_of(p.body)}
{p.body}
{related(p, by_slug)}
{VERSION_NOTE}
{prevnext(prev, nxt, ("/guide/", "Guide"))}
</div>
</div>
</article>
{GETBAND}"""
        ld = [crumb_ld(trail, p.url),
              {"@type": "TechArticle", "headline": p.title, "description": p.desc, "isPartOf": {"@type": "CreativeWork", "name": "Wildcat Mesh user guide", "url": BASE + "/guide/"}}]
        emit(p.url, frame(p.url, p.title, p.desc, main, ld))
    rows = "".join(
        f'<li><a href="{c.url}"><span class="no">{i:02d}</span><span class="what"><b>{esc(c.title)}</b><span class="one">{inline(c.answer)}</span></span></a></li>'
        for i, c in enumerate(chapters, 1))
    main = f"""<div class="doc index-head">
{crumbs([("/", "Wildcat Mesh"), ("", "Guide")])}
<h1>Wildcat Mesh user guide</h1>
<p class="lede">The whole app in {len(chapters)} chapters, for iPhone (iOS 17 or later). Read it in order, or jump in. A shorter copy is built into the app and works offline: tap <strong>?</strong> on the Play tab, or open <strong>≡</strong> and choose <strong>Guide</strong>.</p>
<p class="muted">In a hurry? The <a href="/how-to/">How-To pages</a> answer one task each. Something broken? <a href="/fix/">Troubleshooting</a>.</p>
</div>
<section class="index-group"><ol class="index-list chapters">{rows}</ol></section>
{GETBAND}"""
    trail = [("/", "Wildcat Mesh"), ("", "Guide")]
    emit("/guide/index.html", frame("/guide/index.html", "Wildcat Mesh user guide",
                                    "The Wildcat Mesh guide in chapters: connecting Meshtastic, MeshCore and RNode radios, messages, the bridge, Fox Hunt, Geo Gifts, repeaters and safety.",
                                    main, [crumb_ld(trail, "/guide/")], og_type="website"))


OLD_ANCHORS_JS = """<script>
(function(){var m=%s,h=location.hash.slice(1);if(m[h]){location.replace(m[h])}})();
</script>"""


def build_old_guide(chapters: list[Page]):
    """guide.html stays as a door: old links and old #anchors land on the right chapter."""
    amap = {}
    for c in chapters:
        for a in c.meta.get("old", "").split():
            amap[a] = "guide/" + c.slug + ".html"
    rows = "".join(f'<li><a href="{c.url}">{esc(c.title)}</a></li>' for c in chapters)
    main = f"""<div class="doc"><h1>The guide now has chapters</h1>
<p class="lede">The Wildcat Mesh user guide moved to <a href="/guide/">its own section</a>, one chapter per page.</p>
<ul>{rows}</ul></div>"""
    page = frame("/guide.html", "Wildcat Mesh user guide", "The Wildcat Mesh user guide, now in chapters.", main,
                 scripts=OLD_ANCHORS_JS % json.dumps(amap))
    page = page.replace(f'<link rel="canonical" href="{BASE}/guide.html">', f'<link rel="canonical" href="{BASE}/guide/">')
    emit("/guide.html", page)


def build_glossary(p: Page, by_slug):
    trail = [("/", "Wildcat Mesh"), ("", "Mesh words")]
    terms = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p.body)
    az = '<ul class="toc">' + "".join(f'<li><a href="#{i}">{plain(t)}</a></li>' for i, t in terms) + "</ul>"
    main = f"""<article class="glossary">
{crumbs(trail)}
<div class="doc"><h1>{esc(p.title)}</h1>
<p class="lede">{inline(p.answer)}</p>
{az}</div>
<div class="gloss-body">
{p.body}
</div>
{GETBAND}
</article>"""
    defs = []
    for tid, t in terms:
        m = re.search(rf'<h2 id="{re.escape(tid)}">.*?</h2>\s*<p>(.*?)</p>', p.body, re.S)
        if m:
            defs.append({"@type": "DefinedTerm", "name": plain(t), "description": plain(m.group(1)), "url": f"{BASE}{p.url}#{tid}"})
    ld = [crumb_ld(trail, p.url), {"@type": "DefinedTermSet", "name": p.title, "hasDefinedTerm": defs}]
    emit(p.url, frame(p.url, p.title, p.desc, main, ld))


# ------------------------------------------------------------------ the two hand-written pages
def patch_static():
    """index.html and privacy.html are hand-written; the build only keeps their menu, footer links
    and App Store links in step with the rest."""
    for name in ("index.html", "privacy.html"):
        f = OUT / name
        s = f.read_text()
        path = "/" if name == "index.html" else "/" + name
        s2 = re.sub(r'<header class="top">.*?</header>', lambda m: relink(path, header(path)), s, count=1, flags=re.S)
        s2 = s2.replace('href="guide.html"', 'href="guide/"')
        s2 = re.sub(r'href="https://apps\.apple\.com/app/id6816781840"', f'href="{STORE}"', s2)
        s2 = re.sub(r"styles\.css\?v=\d+", f"styles.css?v={CSS_V}", s2)
        if '<a href="how-to/">How-To</a>' not in s2.split("<footer>")[-1]:
            s2 = re.sub(r'(<footer>\s*<nav class="links"[^>]*>.*?)<a href="guide/">User guide</a>',
                        r'\1<a href="how-to/">How-To</a><a href="guide/">User guide</a><a href="fix/">Troubleshooting</a><a href="glossary.html">Mesh words</a>', s2, count=1, flags=re.S)
        written[path if name != "index.html" else "/index.html"] = s2


# ------------------------------------------------------------------ markdown twins, sitemap
def twin(p: Page) -> str:
    b = p.srcbody
    b = re.sub(r"^!see ", "What you'll see: ", b, flags=re.M)
    b = re.sub(r"^!tip ", "Tip: ", b, flags=re.M)
    b = re.sub(r"^!warn ", "Careful: ", b, flags=re.M)
    b = re.sub(r"^\? (.*)$", r"### \1", b, flags=re.M)
    b = re.sub(r"^!\[.*$\n?", "", b, flags=re.M)
    b = re.sub(r"\s*\{#[a-z0-9-]+\}$", "", b, flags=re.M)
    b = re.sub(r"\]\((/[^)]*?)\.html(#[^)]*)?\)", lambda m: f"]({BASE}{m.group(1)}.html{m.group(2) or ''})", b)
    return f"# {p.title}\n\n{p.answer}\n\n{b.strip()}\n\nSource: {BASE}{p.url}\nChecked against Wildcat Mesh 2.0.1 for iPhone.\n"


def sitemap(paths: list[str]):
    f = REPO / "sitemap.xml"
    s = f.read_text()
    keep = [ln for ln in s.split("\n") if "/wildcat/" not in ln]
    urls = []
    for p in sorted(paths):
        if p == "/guide.html" or not p.endswith(".html"):
            continue
        u = "https://redthoroughbred.github.io/wildcat" + re.sub(r"index\.html$", "", p)
        urls.append(f"  <url><loc>{u}</loc></url>")
    at = next(i for i, ln in enumerate(keep) if "</urlset>" in ln)
    return "\n".join(keep[:at] + urls + keep[at:])


# ------------------------------------------------------------------ checks
def check_links(files: dict[str, str]):
    ids: dict[str, set[str]] = {p: set(re.findall(r'\bid="([^"]+)"', t)) for p, t in files.items() if p.endswith(".html")}
    for path, text in files.items():
        if not path.endswith(".html"):
            continue
        base_dir = path.rsplit("/", 1)[0] + "/"
        for attr, target in re.findall(r'\b(href|src|poster)="([^"]+)"', re.sub(r"<script.*?</script>", "", text, flags=re.S)):
            if re.match(r"(https?:|mailto:|data:|tel:)", target):
                continue
            t, _, frag = target.partition("#")
            t = t.split("?")[0]
            parts = [x for x in (base_dir + t).split("/")]
            stack: list[str] = []
            for x in parts:
                if x == "..":
                    if not stack:
                        stack = ["<<outside>>"]
                        break
                    stack.pop()
                elif x not in ("", "."):
                    stack.append(x)
            if stack and stack[0] == "<<outside>>":
                if not (REPO / (base_dir + t).lstrip("/")).resolve().exists() and not (OUT / (base_dir + t).lstrip("/")).resolve().exists():
                    errors.append(f"{path}: link leaves the site and finds nothing: {target}")
                continue
            dest = "/" + "/".join(stack)
            if t == "" and not frag:
                continue
            if t == "":
                dest = path
            elif t.endswith("/") or (OUT / dest.lstrip("/")).is_dir():
                dest = dest.rstrip("/") + "/index.html"
            if dest not in files and not (OUT / dest.lstrip("/")).is_file():
                errors.append(f"{path}: broken link {target}")
                continue
            if frag and dest in ids and frag not in ids[dest]:
                errors.append(f"{path}: no #{frag} on {dest}")
        if text.count("<h1") != 1:
            errors.append(f"{path}: needs exactly one h1")
        if "Meshtastic® is a registered trademark of Meshtastic LLC." not in text:
            errors.append(f"{path}: the trademark line is missing")
        if "getwithit.io" not in text:
            errors.append(f"{path}: no link to getwithit.io")
        for m in re.findall(r'href="(https://apps\.apple\.com/[^"]*)"', text):
            if "id6816781840" in m and "ct=site" not in html.unescape(m):
                errors.append(f"{path}: App Store link without ct=site")
        if re.search(r'(href|src)="/', text):
            errors.append(f"{path}: a link starts with / (it would break under /wildcat/)")


def check_ui_names(pages: list[Page]):
    """Every **bold** name in a source must be text the shipped app shows (tools/wildcat/ui-strings.txt,
    made from the 2.0.1 source by tools/wildcat/ui_strings.py), or be listed in ui-allow.txt."""
    f = HERE / "ui-strings.txt"
    if not f.exists():
        print("  (no ui-strings.txt: button names not checked)")
        return
    hay = f.read_text()
    allow = set(x.strip() for x in (HERE / "ui-allow.txt").read_text().split("\n") if x.strip() and not x.startswith("#")) if (HERE / "ui-allow.txt").exists() else set()
    lines = hay.split("\n")
    low = hay.lower()
    # a line with … holds a value filled in at run time ("… saved."): match it as a pattern
    pats = []
    for ln in lines:
        if "…" in ln and len(ln.replace("…", "").strip()) >= 5:
            pats.append(re.compile(".+?".join(re.escape(x) for x in ln.strip().split("…")).replace("\\ ", " ")))
    def shown(name: str) -> bool:
        for n in (name, name.rstrip(".:,")):
            if n in allow or n in hay:
                return True
            if n.upper() == n and n.lower() in low:      # the app draws labels and states in capitals
                return True
            if any(p.fullmatch(n) or p.fullmatch(n.rstrip("….")) for p in pats):
                return True
        return False
    miss = 0
    for p in pages:
        for name in sorted(set(re.findall(r"\*\*(.+?)\*\*", p.srcbody + " " + p.answer + " " + p.meta.get("needs", "") + " " + p.meta.get("one", "")))):
            if shown(name):
                continue
            errors.append(f"{p.kind}/{p.slug}: “{name}” is not text the app shows (and not in ui-allow.txt)")
            miss += 1
    return miss


def titles_unique(pages: list[Page]):
    seen: dict[str, str] = {}
    for p in pages:
        for field in ("title", "desc"):
            v = getattr(p, field)
            key = field + v
            if key in seen:
                errors.append(f"{p.slug}: same {field} as {seen[key]}")
            seen[key] = p.slug


# ------------------------------------------------------------------ main
def main():
    raise SystemExit('MOVED 2026-12-24: the WattBench pages now live in the thewattbench-site repo (thewattbench.com) and the Wildcat Mesh pages in wildcatmesh-site (wildcatmesh.com). The .html files here only forward to the new addresses, and this script would overwrite them. Change the new repos instead.')
    check_only = "--check" in sys.argv
    howtos = load("howto", "howto")
    fixes = load("fix", "fix")
    chapters = load("guide", "guide")
    gl = Page(SRC / "glossary.txt", "plain")
    gl.url = "/glossary.html"
    everything = howtos + fixes + chapters + [gl]
    by_slug: dict[str, Page] = {}
    for p in everything:
        key = p.slug if p.slug not in by_slug else f"{p.kind}:{p.slug}"
        by_slug[key] = p
        by_slug[f"{p.kind}:{p.slug}"] = p
    for p in howtos:
        build_task(p, howtos, by_slug)
    for p in fixes:
        build_task(p, fixes, by_slug)
    build_howto_index(howtos, fixes)
    build_fix_index(fixes)
    build_guide(chapters, by_slug)
    build_old_guide(chapters)
    build_glossary(gl, by_slug)
    patch_static()
    for p in howtos + fixes + chapters:
        written[p.url[:-5] + ".md"] = twin(p)
    titles_unique(everything)
    check_ui_names(everything)
    check_links(written)
    sm = sitemap(list(written))
    if errors:
        print(f"{len(errors)} problem(s):")
        for e in errors:
            print("  ✗", e)
        sys.exit(1)
    if not check_only:
        for path, text in written.items():
            f = OUT / path.lstrip("/")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text)
        (REPO / "sitemap.xml").write_text(sm)
    n_html = sum(1 for p in written if p.endswith(".html"))
    print(f"ok: {len(howtos)} how-tos, {len(fixes)} fixes, {len(chapters)} chapters, glossary; "
          f"{n_html} pages, links and anchors checked" + (" (nothing written)" if check_only else ""))


if __name__ == "__main__":
    main()
