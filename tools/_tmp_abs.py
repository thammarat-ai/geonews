import sys, re, html, urllib.request

ids = sys.argv[1:]
for aid in ids:
    req = urllib.request.Request("https://arxiv.org/abs/" + aid, headers={"User-Agent": "Mozilla/5.0"})
    t = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', t, re.S)
    print("=====", aid)
    m = re.search(r'<h1 class="title mathjax">(.*?)</h1>', t, re.S)
    print("TITLE:", re.sub(r'<[^>]+>', '', html.unescape(m.group(1))).strip() if m else '')
    m = re.search(r'<div class="authors">(.*?)</div>', t, re.S)
    print("AUTHORS:", re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(m.group(1)))).strip() if m else '')
    m = re.search(r'<div class="dateline">(.*?)</div>', t, re.S)
    print("DATE:", re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(m.group(1)))).strip() if m else '')
    m = re.search(r'<blockquote class="abstract[^"]*">(.*?)</blockquote>', t, re.S)
    print("ABS:", re.sub(r'<[^>]+>', '', html.unescape(m.group(1))).strip() if m else 'NOABS')
