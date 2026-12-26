#!/usr/bin/env python3
"""প্রশ্নোত্তর পেজ (site/qa/*.html) বানায় — index.html-এর প্রশ্নভাগ থেকে।

চালান:  python3 make_qa.py
নতুন প্রশ্ন যোগ করতে: নিচের QA লিস্টে একটা এন্ট্রি দিন, তারপর make_qa.py চালান।
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "qa"
BASE = "https://tech70second.surge.sh"

YT = "https://www.youtube.com/@tech70second"
TT = "https://www.tiktok.com/@tech70second"
FB = "https://www.facebook.com/tech70second"
MAIL = "mailto:techwithahsan1015@gmail.com"

QA = [
    {
        "slug": "video-free",
        "h1": "ভিডিও দেখতে টাকা লাগে?",
        "crumb": "ভিডিওর দাম",
        "title": "Tech 70 Second-এর ভিডিও দেখতে টাকা লাগে? — উত্তর",
        "desc": "না। Tech 70 Second-এর সব ভিডিও ইউটিউব শর্টস আর টিকটকে সম্পূর্ণ ফ্রি — কোনো কোর্স ফি, সাবস্ক্রিপশন বা লুকানো খরচ নেই।",
        "lead": "না — এক টাকাও না। চ্যানেলের সব ভিডিও ফ্রি দেখতে পারবেন।",
        "body": [
            ("কোথায় ফ্রি দেখবেন", [
                "প্রতিটি ভিডিও ইউটিউব শর্টসে আর টিকটকে একইসাথে লাইভ থাকে — দুটোই বিনা মূল্যে।",
                "সাইটে “সাম্প্রতিক ভিডিও” অংশে কার্ডে ক্লিক করলেই ভিডিও খুলবে।",
            ]),
            ("কোনো খরচ আছে কি না", [
                "কোনো কোর্স ফি নেই, সাবস্ক্রিপশন নেই, অ্যাকাউন্ট খুলতেও হয় না।",
                "ইমেইল দিয়ে সাবস্ক্রাইব করলে শুধু নতুন ভিডিওর খবর যায় — সেটাও ঐচ্ছিক।",
            ]),
            ("ফ্রি টুল ব্যবহার করি আমরা", [
                "ভিডিওতে যেসব টুল দেখানো হয়, সেগুলো চেষ্টা করা যায় ফ্রি প্ল্যানেই; কোথাও লুকানো দাম নেই।",
                "টুলের নাম জেনে নিতে দেখুন <a href=\"../#tools\">শুরু করার টুলবক্স</a>।",
            ]),
        ],
        "faq": [
            ("ইউটিউবে দেখতে সাবস্ক্রাইব করা লাগবে?", "না। সাবস্ক্রাইব না করেও যেকোনো ভিডিও দেখতে পারবেন। সাবস্ক্রাইব করলে নতুন ভিডিওর নোটিফিকেশন পাবেন।"),
            ("ভিডিও ডাউনলোড করার জন্য টাকা লাগে?", "না, এ বিষয়ে আমরা কোনো টাকা নিই না এবং ডাউনলোড সার্ভিসও দিই না। ভিডিও অনলাইনে ফ্রি দেখাই মূল লক্ষ্য।"),
        ],
        "related": [("beginners", "টেক না জানলেও বুঝবেন কীভাবে"), ("schedule", "নতুন ভিডিও কখন আসে")],
    },
    {
        "slug": "beginners",
        "h1": "টেক না জানলেও বুঝবেন কীভাবে",
        "crumb": "নতুনদের জন্য",
        "title": "টেক না জানলেও বাংলায় বুঝবেন কীভাবে — Tech 70 Second",
        "desc": "প্রযুক্তি সম্পর্কে কিছু না জানলেও Tech 70 Second-এর ভিডিও বুঝতে পারবেন — সব বাংলায়, ইংরেজি শব্দের মানে সঙ্গে দেওয়া হয়, আলাদা করে শেখার দরকার নেই।",
        "lead": "টেক বিষয়ে আগে কিছু না জানলেও সমস্যা নেই — এখানে সবকিছু সহজ বাংলায়।",
        "body": [
            ("ইংরেজি শব্দের মানে সঙ্গে দেওয়া হয়", [
                "ভিডিওতে যেখানে AI, API বা ক্লাউডের মতো শব্দ আসে, সেখানে এক লাইনে তার বাংলা মানে বলে দেওয়া হয়।",
                "সাইটের <a href=\"../#gloss\">শব্দের অভিধান</a> অংশে আটটা সাধারণ শব্দের সহজ অর্থ এক জায়গায় আছে।",
            ]),
            ("যেভাবে শুরু করবেন", [
                "প্রথমে সাইটের <a href=\"../#path\">কোথা থেকে শুরু করবেন</a> অংশটা দেখুন — চার ধাপে সাজানো আছে।",
                "তারপর <a href=\"../#videos\">সাম্প্রতিক ভিডিও</a> থেকে যেটা কাজে লাগবে সেটা দেখুন।",
            ]),
            ("না বুঝলে থেমে থাকবেন না", [
                "প্রশ্ন থাকলে ইমেইল করুন — সাধারণ প্রশ্নগুলোর উত্তর আলাদা পেজে দেওয়া আছে।",
                "ইংরেজি বড় বড় শব্দ দেখে ভয় পাবেন না; প্রতিটা ভিডিওর লক্ষ্য একটাই — সহজ ভাষায় বোঝানো।",
            ]),
        ],
        "faq": [
            ("টেক শিখতে ইংরেজি জানা লাগে?", "না। সব ভিডিও বাংলায়। ইংরেজি শব্দ থাকলে তার মানে বাংলায় বলে দেওয়া হয়।"),
            ("কোনো কোর্স বা বই লাগবে?", "না। একদম শূন্য থেকে শুরু করে ভিডিও দেখলেই যথেষ্ট।"),
            ("প্রতিদিন কতক্ষণ দেখতে হয়?", "প্রতিটি ভিডিও ৭০ সেকেন্ডের — এক কাপ চায়ের সময়েই একটা বিষয় শেখা হয়ে যায়।"),
        ],
        "related": [("ai-terms", "AI-র শব্দ: প্রম্পট, মডেল, API"), ("video-free", "ভিডিও দেখতে টাকা লাগে?")],
    },
    {
        "slug": "schedule",
        "h1": "নতুন ভিডিও কখন আসে",
        "crumb": "ভিডিওর সময়",
        "title": "নতুন ভিডিও কখন আসে? — Tech 70 Second আপডেট সময়সূচি",
        "desc": "Tech 70 Second-এর নতুন ভিডিও আপাতত ছোট ছোট শর্টস আকারে আসছে। নিয়ম দাঁড়ালে সপ্তাহের নির্দিষ্ট দিনে ভিডিও পাবেন — ফলো করলে খবর পাবেন।",
        "lead": "চ্যানেল এখন শুরুর পথে — তাই আপাতত ছোট ছোট শর্টস আসছে।",
        "body": [
            ("এখনকার নিয়ম", [
                "প্রতিটি নতুন রিল ইউটিউব শর্টস, টিকটক আর ফেসবুক পেজে একইসাথে পাবলিশ হয়।",
                "সাইটের <a href=\"../#videos\">সাম্প্রতিক ভিডিও</a> অংশে সবচেয়ে নতুন কার্ডটা আলাদা করে “নতুন” চিহ্ন দিয়ে রাখা থাকে।",
            ]),
            ("খবর পেতে কী করবেন", [
                "ইউটিউবে সাবস্ক্রাইব করে ঘণ্টাটা বাজিয়ে রাখলে নতুন ভিডিওর নোটিফিকেশন আসবে।",
                "টিকটকে ফলো করলে ফিডেই চলে আসবে।",
            ]),
            ("কতদিনে নতুন", [
                "প্রতি সপ্তাহে নতুন প্রযুক্তির খবর নিয়ে ভিডিও আসবে; বড় ঘটনা হলে তার আগেই চলে আসতে পারে।",
            ]),
        ],
        "faq": [
            ("নতুন ভিডিওর খবর কীভাবে পাব?", "ইউটিউবে সাবস্ক্রাইব করলে আর টিকটকে ফলো করলে নতুন ভিডিওর খবর পাবেন। সাইটের সাবস্ক্রাইব ফর্মে ইমেইল দিলেও ভিডিওর লিংক পাঠানো হয়।"),
            ("ভিডিও কোন প্ল্যাটফর্মে পাব?", "ইউটিউব শর্টস, টিকটক আর ফেসবুক — তিন জায়গাতেই একই ভিডিও।"),
            ("ভিডিওর দৈর্ঘ্য কত?", "বেশিরভাগ ভিডিও ৭০ সেকেন্ড বা তার কম — এক বসায় দেখা যায়।"),
        ],
        "related": [("video-free", "ভিডিও দেখতে টাকা লাগে?"), ("send-idea", "আইডিয়া বা প্রশ্ন পাঠাবেন কীভাবে")],
    },
    {
        "slug": "send-idea",
        "h1": "ভিডিওর আইডিয়া বা প্রশ্ন পাঠাবেন কীভাবে",
        "crumb": "যোগাযোগ",
        "title": "ভিডিওর আইডিয়া বা প্রশ্ন পাঠাবেন কীভাবে — Tech 70 Second যোগাযোগ",
        "desc": "Tech 70 Second-এর জন্য প্রশ্ন, ভিডিওর আইডিয়া বা সাজেশন পাঠাতে ইমেইল করুন অথবা ভিডিওর কমেন্টে লিখুন — টাকা বা অ্যাকাউন্ট লাগে না।",
        "lead": "আপনার প্রশ্ন বা আইডিয়া সরাসরি আমাদের কাছে পাঠান — এতটুকুই।",
        "body": [
            ("ইমেইল", [
                "লিখুন <a href=\"mailto:techwithahsan1015@gmail.com\">techwithahsan1015@gmail.com</a>-এ। বিষয়ের ঘরে “ভিডিও আইডিয়া” বা “প্রশ্ন” লিখে দিলে চিনতে সুবিধা হয়।",
                "কোন Topics নিয়ে শুনতে চান সেটা এক লাইনে লিখে দিলেই যথেষ্ট।",
            ]),
            ("ভিডিওর কমেন্ট", [
                "প্রতিটি ভিডিওর নিচে কমেন্ট খোলা থাকে — ইউটিউব বা টিকটকে সরাসরি লিখতে পারেন।",
            ]),
            ("পাঠানোর আগে", [
                "আপনার ব্যক্তিগত তথ্য (পাসওয়ার্ড, ওটিপি, ব্যাংক কার্ড) কখনো শেয়ার করবেন না — আমরা সেগুলো চাই না।",
            ]),
        ],
        "faq": [
            ("উত্তর কতদিনে পাব?", "সাধারণত কয়েক দিনের মধ্যে উত্তর দেওয়ার চেষ্টা করা হয়। সব ইমেইলের উত্তর আলাদা করে দেওয়া সম্ভব নাও হতে পারে।"),
            ("ভিডিও বানানোর জন্য টাকা লাগে?", "না। আইডিয়া পাঠানো সম্পূর্ণ ফ্রি, আর কোনো টাকা চাওয়া হলে সেটা আমরা কখনো করি না।"),
        ],
        "related": [("schedule", "নতুন ভিডিও কখন আসে"), ("beginners", "টেক না জানলেও বুঝবেন কীভাবে")],
    },
    {
        "slug": "ai-terms",
        "h1": "AI-র সহজ শব্দ: প্রম্পট, মডেল, API, ক্লাউড",
        "crumb": "শব্দের অভিধান",
        "title": "AI-র শব্দ সহজ বাংলায় — প্রম্পট, মডেল, API, ক্লাউডের মানে",
        "desc": "AI আর ইন্টারনেটের খবরে যে শব্দগুলো শুনে থমকে যান — প্রম্পট, মডেল, API, ক্লাউড, ফিশিং, VPN — এক লাইনে সহজ বাংলায় তাদের মানে।",
        "lead": "খবর পড়তে গিয়ে যেসব শব্দে আটকে যান, এক লাইনে সেগুলোর সহজ মানে।",
        "body": [
            ("AI-র শব্দ", [
                "<b>প্রম্পট</b> — AI-কে যা লিখে বা বলে কাজ দেওয়া হয়। যেমন “এই ছবিটা বর্ণনা করো”।",
                "<b>মডেল</b> — যে বিশাল হিসাবের জাল দিয়ে AI উত্তর তৈরি করে।",
                "<b>API</b> — এক সফটওয়্যার আরেকটাকে ডেটা দেওয়ার দরজা।",
            ]),
            ("ইন্টারনেটের শব্দ", [
                "<b>ক্লাউড</b> — ইন্টারনেটে রাখা সার্ভার, নিজের ফোনের ভেতরে নয়।",
                "<b>ক্যাশে</b> — দ্রুত খোলার জন্য জমিয়ে রাখা অস্থায়ী ডেটা।",
                "<b>ব্যাকআপ</b> — ফাইল হারিয়ে গেলে ফিরিয়ে আনার জন্য রাখা কপি।",
            ]),
            ("নিরাপত্তার শব্দ", [
                "<b>ফিশিং</b> — ভুয়া লিংক দিয়ে পাসওয়ার্ড হাতিয়ে নেওয়ার চেষ্টা।",
                "<b>VPN</b> — আপনার ইন্টারনেট ট্রাফিক ঘুরিয়ে পাঠানোর পথ।",
            ]),
        ],
        "faq": [
            ("প্রম্পট আর মডেলের পার্থক্য কী?", "প্রম্পট হলো আপনি AI-কে যা লিখে বলেন, আর মডেল হলো সেই সিস্টেম যেটা আপনার কথার উত্তর বানায়।"),
            ("API মানে কী?", "এক সফটওয়্যার আরেকটাকে ডেটা দেওয়ার দরজা — যেমন আপনার অ্যাপের সঙ্গে অন্য সার্ভিসের সংযোগ।"),
            ("ক্যাশে মুছে ফেলা কি ভালো?", "অ্যাপ আটকে গেলে ক্যাশে মুছে দেখতে পারেন — এটা অস্থায়ী ডেটা, মুছলে ফাইল হারায় না।"),
        ],
        "related": [("beginners", "টেক না জানলেও বুঝবেন কীভাবে"), ("video-free", "ভিডিও দেখতে টাকা লাগে?")],
    },
]

PAGE = """<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="{base}/qa/{slug}.html" />
<meta name="theme-color" content="#12100D" />
<meta name="robots" content="index,follow,max-image-preview:large" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Tech 70 Second" />
<meta property="og:locale" content="bn_BD" />
<meta property="og:url" content="{base}/qa/{slug}.html" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:image" content="{base}/assets/og-image.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="{base}/assets/og-image.jpg" />
<link rel="icon" href="../assets/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="../assets/favicon-32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="../assets/apple-touch-icon.png" />
<link rel="manifest" href="../manifest.webmanifest" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&display=swap" rel="stylesheet" />
<script type="application/ld+json">{ld}</script>
<style>
:root{{--bg:#12100D;--surface:#191612;--surface-2:#1F1B16;--line:rgba(244,239,231,.09);--line-2:rgba(244,239,231,.16);--text:#F3EEE6;--text-2:#BDB2A2;--text-3:#8B8175;--accent:#E9A85A;--accent-soft:rgba(233,168,90,.16);--r-card:14px}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{-webkit-text-size-adjust:100%}}
body{{background:var(--bg);color:var(--text-2);font-family:"Hind Siliguri",system-ui,-apple-system,"Noto Sans Bengali",sans-serif;line-height:1.75;font-size:17px}}
a{{color:var(--accent)}}
.wrap{{width:min(760px,100% - 40px);margin-inline:auto}}
header.top{{border-bottom:1px solid var(--line);padding:18px 0}}
.top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px}}
.brand{{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text);font-weight:600;font-size:17px}}
.brand img{{width:28px;height:28px;border-radius:6px}}
.back{{font-size:15px;text-decoration:none;color:var(--text-2);border:1px solid var(--line-2);border-radius:999px;padding:6px 14px}}
.back:hover{{color:var(--text);border-color:var(--accent)}}
main{{padding:44px 0 56px}}
.crumb{{font-size:14px;color:var(--text-3);letter-spacing:.02em;margin-bottom:10px}}
h1{{font-size:clamp(26px,5vw,38px);line-height:1.25;font-weight:600;color:var(--text);margin-bottom:14px}}
.lead{{font-size:19px;color:var(--text-2);margin-bottom:30px}}
h2{{font-size:20px;color:var(--text);font-weight:600;margin:28px 0 10px;padding-top:22px;border-top:1px solid var(--line)}}
main p, main li{{color:var(--text-2)}}
main p{{margin-bottom:10px}}
ul{{list-style:none}}
li{{position:relative;padding-left:16px;margin-bottom:8px}}
li::before{{content:"";position:absolute;left:0;top:.85em;width:6px;height:6px;border-radius:50%;background:var(--accent);opacity:.7}}
.gloss li b{{color:var(--text);font-weight:600}}
.faq{{border:1px solid var(--line);border-radius:var(--r-card);background:var(--surface);padding:6px 18px;margin-top:14px}}
.faq details{{border-bottom:1px solid var(--line);padding:14px 0}}
.faq details:last-child{{border-bottom:0}}
.faq summary{{cursor:pointer;color:var(--text);font-weight:500;list-style:none;display:flex;justify-content:space-between;gap:14px}}
.faq summary::-webkit-details-marker{{display:none}}
.faq summary::after{{content:"+";color:var(--accent);font-size:20px;line-height:1}}
.faq details[open] summary::after{{content:"–"}}
.faq details p{{margin-top:8px}}
.related{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:16px}}
.related a{{display:block;text-decoration:none;border:1px solid var(--line);border-radius:var(--r-card);background:var(--surface);padding:16px 18px;color:var(--text);line-height:1.5}}
.related a:hover{{border-color:var(--accent)}}
.socials{{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}}
.socials a{{text-decoration:none;font-size:15px;border:1px solid var(--line-2);border-radius:999px;padding:7px 16px;color:var(--text-2)}}
.socials a:hover{{border-color:var(--accent);color:var(--text)}}
footer{{border-top:1px solid var(--line);padding:22px 0 34px;font-size:14px;color:var(--text-3)}}
footer a{{color:var(--text-2)}}
</style>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="../#top"><img src="../assets/logo-56.png" alt="Tech 70 Second লোগো" width="28" height="28" />Tech 70 Second</a>
    <a class="back" href="../#faq">← সব প্রশ্নোত্তর</a>
  </div>
</header>
<main class="wrap">
  <p class="crumb">{crumb}</p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
{body}
  <h2>ছোট প্রশ্ন, ছোট উত্তর</h2>
  <div class="faq">
{faq}
  </div>
  <h2>এগুলোও কাজে লাগবে</h2>
  <div class="related">
{related}
  </div>
  <div class="socials">
    <a href="{yt}" target="_blank" rel="noopener">ইউটিউব @tech70second</a>
    <a href="{tt}" target="_blank" rel="noopener">টিকটক @tech70second</a>
    <a href="{fb}" target="_blank" rel="noopener">ফেসবুক পেজ</a>
    <a href="{mail}">ইমেইল করুন</a>
  </div>
</main>
<footer class="wrap">
  <p>© ২০২৬ Tech 70 Second — <a href="../">বাংলায় টেক, AI ও প্রযুক্তির খবর</a></p>
</footer>
</body>
</html>
"""


def build(q):
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "FAQPage",
                "@id": f"{BASE}/qa/{q['slug']}.html#faq",
                "mainEntity": [
                    {"@type": "Question", "name": a,
                     "acceptedAnswer": {"@type": "Answer", "text": b}}
                    for a, b in q["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{BASE}/qa/{q['slug']}.html#crumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Tech 70 Second",
                     "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": q["h1"],
                     "item": f"{BASE}/qa/{q['slug']}.html"},
                ],
            },
        ],
    }
    body_html = ""
    for head, items in q["body"]:
        cls = ' class="gloss"' if q["slug"] == "ai-terms" else ""
        body_html += f"  <h2>{head}</h2>\n  <ul{cls}>\n"
        for it in items:
            body_html += f"    <li>{it}</li>\n"
        body_html += "  </ul>\n"
    faq_html = "\n".join(
        f"    <details><summary>{a}</summary><p>{b}</p></details>" for a, b in q["faq"]
    )
    rel_html = "\n".join(
        f'    <a href="{s}.html">{t} →</a>' for s, t in q["related"]
    )
    page = PAGE.format(
        title=q["title"], desc=q["desc"], base=BASE, slug=q["slug"],
        crumb=q["crumb"], h1=q["h1"], lead=q["lead"], body=body_html,
        faq=faq_html, related=rel_html,
        ld=json.dumps(ld, ensure_ascii=False),
        yt=YT, tt=TT, fb=FB, mail=MAIL,
    )
    return page


def main():
    OUT.mkdir(exist_ok=True)
    for q in QA:
        (OUT / f"{q['slug']}.html").write_text(build(q), encoding="utf-8")
        print("wrote", f"qa/{q['slug']}.html")
    # sitemap-এ ঢোকানোর জন্য তালিকা
    (OUT / "list.json").write_text(
        json.dumps([{"slug": q["slug"], "h1": q["h1"], "crumb": q["crumb"]} for q in QA],
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(QA)} টা প্রশ্নোত্তর পেজ তৈরি হলো")


if __name__ == "__main__":
    main()
