#!/usr/bin/env python3
"""ดึงข่าวดี/น่าสนใจด้าน CS · GIS · GeoAI จากฟีดสาธารณะ (ไม่ต้องใช้ API key)

ใช้: python3 tools/fetch_news.py [--days 3] [--topic GIS] [--json]
"""
from __future__ import annotations
import argparse, html, json, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}

FEEDS = [
    # (ชื่อ, url, กลุ่มหัวข้อ)
    ("Google Research Blog", "https://research.google/blog/rss/", "GeoAI"),
    ("NASA Earth Observatory", "https://earthobservatory.nasa.gov/feeds/earth-observatory.rss", "Remote Sensing"),
    ("NASA", "https://www.nasa.gov/feed/", "Remote Sensing"),
    ("GIS Lounge / Geography Realm", "https://www.gislounge.com/feed/", "GIS"),
    ("Geospatial World", "https://www.geospatialworld.net/feed/", "GIS"),
    ("NVIDIA / Hugging Face Blog", "https://huggingface.co/blog/feed.xml", "CS"),
    ("GitHub Blog", "https://github.blog/feed/", "CS"),
    ("IEEE Spectrum AI", "https://spectrum.ieee.org/feeds/topic/artificial-intelligence.rss", "CS"),
    ("MIT News AI", "https://news.mit.edu/rss/topic/artificial-intelligence2", "CS"),
    ("arXiv cs.CV", "https://rss.arxiv.org/rss/cs.CV", "GeoAI"),
    ("arXiv cs.CY", "https://rss.arxiv.org/rss/cs.CY", "GIS"),
    ("Open Source Initiative", "https://opensource.org/feed", "CS"),
]

# คำที่สื่อว่าเป็น "ข่าวดี" (ใช้จัดอันดับความน่าสนใจ ไม่ได้ตัดทิ้งถ้าไม่เจอ)
GOOD = ["launch", "open-source", "open source", "release", "breakthrough", "save", "improve", "free",
        "first", "new", "award", "grant", "wins", "help", "protect", "restore", "study", "discover",
        "innovation", "success", "record", "tool", "dataset", "benchmark", "solar", "climate", "health"]
BAD = ["stock", "earnings", "lawsuit", "sues", "killed", "death", "crime", "war", "attack", "breach", "incident", "outage"]


def clean(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def parse_date(s: str):
    s = (s or "").strip()
    if not s:
        return None
    for fmt in ("%a, %d %b %Y %H:%M:%S %Z", "%a, %d %b %Y %H:%M:%S %z", "%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).astimezone(timezone.utc)
        except Exception:
            continue
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)
    except Exception:
        return None


def get(url: str, timeout: int = 25) -> bytes:
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()


def items_from(xml_bytes: bytes, feed_name: str, topic: str, days: int, now: datetime):
    out = []
    # แก้ XML ที่พบบ่อยในฟีดจริง: attribute ติดกันไม่มีช่องว่าง, control chars, & เปล่า
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError:
        txt = xml_bytes.decode("utf-8", "replace")
        txt = txt.replace('"xmlns:', '" xmlns:').replace("'xmlns:", "' xmlns:")
        txt = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", txt)
        txt = re.sub(r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", txt)
        root = ET.fromstring(txt)
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    nodes = list(root.iter("item")) or list(root.iter("{http://www.w3.org/2005/Atom}entry"))
    for it in nodes:
        title = clean(it.findtext("title") or "")
        if not title:
            continue
        link = (it.findtext("link") or "").strip()
        if not link:
            ln = it.find("{http://www.w3.org/2005/Atom}link")
            if ln is not None:
                link = ln.attrib.get("href", "")
        raw_date = it.findtext("pubDate") or it.findtext("{http://www.w3.org/2005/Atom}updated") or it.findtext("{http://www.w3.org/2005/Atom}published") or it.findtext("published") or ""
        dt = parse_date(raw_date)
        if not dt:
            continue
        age = (now - dt).total_seconds() / 86400
        if age > days or age < -1:
            continue
        desc = clean(it.findtext("description") or it.findtext("{http://www.w3.org/2005/Atom}summary") or "")[:300]
        text = (title + " " + desc).lower()
        score = sum(1 for w in GOOD if w in text) - 2 * sum(1 for w in BAD if w in text)
        out.append({
            "title": title, "url": link, "publisher": feed_name, "topic": topic,
            "date": dt.strftime("%Y-%m-%d"), "age_days": int(age), "summary": desc, "score": score,
        })
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=3)
    ap.add_argument("--topic", default="")
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    now = datetime.now(timezone.utc)
    all_items = []
    for name, url, topic in FEEDS:
        try:
            xs = get(url)
            all_items += items_from(xs, name, topic, a.days, now)
        except Exception as e:  # feed หนึ่งล้มไม่ควรทำให้ทั้งรอบล้ม
            print(f"[warn] {name}: {type(e).__name__}: {str(e)[:80]}", file=sys.stderr)
    # dedupe by url
    seen, uniq = set(), []
    for it in all_items:
        if it["url"] in seen:
            continue
        seen.add(it["url"]); uniq.append(it)
    if a.topic:
        uniq = [x for x in uniq if a.topic.lower() in x["topic"].lower()]
    uniq.sort(key=lambda x: (-x["score"], x["age_days"]))
    uniq = uniq[: a.limit]
    if a.json:
        print(json.dumps(uniq, ensure_ascii=False, indent=1))
    else:
        for i, x in enumerate(uniq, 1):
            print(f"{i:2d}. [{x['topic']}] {x['date']} · {x['publisher']} · score {x['score']}")
            print(f"    {x['title']}")
            print(f"    {x['url']}")
            if x["summary"]:
                print(f"    {x['summary'][:200]}")


if __name__ == "__main__":
    main()
