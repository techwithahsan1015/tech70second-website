#!/usr/bin/env python3
"""SEO pass 2 (26 Dec 2026): VideoObject, QA links, title/description, logo url."""
import io, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = HERE / "index.html"
BASE = "https://tech70second.surge.sh"
s = io.open(P, encoding="utf-8").read()
log = []


def rep(old, new, label, count=1):
    global s
    n = s.count(old)
    if n != count:
        log.append(f"SKIP {label}: expected {count}, found {n}")
        return False
    s = s.replace(old, new)
    log.append(f"OK   {label}")
    return True


# ---- 1. title + description ----
TITLE = "Tech 70 Second | ৭০ সেকেন্ডে সহজ বাংলায় টেক, AI ও গ্যাজেটের খবর"
DESC = ("বাংলায় টেক, AI ও গ্যাজেটের খবর — প্রতিটি ভিডিও ৭০ সেকেন্ডের। "
        "নতুন AI মডেল, স্মার্টফোন টিপস, ফ্রি টুল আর সাইবার সেফটি, সহজ ভাষায়।")
OLD_TITLE = "<title>Tech 70 Second — বাংলায় টেক, AI ও প্রযুক্তির খবর</title>"
rep(OLD_TITLE, f"<title>{TITLE}</title>", "title")
OLD_DESC = ('<meta name="description" content="বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে। '
            'স্মার্টফোন, অ্যাপ, কাজের টুল আর সাইবার সেফটি, সহজ বাংলায়।" />')
rep(OLD_DESC, f'<meta name="description" content="{DESC}" />', "meta description")
rep('<meta property="og:title" content="Tech 70 Second — বাংলায় টেক, AI ও প্রযুক্তির খবর" />',
    f'<meta property="og:title" content="{TITLE}" />', "og:title")
rep('<meta property="og:description" content="বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে। স্মার্টফোন, অ্যাপ, কাজের টুল আর সাইবার সেফটি, সহজ বাংলায়।" />',
    f'<meta property="og:description" content="{DESC}" />', "og:description")
rep('<meta name="twitter:title" content="Tech 70 Second — বাংলায় টেক, AI ও প্রযুক্তির খবর" />',
    f'<meta name="twitter:title" content="{TITLE}" />', "twitter:title")
rep('<meta name="twitter:description" content="বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে, সহজ বাংলায়।" />',
    f'<meta name="twitter:description" content="{DESC}" />', "twitter:description")

# ---- 2. JSON-LD: fix logo, add VideoObject list + QA hub ----
start = s.find('<script type="application/ld+json">')
end = s.find("</script>", start)
block = s[start:end]
head_line, rest = block.split("\n", 1)
graph = json.loads(rest)
nodes = graph["@graph"]

for n in nodes:
    if n.get("@type") == "Organization":
        n["logo"] = {"@type": "ImageObject", "@id": BASE + "/assets/icon-512.png",
                     "url": BASE + "/assets/icon-512.png", "width": 512, "height": 512}
        n["image"] = BASE + "/assets/og-image.jpg"
        log.append("OK   org logo -> icon-512.png")
    if n.get("@type") == "WebSite":
        n["alternateName"] = "Tech 70 Second বাংলা"
        n["publisher"] = {"@id": BASE + "/#org"}

reels = json.loads((HERE / "videos.json").read_text(encoding="utf-8"))["reels"]
BN = "০১২৩৪৫৬৭৮৯"
def digits(t):
    return "".join(str(BN.index(c)) if c in BN else c for c in t)

videos = []
for i, r in enumerate(sorted(reels, key=lambda x: x["date"], reverse=True)):
    m, sec = digits(r["duration"]).split(":")
    dur = f"PT{int(m)}M{int(sec)}S"
    v = {
        "@type": "VideoObject",
        "@id": f"{BASE}/#video-{r['yt']}",
        "name": r["title"],
        "description": r["title"] + " — Tech 70 Second, ৭০ সেকেন্ডে সহজ বাংলায় প্রযুক্তির খবর।",
        "thumbnailUrl": [f"{BASE}/{r['thumb']}"],
        "uploadDate": r["date"] + "T10:00:00+06:00",
        "duration": dur,
        "url": f"https://www.youtube.com/shorts/{r['yt']}",
        "embedUrl": f"https://www.youtube.com/embed/{r['yt']}",
        "inLanguage": "bn-BD",
        "isPartOf": {"@id": BASE + "/#site"},
        "publisher": {"@id": BASE + "/#org"},
    }
    videos.append(v)

# পুরোনো VideoObject থাকলে সরিয়ে নতুনগুলো বসাও
nodes = [n for n in nodes if not (n.get("@type") == "VideoObject")]
nodes += videos
graph["@graph"] = nodes
newblock = '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=1) + "\n"
s = s[:start] + newblock + s[end:]
log.append(f"OK   ld+json: {len(videos)} VideoObject যোগ")

# ---- 3. QA links on the main page (inside #faq) ----
qa_cards = [
    ("video-free", "ভিডিও দেখতে টাকা লাগে?", "না — সব ভিডিও ফ্রি, কোন খরচ নেই।"),
    ("beginners", "টেক না জানলেও বুঝবেন কীভাবে", "ইংরেজি শব্দের মানে সঙ্গে দেওয়া হয়।"),
    ("schedule", "নতুন ভিডিও কখন আসে", "পাবলিশের নিয়ম আর খবর পাওয়ার উপায়।"),
    ("send-idea", "আইডিয়া বা প্রশ্ন পাঠাবেন কীভাবে", "ইমেইল, কমেন্ট — কী করে লিখবেন।"),
    ("ai-terms", "AI-র শব্দ সহজ বাংলায়", "প্রম্পট, মডেল, API, ক্লাউডের মানে।"),
]
qa_html = '\n      <h3 class="qa-h">প্রতিটা প্রশ্নের বিস্তারিত উত্তর আলাদা পেজে</h3>\n      <div class="qa-grid">\n'
for slug, t, d in qa_cards:
    qa_html += (f'        <a class="qa-card" href="qa/{slug}.html"><b>{t}</b><span>{d}</span></a>\n')
qa_html += '      </div>\n'
anchor = '      </div>\n    </div>\n  </section>\n\n  <section class="section" id="subscribe">'
if anchor in s:
    s = s.replace(anchor, '      </div>\n' + qa_html + '    </div>\n  </section>\n\n  <section class="section" id="subscribe">', 1)
    log.append("OK   QA লিংক ব্লক যোগ")
else:
    log.append("SKIP QA লিংক ব্লক: anchor পাওয়া যায়নি")

# QA কার্ডের স্টাইল (index.html-এর <style> ব্লকের শেষে)
css = """
/* ---------- qa hub (seo) ---------- */
.qa-h{font-size:19px;font-weight:600;color:var(--text);margin-top:26px;padding-top:22px;border-top:1px solid var(--line)}
.qa-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin-top:12px}
.qa-card{display:block;text-decoration:none;background:var(--surface);border:1px solid var(--line);border-radius:var(--r-card);padding:14px 16px;transition:border-color .18s var(--ease),background .18s var(--ease)}
.qa-card:hover{border-color:var(--accent);background:var(--surface-2)}
.qa-card b{display:block;color:var(--text);font-weight:600;font-size:16px;line-height:1.45}
.qa-card span{display:block;color:var(--text-3);font-size:14px;margin-top:2px;line-height:1.5}
</style>"""
if ".qa-grid" not in s:
    i = s.find("</style>")
    if i > 0:
        s = s[:i] + css.strip("\n") + s[i + len("</style>"):]
        log.append("OK   QA CSS যোগ")

# ---- 4. ফেসবুক লিংক যোগাযোগ অংশে (sameAs-এ আছে, পেজে ছিল না) ----
fb_anchor = """        <a class="ccard" href="https://www.tiktok.com/@tech70second" target="_blank" rel="noopener">
          <span class="ic"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/><path d="M9 18V5l12-2v13"/></svg></span>
          <span><b>টিকটক</b><span>@tech70second</span></span>
        </a>"""
fb_new = fb_anchor + """
        <a class="ccard" href="https://www.facebook.com/tech70second" target="_blank" rel="noopener">
          <span class="ic"><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 9h3V5.5A2.5 2.5 0 0 0 14.5 3H12a4 4 0 0 0-4 4v2H6v3.5h2V21h4v-7.5h2.6l.4-3.5h-3V7.5a.8.8 0 0 1 .8-.8h1.2z"/></svg></span>
          <span><b>ফেসবুক</b><span>Tech 70 Second পেজ</span></span>
        </a>"""
if 'href="https://www.facebook.com/tech70second"' in s:
    log.append("SKIP fb card: already there")
else:
    rep(fb_anchor, fb_new, "fb contact card")

io.open(P, "w", encoding="utf-8").write(s)

# ---- 5. sitemap ----
qa_slugs = [c[0] for c in qa_cards]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url>',
      f'    <loc>{BASE}/</loc>',
      '    <lastmod>2026-12-26</lastmod>',
      '    <changefreq>weekly</changefreq>',
      '    <priority>1.0</priority>',
      '  </url>']
for sl in qa_slugs:
    sm += ['  <url>', f'    <loc>{BASE}/qa/{sl}.html</loc>', '    <lastmod>2026-12-26</lastmod>',
           '    <changefreq>monthly</changefreq>', '    <priority>0.7</priority>', '  </url>']
sm.append('</urlset>')
(HERE / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
log.append("OK   sitemap → 6 URL")

print("\n".join(log))
print("bytes:", len(s))
