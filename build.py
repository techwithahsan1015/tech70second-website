#!/usr/bin/env python3
"""
Tech 70 Second — সাইটের ডাইনামিক অংশ বানায়।

videos.json-এর data থেকে:
  • হিরোর "প্রকাশিত ভিডিও" কাউন্টার (বাংলা সংখ্যায়)
  • ভিডিও সেকশনের কার্ডগুলো (নতুন → পুরোনো ক্রমে, সাথে "আসছে" প্লেসহোল্ডার)

চালান:  python3 build.py          # index.html আপডেট করে
        python3 build.py --check  # শুধু ইউটিউবের সাথে মিলিয়ে দেখে, কিছু বদলায় না

ইউটিউব চ্যানেলের RSS-এর সাথে ক্রসচেক করে, যাতে সাইট আর চ্যানেল আলাদা না হয়ে যায়।
"""

import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
HTML = HERE / "index.html"
DATA = HERE / "videos.json"
CHANNEL = "UCyzhBpvUq_HDUC1WbmYykdg"

BN = "০১২৩৪৫৬৭৮৯"


def bn(n):
    return "".join(BN[int(d)] if d.isdigit() else d for d in str(n))


def channel_video_ids():
    """ইউটিউবে এখন পাবলিক কতগুলো ভিডিও আছে — RSS থেকে। না পেলে None।"""
    url = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        xml = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", "ignore")
        return re.findall(r"<yt:videoId>([^<]+)</yt:videoId>", xml)
    except Exception as exc:  # noqa: BLE001
        print(f"  (RSS পড়া যায়নি: {exc})")
        return None


PLAY_SVG = (
    '<span class="play"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">'
    '<polygon points="6 3 20 12 6 21 6 3"/></svg></span>'
)


def card_reel(r):
    tag_cls = " new" if r.get("badge") == "নতুন" else ""
    return f"""        <a class="vid" href="https://youtube.com/shorts/{r['yt']}" target="_blank" rel="noopener">
          <div class="thumb">
            <img src="{r['thumb']}" alt="{r['alt']}" width="1280" height="720" loading="lazy" decoding="async">
            <span class="tag{tag_cls}">{r['badge']}</span>
            {PLAY_SVG}
          </div>
          <div class="fill" style="--w:100%"><i style="width:100%"></i></div>
          <div class="vid-body">
            <h3>{r['title']}</h3>
            <p class="meta">{r['platform']} · {r['duration']}</p>
          </div>
        </a>"""


def card_soon(title):
    return f"""        <a class="vid" href="https://www.youtube.com/@tech70second" target="_blank" rel="noopener">
          <div class="thumb">
            <span class="tag">আসছে</span>
            {PLAY_SVG}
          </div>
          <div class="fill"><i style="width:0"></i></div>
          <div class="vid-body">
            <h3>{title}</h3>
            <p class="meta">ইউটিউব · আসছে</p>
          </div>
        </a>"""


def main():
    check_only = "--check" in sys.argv
    data = json.loads(DATA.read_text(encoding="utf-8"))
    reels = sorted(data["reels"], key=lambda r: r["date"], reverse=True)

    # শুধু প্রথম কার্ডটাই "নতুন"
    for i, r in enumerate(reels):
        if i > 0 and r.get("badge") == "নতুন":
            r["badge"] = "আগের পর্ব"

    count = len(reels)
    print(f"videos.json: {count} টা পাবলিশড রিল")

    live = channel_video_ids()
    if live is not None:
        print(f"ইউটিউব চ্যানেলে পাবলিক শর্টস: {len(live)} টা")
        missing = [r["yt"] for r in reels if r["yt"] not in live]
        if missing:
            print(f"  ⚠ সাইটে আছে কিন্তু ইউটিউবে নেই: {', '.join(missing)}")
        extra = [v for v in live if v not in {r["yt"] for r in reels}]
        if extra:
            print(f"  ⚠ ইউটিউবে আছে কিন্তু সাইটে নেই: {', '.join(extra)} — videos.json-এ যোগ করুন")

    if check_only:
        return 0

    cards = [card_reel(r) for r in reels]
    soon = list(data.get("upcoming", []))
    need = max(0, int(data.get("slots", 5)) - len(cards))
    cards += [card_soon(t) for t in soon[:need]]

    html = HTML.read_text(encoding="utf-8")

    s_mark, e_mark = "<!--VIDS:START-->", "<!--VIDS:END-->"
    if s_mark in html and e_mark in html:
        html = re.sub(
            re.escape(s_mark) + r".*?" + re.escape(e_mark),
            s_mark + "\n" + "\n".join(cards) + "\n        " + e_mark,
            html,
            flags=re.S,
        )
    else:
        raise SystemExit("index.html-এ VIDS:START/END মার্কার পাওয়া যায়নি")

    # হিরোর কাউন্টার
    html = re.sub(
        r'(<b data-stat="videos">)[^<]*(</b>)',
        lambda m: m.group(1) + bn(count) + m.group(2),
        html,
    )

    # "আসছে" কার্ডের সংখ্যা বদলালে ফুটারের লেখাও ঠিক থাকবে
    HTML.write_text(html, encoding="utf-8")
    print(f"index.html আপডেট: {len(cards)} কার্ড, কাউন্টার = {bn(count)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
