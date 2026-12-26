# Tech 70 Second — ওয়েবসাইট

বাংলায় টেক, AI ও প্রযুক্তির খবর — সাইটের সোর্স কোড।

**লাইভ সাইট:** https://tech70second.surge.sh

## কী কী আছে

| ফাইল | কাজ |
|---|---|
| `index.html` | মূল পেজ — সিঙ্গেল ফাইল, সব CSS ভেতরের `<style>` ব্লকে, ভিডিও কার্ডের ডেটা `videos.json` থেকে |
| `qa/*.html` | ৫টা প্রশ্নোত্তর পেজ (ভিডিও ফ্রি, একদম শুরু, রুটিন, আইডিয়া পাঠানো, AI পরিভাষা) |
| `sitemap.xml`, `robots.txt` | সার্চ ইঞ্জিনের জন্য |
| `assets/` | লোগো, ফেভিকন, থাম্বনেইল, `stats.json` (ভিউ/সাবস্ক্রাইবার সংখ্যা) |
| `404.html`, `manifest.webmanifest` | ৪০৪ পেজ ও PWA ম্যানিফেস্ট |
| `google0fa8cc76bf5d7f50.html` | Google Search Console ভেরিফিকেশন ফাইল |
| `build.py`, `make_qa.py`, `seo_fix*.py`, `videos.json` | সাইট বানানো/আপডেট করার স্ক্রিপ্ট ও ডেটা |

## ডিপ্লয়

```bash
cd site
surge . tech70second.surge.sh
```

`surge`-এ `.surgeignore` অনুযায়ী `*.py`, `*.bak-*`, `.surge/` বাদ যায়, তাই স্ক্রিপ্টগুলো লাইভ সাইটে যায় না।

> **নোট:** `*.surge.sh` সাবডোমেইনে surge.sh নিজের robots.txt দিয়ে `Disallow: /` পাঠায় — সাইট গুগলে ইনডেক্স হয় না।
> কাস্টম ডোমেইন বা অন্য হোস্টিংয়ে (Cloudflare Pages / Netlify) নিলেই ইন্ডেক্সিং চালু হবে।

## কনটেন্ট

- প্রতিটা ভিডিও ৭০ সেকেন্ডের বাংলা শর্টস — YouTube Shorts ও TikTok @tech70second-এ প্রকাশিত
- নতুন ভিডিও এলে `videos.json` + `assets/stats.json` আপডেট করে আবার ডিপ্লয়
- ডিজাইনের ভিত্তি: [unslop](https://github.com/heydamir/unslop) (CC BY 4.0)

---

© Tech 70 Second
