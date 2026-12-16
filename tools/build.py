#!/usr/bin/env python3
"""Geonews static site builder — pure stdlib + PyYAML

อ่าน posts/*.md (front matter YAML) แล้วสร้าง docs/ (index.html, posts/*.html, feed.xml, style.css)
รัน: python3 tools/build.py
"""
from __future__ import annotations
import html, re, sys, shutil
from pathlib import Path
from email.utils import format_datetime
from datetime import datetime, timezone

try:
    import yaml
except ImportError:  # fallback: minimal parser
    yaml = None

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
DOCS = ROOT / "docs"
SITE_TITLE = "Geonews — ข่าวดีวันละข่าว"
SITE_TAGLINE = "ข่าวดีจากโลก Computer Science · GIS · GeoAI คัดมาแล้ววันละเรื่อง"
SITE_URL = "https://thammarat-ai.github.io/geonews/"
AUTHOR = "Thammarat Thamma"

TOPIC_CLASS = {"CS": "t-cs", "GIS": "t-gis", "GeoAI": "t-geoai", "Remote Sensing": "t-rs"}


# ---------------- front matter ----------------
def parse_post(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit(f"missing front matter: {path}")
    fm = m.group(1)
    body = m.group(2)
    if yaml:
        meta = yaml.safe_load(fm) or {}
    else:
        meta = {}
        for line in fm.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
    meta["body"] = body.strip()
    meta.setdefault("slug", path.stem)
    meta.setdefault("topics", [])
    if isinstance(meta["topics"], str):
        meta["topics"] = [t.strip() for t in meta["topics"].split(",")]
    meta.setdefault("sources", [])
    meta["date"] = str(meta.get("date", path.stem[:10]))
    d = datetime.strptime(meta["date"][:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    meta["dt"] = d
    meta["file"] = path.name
    return meta


# ---------------- tiny markdown ----------------
def inline(text: str) -> str:
    # protect inline code
    codes: list[str] = []

    def keep_code(m):
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(codes)-1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
        lambda m: f'<a href="{m.group(2)}" rel="noopener" target="_blank">{m.group(1)}</a>',
        text,
    )
    text = re.sub(r'(?<![="\'>])(https?://[^\s<)\]]+)', lambda m: '<a href="' + m.group(1) + '" rel="noopener" target="_blank">' + m.group(1) + '</a>', text)
    for i, c in enumerate(codes):
        text = text.replace(f"\x00{i}\x00", c)
    return text


def render_md(md: str) -> str:
    out, para, lst = [], [], []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    def flush_list():
        nonlocal lst
        if lst:
            out.append("<ul>" + "".join("<li>" + inline(x) + "</li>" for x in lst) + "</ul>")
            lst = []

    for line in md.splitlines():
        s = line.rstrip()
        if not s.strip():
            flush_para(); flush_list(); continue
        if s.startswith("### "):
            flush_para(); flush_list(); out.append("<h3>" + inline(s[4:]) + "</h3>")
        elif s.startswith("## "):
            flush_para(); flush_list(); out.append("<h2>" + inline(s[3:]) + "</h2>")
        elif s.startswith("# "):
            flush_para(); flush_list(); out.append("<h2>" + inline(s[2:]) + "</h2>")
        elif s.strip() == "---":
            flush_para(); flush_list(); out.append("<hr>")
        elif s.startswith("> "):
            flush_para(); flush_list(); out.append("<blockquote>" + inline(s[2:]) + "</blockquote>")
        elif re.match(r"^\s*[-*] ", s):
            flush_para(); lst.append(re.sub(r"^\s*[-*] ", "", s))
        else:
            flush_list(); para.append(s.strip())
    flush_para(); flush_list()
    return "\n".join(out)


# ---------------- templates ----------------
STYLE = """
:root { --bg:#0d1117; --panel:#161b22; --line:#30363d; --fg:#c9d1d9; --muted:#8b949e; --accent:#2E90FA; --title:#e6edf3; }
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--fg); font: 17px/1.7 -apple-system, "Segoe UI", "Noto Sans Thai", "Sarabun", sans-serif; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 820px; margin: 0 auto; padding: 28px 20px 64px; }
header.site { border-bottom: 1px solid var(--line); padding-bottom: 18px; margin-bottom: 28px; }
header.site h1 { margin: 0 0 6px; font-size: 30px; color: var(--title); letter-spacing: -.2px; }
header.site p { margin: 0; color: var(--muted); }
nav a { margin-right: 14px; font-size: 14px; color: var(--muted); }
nav { margin-top: 10px; }
.card { background: var(--panel); border: 1px solid var(--line); border-radius: 10px; padding: 18px 20px; margin: 0 0 18px; }
.card h2 { margin: 0 0 6px; font-size: 21px; line-height: 1.4; }
.card h2 a { color: var(--title); }
.meta { color: var(--muted); font-size: 13.5px; margin-bottom: 8px; }
.tags { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 10px; }
.tag { font-size: 12px; padding: 2px 9px; border-radius: 999px; border: 1px solid var(--line); color: var(--muted); }
.t-cs { color:#79c0ff; border-color:#1f4a7a; }
.t-gis { color:#7ee787; border-color:#1d5227; }
.t-geoai { color:#d2a8ff; border-color:#4a2d78; }
.t-rs { color:#ffa657; border-color:#6b3c12; }
article.post h1 { color: var(--title); font-size: 28px; line-height: 1.35; margin: 0 0 6px; }
article.post h2 { color: var(--title); font-size: 21px; margin-top: 30px; }
article.post h3 { color: var(--title); font-size: 18px; }
article.post blockquote { margin: 14px 0; padding: 8px 16px; border-left: 3px solid var(--accent); background: #11161d; border-radius: 0 8px 8px 0; }
article.post code { background:#1f242c; padding:1px 5px; border-radius:4px; font-size:.92em; }
.sources { margin-top: 34px; padding-top: 14px; border-top: 1px solid var(--line); font-size: 14.5px; }
.sources h3 { margin: 0 0 8px; color: var(--title); }
.sources ol { margin: 0; padding-left: 20px; }
.sources li { margin-bottom: 4px; }
footer.site { margin-top: 40px; padding-top: 16px; border-top: 1px solid var(--line); color: var(--muted); font-size: 13px; }
@media (max-width: 600px) { .wrap { padding: 20px 14px 48px; } header.site h1 { font-size: 26px; } }
""".strip()


def page(title: str, body: str, desc: str = "") -> str:
    return f"""<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc or SITE_TAGLINE)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc or SITE_TAGLINE)}">
<link rel="alternate" type="application/rss+xml" title="{html.escape(SITE_TITLE)}" href="{'feed.xml' if title == SITE_TITLE else '../feed.xml'}">
<style>{STYLE}</style>
</head>
<body>
<div class="wrap">
<header class="site">
<h1><a href="{'./' if title == SITE_TITLE else '../'}index.html" style="color:inherit">🌏 {html.escape(SITE_TITLE)}</a></h1>
<p>{html.escape(SITE_TAGLINE)}</p>
<nav><a href="{'./' if title == SITE_TITLE else '../'}index.html">หน้าแรก</a><a href="{'./' if title == SITE_TITLE else '../'}feed.xml">RSS</a><a href="https://github.com/thammarat-ai/geonews">GitHub</a></nav>
</header>
{body}
<footer class="site">By {html.escape(AUTHOR)} · สร้างอัตโนมัติทุกวันโดยพี่เป็ด (WARROOM) · เนื้อหาคัดจากแหล่งข่าวสาธารณะ พร้อมลิงก์ต้นฉบับทุกเรื่อง</footer>
</div>
</body>
</html>
"""


def tags_html(topics) -> str:
    out = []
    for t in topics:
        c = TOPIC_CLASS.get(t, "")
        out.append(f'<span class="tag {c}">{html.escape(str(t))}</span>')
    return '<div class="tags">' + "".join(out) + "</div>" if out else ""


def build():
    posts = [parse_post(p) for p in sorted(POSTS_DIR.glob("*.md"))]
    posts.sort(key=lambda m: (m["date"], m["file"]), reverse=True)

    (DOCS / "posts").mkdir(parents=True, exist_ok=True)
    (DOCS / "style.css").write_text(STYLE, encoding="utf-8")

    # index
    cards = []
    for p in posts:
        href = f"posts/{p['slug']}.html"
        cards.append(f"""
<div class="card">
<div class="meta">{p['date']} · {html.escape(str(p['title']))[:0]}</div>
<h2><a href="{href}">{html.escape(p['title'])}</a></h2>
<div class="meta">{p['date']}</div>
<p>{html.escape(p.get('summary', ''))}</p>
{tags_html(p['topics'])}
</div>""")
    idx_body = f'<main>{"".join(cards) or "<p>ยังไม่มีโพสต์</p>"}</main>'
    (DOCS / "index.html").write_text(page(SITE_TITLE, idx_body), encoding="utf-8")

    # posts
    for p in posts:
        srcs = p["sources"] or []
        src_html = ""
        if srcs:
            lis = []
            for s in srcs:
                if isinstance(s, dict):
                    t, u, pub = s.get("title", ""), s.get("url", ""), s.get("publisher", "")
                else:
                    t, u, pub = str(s), "", ""
                label = html.escape(t)
                if u:
                    label = f'<a href="{html.escape(u)}" rel="noopener" target="_blank">{label}</a>'
                if pub:
                    label += f' — <span class="meta">{html.escape(pub)}</span>'
                lis.append(f"<li>{label}</li>")
            src_html = '<div class="sources"><h3>แหล่งที่มา</h3><ol>' + "".join(lis) + "</ol></div>"

        art = f"""<main><article class="post">
<div class="meta">{p['date']} · <a href="../index.html">← กลับหน้าแรก</a></div>
<h1>{html.escape(p['title'])}</h1>
{tags_html(p['topics'])}
<p class="meta">{html.escape(p.get('summary', ''))}</p>
{render_md(p['body'])}
{src_html}
</article></main>"""
        (DOCS / "posts" / f"{p['slug']}.html").write_text(page(p["title"], art), encoding="utf-8")

    # feed
    items = []
    for p in posts[:30]:
        link = SITE_URL + f"posts/{p['slug']}.html"
        items.append(f"""<item>
<title>{html.escape(p['title'])}</title>
<link>{link}</link>
<guid isPermaLink="true">{link}</guid>
<pubDate>{format_datetime(p['dt'])}</pubDate>
<description>{html.escape(p.get('summary',''))}</description>
</item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>{html.escape(SITE_TITLE)}</title>
<link>{SITE_URL}</link>
<description>{html.escape(SITE_TAGLINE)}</description>
<language>th</language>
{''.join(items)}
</channel></rss>
"""
    (DOCS / "feed.xml").write_text(feed, encoding="utf-8")
    print(f"built {len(posts)} posts -> {DOCS}")
    return posts


if __name__ == "__main__":
    build()
