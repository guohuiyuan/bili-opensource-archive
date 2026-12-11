# -*- coding: utf-8 -*-
"""抓取 B 站指定 UP 主（mid）空间的全部投稿视频及其简介全文。

流程：
1. /x/web-interface/nav 取 WBI 密钥（img_key / sub_key）
2. /x/space/wbi/arc/search 翻页取全量视频列表（bvid / 标题 / 发布时间）
3. /x/web-interface/view?bvid= 逐个取简介（desc + desc_v2）

产物：data/raw/space_list.json、data/raw/videos.json
用法：python scripts/fetch_bili_space.py [--mid 3493078960703680]
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COOKIE_FILE = os.environ.get(
    "BILI_COOKIE_FILE",
    r"C:\Users\guohuiyuan\code\aiwork\bili-gorden-sun\.bili_cookie",
)

MIXIN_KEY_ENC_TAB = [
    46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35, 27, 43, 5, 49,
    33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13, 37, 48, 7, 16, 24, 55, 40,
    61, 26, 17, 0, 1, 60, 51, 30, 4, 22, 25, 54, 21, 56, 59, 6, 63, 57, 62, 11,
    36, 20, 34, 44, 52,
]

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def load_cookie():
    with open(COOKIE_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()


def make_session(cookie):
    s = requests.Session()
    s.headers.update(
        {
            "User-Agent": UA,
            "Referer": "https://space.bilibili.com/",
            "Origin": "https://space.bilibili.com",
            "Cookie": cookie,
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9",
        }
    )
    return s


def get_mixin_key(orig: str) -> str:
    return "".join(orig[i] for i in MIXIN_KEY_ENC_TAB)[:32]


def wbi_sign(params: dict, img_key: str, sub_key: str) -> dict:
    orig = img_key + sub_key
    mixin_key = get_mixin_key(orig)
    params = dict(params)
    params["wts"] = int(time.time())
    params = {
        k: "".join(ch for ch in str(v) if ch not in "!'()*")
        for k, v in sorted(params.items())
    }
    query = urllib.parse.urlencode(params)
    params["w_rid"] = hashlib.md5((query + mixin_key).encode()).hexdigest()
    return params


def fetch_wbi_keys(s):
    r = s.get("https://api.bilibili.com/x/web-interface/nav", timeout=20)
    data = r.json()
    wbi = data.get("data", {}).get("wbi_img", {})
    img_url = wbi.get("img_url", "")
    sub_url = wbi.get("sub_url", "")
    img_key = img_url.rsplit("/", 1)[-1].split(".")[0]
    sub_key = sub_url.rsplit("/", 1)[-1].split(".")[0]
    is_login = data.get("data", {}).get("isLogin", False)
    uname = data.get("data", {}).get("uname", "")
    print(f"[wbi] isLogin={is_login} uname={uname} img_key={img_key[:8]}...")
    return img_key, sub_key


def fetch_list(s, mid, img_key, sub_key):
    """翻页取全部投稿视频元信息。"""
    all_videos = []
    pn = 1
    total = None
    while True:
        params = wbi_sign(
            {
                "mid": mid,
                "ps": 30,
                "pn": pn,
                "order": "pubdate",
                "platform": "web",
                "web_location": 1550101,
                "dm_img_list": "[]",
                "dm_img_str": "V2ViR0wgMS4wIChPcGVuR0wgRVMgMi4wIENocm9taXVtKQ",
                "dm_cover_img_str": "QU5HTEUgKE5WSURJQSwgTlZJRElBIEdlRm9yY2UgUlRYIDMwNjAgKDB4MDAwMDI2YjApIERpcmVjdDNEMTEgdnNfNV8wIHBzXzVfMCwgRDNEMTEpR29vZ2xlIEluYy4gKE5WSURJQS",
                "dm_img_inter": '{"ds":[],"wh":[0,0,0],"of":[0,0,0]}',
            },
            img_key,
            sub_key,
        )
        url = "https://api.bilibili.com/x/space/wbi/arc/search?" + urllib.parse.urlencode(params)
        r = s.get(url, timeout=20)
        j = r.json()
        code = j.get("code")
        if code != 0:
            print(f"[list] pn={pn} 失败 code={code} msg={j.get('message')}")
            if code == -352:
                raise SystemExit("被风控（-352），请更换 cookie 或稍后重试")
            break
        data = j.get("data", {})
        page = data.get("page", {})
        if total is None:
            total = page.get("count")
            print(f"[list] 共 {total} 个视频")
        vlist = data.get("list", {}).get("vlist", [])
        if not vlist:
            break
        all_videos.extend(vlist)
        print(f"[list] pn={pn} +{len(vlist)} 累计 {len(all_videos)}")
        if len(all_videos) >= (total or 0):
            break
        pn += 1
        time.sleep(1.2)
    return all_videos, total


def fetch_view(s, bvid):
    """取单个视频详情（含完整简介）。"""
    for attempt in range(3):
        try:
            r = s.get(
                "https://api.bilibili.com/x/web-interface/view",
                params={"bvid": bvid},
                timeout=20,
            )
            j = r.json()
            if j.get("code") == 0:
                return j["data"]
            print(f"[view] {bvid} code={j.get('code')} msg={j.get('message')}")
        except Exception as e:  # noqa: BLE001
            print(f"[view] {bvid} 异常 {e}")
        time.sleep(2 + attempt * 2)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mid", default="3493078960703680")
    args = ap.parse_args()

    cookie = load_cookie()
    s = make_session(cookie)
    img_key, sub_key = fetch_wbi_keys(s)

    vlist, total = fetch_list(s, args.mid, img_key, sub_key)
    raw_dir = os.path.join(ROOT, "data", "raw")
    os.makedirs(raw_dir, exist_ok=True)
    with open(os.path.join(raw_dir, "space_list.json"), "w", encoding="utf-8") as f:
        json.dump({"mid": args.mid, "count": total, "vlist": vlist}, f, ensure_ascii=False, indent=2)
    print(f"[save] space_list.json {len(vlist)} 条")

    videos = []
    for i, v in enumerate(vlist, 1):
        bvid = v.get("bvid")
        detail = fetch_view(s, bvid)
        desc = ""
        if detail:
            d2 = detail.get("desc_v2") or []
            if d2:
                desc = "\n".join(x.get("raw_text", "") for x in d2 if x.get("raw_text"))
            desc = desc or detail.get("desc", "")
        videos.append(
            {
                "bvid": bvid,
                "aid": v.get("aid"),
                "title": v.get("title"),
                "created": v.get("created"),
                "length": v.get("length"),
                "play": v.get("play"),
                "url": f"https://www.bilibili.com/video/{bvid}",
                "desc": desc,
            }
        )
        print(f"[view] {i}/{len(vlist)} {bvid} desc={len(desc)}字")
        time.sleep(0.8)

    with open(os.path.join(raw_dir, "videos.json"), "w", encoding="utf-8") as f:
        json.dump(videos, f, ensure_ascii=False, indent=2)
    print(f"[save] videos.json {len(videos)} 条")


if __name__ == "__main__":
    sys.exit(main())
