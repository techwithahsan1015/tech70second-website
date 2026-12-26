#!/usr/bin/env python3
import io, re, sys, json

P = "/home/user/rakazo-home/bots/cmxhm76toe919m9e720s8oaxd/site/index.html"
s = io.open(P, encoding="utf-8").read()
orig = s
log = []

def rep(old, new, label, count=1):
    global s
    n = s.count(old)
    if n != count:
        log.append(f"SKIP {label}: expected {count}, found {n}")
        return
    s = s.replace(old, new)
    log.append(f"OK   {label}")

# ---------- 1. 60 -> 70 time message ----------
rep('শুরুতে হুক, ৬০ সেকেন্ডে মূল কথা', 'শুরুতে হুক, ৭০ সেকেন্ডে মূল কথা', 'path li 60->70')
rep('<p>প্রতিটা ভিডিও ছোট, তথ্যে ভরপুর আর বাংলায়।</p>',
    '<p>প্রতিটা ভিডিও ৭০ সেকেন্ড, তথ্যে ভরপুর আর বাংলায়।</p>', 'videos section sub')

# ---------- 2. hero counter fallbacks ----------
rep('<li><b data-stat="videos">২</b><span>প্রকাশিত ভিডিও</span></li>',
    '<li><b data-stat="videos">৩</b><span>প্রকাশিত ভিডিও</span></li>', 'fallback videos 3')
rep('<li><b data-stat="platforms">২</b><span>প্ল্যাটফর্ম</span></li>',
    '<li><b data-stat="platforms">৩</b><span>প্ল্যাটফর্ম</span></li>', 'fallback platforms 3')

# reels were also posted to the Facebook page -> 3rd platform (counted by the page script)
rep('<a class="vid" data-platform="youtube tiktok" href="https://youtube.com/shorts/5eV9ZgGTaMM"',
    '<a class="vid" data-platform="youtube tiktok facebook" href="https://youtube.com/shorts/5eV9ZgGTaMM"', 'platform fb card1')
rep('<a class="vid" data-platform="youtube tiktok" href="https://youtube.com/shorts/_179HtfntPY"',
    '<a class="vid" data-platform="youtube tiktok facebook" href="https://youtube.com/shorts/_179HtfntPY"', 'platform fb card2')
rep('<a class="vid" data-platform="youtube tiktok" href="https://youtube.com/shorts/fb2JTT_0yZE"',
    '<a class="vid" data-platform="youtube tiktok facebook" href="https://youtube.com/shorts/fb2JTT_0yZE"', 'platform fb card3')

# ---------- 3. video section note ----------
rep('<p><span id="vidsNote">এখন পর্যন্ত প্রকাশিত সব পর্ব ইউটিউবে লাইভ।</span> নতুন পর্ব এলে বাকি কার্ডগুলো একে একে চালু হবে।</p>',
    '<p><span id="vidsNote">৩টা রিল এখন লাইভ — ইউটিউব আর টিকটকে।</span> নতুন পর্ব এলে বাকি কার্ডগুলো একে একে চালু হবে।</p>', 'vids note')

# ---------- 4. head meta ----------
NEWDESC = "বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে। স্মার্টফোন, অ্যাপ, কাজের টুল আর সাইবার সেফটি, সহজ বাংলায়।"
rep('<meta name="description" content="Tech 70 Second — সহজ বাংলায় AI, প্রযুক্তির খবর, স্মার্টফোন আর কাজের টুলের টিউটোরিয়াল। প্রতিটি ভিডিও ৭০ সেকেন্ডে, সহজ বাংলায়।" />',
    f'<meta name="description" content="{NEWDESC}" />', 'meta description')
rep('<meta name="robots" content="index,follow" />',
    '<meta name="robots" content="index,follow,max-image-preview:large" />', 'robots')
rep('<meta property="og:description" content="সহজ বাংলায় AI, প্রযুক্তির খবর, স্মার্টফোন আর কাজের টুলের টিউটোরিয়াল। প্রতিটি ভিডিও ৭০ সেকেন্ডে, সহজ বাংলায়।" />',
    f'<meta property="og:description" content="{NEWDESC}" />', 'og:description')
rep('<meta name="twitter:description" content="সহজ বাংলায় AI, প্রযুক্তির খবর, স্মার্টফোন আর কাজের টুলের টিউটোরিয়াল।" />',
    '<meta name="twitter:description" content="বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে, সহজ বাংলায়।" />', 'twitter:description')
rep('<meta name="og:image:alt" content="Tech 70 Second লোগো ও ব্র্যান্ড ব্যানার" />',
    '<meta name="og:image:alt" content="Tech 70 Second — বাংলায় টেক ও AI" />', 'og image alt (may be absent)')
rep('<meta property="og:image:alt" content="Tech 70 Second লোগো ও ব্র্যান্ড ব্যানার" />',
    '<meta property="og:image:alt" content="Tech 70 Second — বাংলায় টেক ও AI" />', 'og:image:alt')
rep('<meta name="twitter:image:alt" content="Tech 70 Second লোগো ও ব্র্যান্ড ব্যানার" />',
    '<meta name="twitter:image:alt" content="Tech 70 Second — বাংলায় টেক ও AI" />', 'twitter image alt')

# ---------- 5. structured data: Organization + WebSite + FAQPage (@graph) ----------
start = s.find('<script type="application/ld+json">')
end = s.find('</head>')
if start == -1 or end == -1 or start > end:
    log.append("SKIP ld+json block: markers not found")
else:
    faq = [
        ("ভিডিওগুলো দেখতে টাকা লাগে?",
         "না। ইউটিউব আর টিকটকের সব ভিডিও ফ্রি — কোনো কোর্স ফি বা সাবস্ক্রিপশন নেই।"),
        ("টেক বিষয়ে কিছু না জানলেও বুঝতে পারব?",
         "সেটাই আমাদের লক্ষ্য। সব ভিডিও বাংলায়, আর কোথাও ইংরেজি শব্দ থাকলে তার মানে সঙ্গে সঙ্গে বলে দেওয়া হয়। শব্দের অভিধান দেখে নিতে পারেন।"),
        ("নতুন ভিডিও কত ঘন ঘন আসে?",
         "চ্যানেল এখন শুরুর পথে, তাই আপাতত ছোট ছোট শর্টস আসছে। নিয়ম দাঁড়ালে সপ্তাহের নির্দিষ্ট দিনে ভিডিও পাবেন।"),
        ("ভিডিওর আইডিয়া বা প্রশ্ন পাঠাব কীভাবে?",
         "ইমেইল করুন techwithahsan1015@gmail.com-এ, অথবা নিচের যোগাযোগ অংশ থেকে লিংকে যান। ভিডিওর নিচে মন্তব্যও খোলা থাকে।"),
    ]
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": "https://tech70second.surge.sh/#org",
             "name": "Tech 70 Second", "url": "https://tech70second.surge.sh/",
             "logo": "https://tech70second.surge.sh/assets/yt-profile-800.png",
             "description": "বাংলায় টেক, AI ও গ্যাজেটের খবর — ৭০ সেকেন্ডে, সহজ ভাষায়।",
             "email": "techwithahsan1015@gmail.com",
             "sameAs": ["https://www.youtube.com/@tech70second",
                        "https://www.tiktok.com/@tech70second",
                        "https://www.facebook.com/tech70second"]},
            {"@type": "WebSite", "@id": "https://tech70second.surge.sh/#site",
             "url": "https://tech70second.surge.sh/", "name": "Tech 70 Second",
             "inLanguage": "bn-BD",
             "publisher": {"@id": "https://tech70second.surge.sh/#org"}},
            {"@type": "FAQPage", "@id": "https://tech70second.surge.sh/#faq",
             "mainEntity": [{"@type": "Question", "name": q,
                             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }
    block = '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=1) + '\n</script>\n'
    s = s[:start] + block + s[end:]
    log.append("OK   ld+json graph replaced")

io.open(P, "w", encoding="utf-8").write(s)

# ---------- 6. sitemap ----------
SP = "/home/user/rakazo-home/bots/cmxhm76toe919m9e720s8oaxd/site/sitemap.xml"
x = io.open(SP, encoding="utf-8").read()
if "2026-12-13" in x:
    x = x.replace("2026-12-13", "2026-12-19")
    io.open(SP, "w", encoding="utf-8").write(x)
    log.append("OK   sitemap lastmod -> 2026-12-19")
else:
    log.append("SKIP sitemap lastmod (already changed)")

print("\n".join(log))
print("changed bytes:", len(s) - len(orig))
