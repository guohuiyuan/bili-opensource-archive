# -*- coding: utf-8 -*-
"""为提取到的仓库补充 GitHub 元数据（stars / 语言 / 简介 / 是否存活），并生成 README。

用法：
  python scripts/build_archive.py            # 增量补元数据 + 重建 README
  python scripts/build_archive.py --refresh  # 强制重新拉取全部元数据
"""
import argparse
import csv
import json
import os
import re
import sys
import time
from collections import OrderedDict
from datetime import datetime, timezone

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
RAW = os.path.join(DATA, "raw")
CACHE = os.path.join(RAW, "gh_repos.json")
TOKEN = os.environ.get("GITHUB_TOKEN") or ""

MID = "3493078960703680"
SPACE = f"https://space.bilibili.com/{MID}"

# GitHub API 判定不存在 / 私有 → 从主表剔除（多半是简介里的笔误或非仓库写法）
# 已知误判：简介里用斜杠并列两个工具名（如 markdownlint/textlint）
MANUAL_DROP = {"markdownlint/textlint"}

# 判断「这一期是不是在推荐开源项目」：标题里出现这些词但简介没留地址 → 列入待补
OPEN_SRC_RE = re.compile(
    r"github|开源|stars|star\b|仓库|项目推荐|docker|搭建|gitee", re.I
)

# 《大肥鱼开源榜》一期塞二三十个项目，噪音过大，整期不计入
EXCLUDE_TITLE_RE = re.compile(r"大肥鱼开源榜")

# 明确不算开源推荐、也不进待补的期数
EXCLUDE_BV = {"BV1TfPDzSEeQ", "BV1SG4y1d7Nx"}

# 简介没写地址、但已确认的期数：BV → [(repo, 说明)]
MANUAL_REPOS = {
    "BV1KE1hzhEQ3": [("itorr/nbnhhsh", "4 个字母敲进去翻译一屏黑话")],
    "BV1hf12zEEQ9": [("sol1560/Captae", "12 个 AI 工具 + 离线字幕素材库")],
    "BV1W91szGEQs": [("eternity4719/HowToLiveBetter", "774 条高性价比人生指南")],
    "BV1684y1A76v": [("FloatTech/ZeroBot-Plugin", "Go 语言 QQ 机器人框架")],
}

# B 站之外的推广（抖音等），人工登记；created 为空表示发布日没取到
EXTRA_ENTRIES = [
    {
        "repo": "BilibiliSponsorBlock/plugin",
        "platform": "抖音",
        "url": "https://www.douyin.com/video/7717537303664626979",
        "title": "看B站总被恰饭打断？953星开源神器BilibiliSponsorBlock自动跳广告",
        "created": 1796875200,  # 2026-12-10
        "note": "小电视空降助手（B 站恰饭/片头片尾自动空降）",
    },
]


def gh_headers():
    h = {"Accept": "application/vnd.github+json", "User-Agent": "bili-gh-archive"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    return h


def load_cache():
    if os.path.exists(CACHE):
        with open(CACHE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(c):
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(c, f, ensure_ascii=False, indent=2)


def fetch_repo(full_name, cache, refresh=False):
    key = full_name.lower()
    if not refresh and key in cache:
        return cache[key]
    info = {"repo": full_name, "exists": False}
    for attempt in range(3):
        try:
            r = requests.get(
                f"https://api.github.com/repos/{full_name}",
                headers=gh_headers(),
                timeout=20,
            )
            if r.status_code == 200:
                d = r.json()
                info = {
                    "repo": full_name,
                    "exists": True,
                    "url": d.get("html_url"),
                    "stars": d.get("stargazers_count"),
                    "forks": d.get("forks_count"),
                    "language": d.get("language"),
                    "description": (d.get("description") or "").strip(),
                    "topics": d.get("topics") or [],
                    "archived": d.get("archived", False),
                    "pushed_at": d.get("pushed_at"),
                    "created_at": d.get("created_at"),
                    "license": (d.get("license") or {}).get("spdx_id"),
                }
                break
            if r.status_code == 404:
                info = {"repo": full_name, "exists": False, "error": "404"}
                break
            if r.status_code == 403:
                print(f"  [warn] {full_name} 403 限流，稍后重试")
                time.sleep(20)
                continue
            info = {"repo": full_name, "exists": False, "error": str(r.status_code)}
            break
        except Exception as e:  # noqa: BLE001
            print(f"  [err] {full_name} {e}")
            time.sleep(2 + attempt * 2)
    cache[key] = info
    return info


def fmt_ts(ts):
    if not ts:
        return ""
    return datetime.fromtimestamp(int(ts), tz=timezone.utc).astimezone().strftime("%Y-%m-%d")


def fmt_stars(n):
    if n is None:
        return ""
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def cut(s, n):
    s = esc(s)
    if len(s) <= n:
        return s
    return s[:n].rstrip() + "…"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    args = ap.parse_args()

    projects = json.load(open(os.path.join(DATA, "projects.json"), encoding="utf-8"))
    videos = json.load(open(os.path.join(DATA, "videos.json"), encoding="utf-8"))
    cache = load_cache()

    # ---- 期数层面的过滤与人工补录 ----
    excluded = {
        v["bvid"] for v in videos
        if EXCLUDE_TITLE_RE.search(v["title"] or "") or v["bvid"] in EXCLUDE_BV
    }
    projects = [p for p in projects if p["video_bvid"] not in excluded]
    vmap = {v["bvid"]: v for v in videos}
    for bv, items in MANUAL_REPOS.items():
        if bv in excluded or bv not in vmap:
            continue
        v = vmap[bv]
        for repo, note in items:
            projects.append(
                {
                    "repo": repo,
                    "url": f"https://github.com/{repo}",
                    "owner": repo.split("/")[0],
                    "name": repo.split("/")[1],
                    "video_bvid": bv,
                    "video_url": v["url"],
                    "video_title": v["title"],
                    "video_created": v["created"],
                    "video_length": v["length"],
                    "context": f"人工确认（简介未写地址）：{note}",
                    "manual": True,
                }
            )
    print(f"排除 {len(excluded)} 期（大肥鱼开源榜/指定不算），人工补录 "
          f"{sum(len(x) for b, x in MANUAL_REPOS.items() if b not in excluded)} 条")

    # B 站之外的推广（抖音）直接登记，video_bvid 留空
    for e in EXTRA_ENTRIES:
        projects.append(
            {
                "repo": e["repo"],
                "url": f"https://github.com/{e['repo']}",
                "owner": e["repo"].split("/")[0],
                "name": e["repo"].split("/")[1],
                "video_bvid": "",
                "video_url": e["url"],
                "video_title": e["title"],
                "video_created": e.get("created"),
                "video_length": "",
                "context": f"人工登记（{e['platform']} 端）：{e.get('note', '')}",
                "manual": True,
                "platform": e["platform"],
            }
        )
    print(f"其他平台登记 {len(EXTRA_ENTRIES)} 条")

    uniq = OrderedDict()
    for p in projects:
        k = p["repo"].lower()
        uniq.setdefault(k, p["repo"])

    print(f"待校验仓库 {len(uniq)} 个（缓存 {len(cache)}）")
    meta = {}
    for i, (k, name) in enumerate(uniq.items(), 1):
        cached = k in cache and not args.refresh
        m = fetch_repo(name, cache, args.refresh)
        meta[k] = m
        flag = "ok" if m.get("exists") else "MISS"
        print(f"  [{i}/{len(uniq)}] {flag:<4} {name} {fmt_stars(m.get('stars'))}" + (" (cached)" if cached else ""))
        if not cached:
            save_cache(cache)
            time.sleep(0.4)
    save_cache(cache)

    # ---- 主表：去重仓库 + 首次推荐视频 ----
    first_seen = {}
    for p in sorted(projects, key=lambda x: x["video_created"] or 0):
        k = p["repo"].lower()
        if k not in first_seen:
            first_seen[k] = p

    master = []
    dropped = []
    for k, p in first_seen.items():
        m = meta.get(k, {})
        if p["repo"].lower() in MANUAL_DROP or not m.get("exists"):
            dropped.append({"repo": p["repo"], "video": p["video_bvid"], "title": p["video_title"]})
            continue
        refs = [x for x in projects if x["repo"].lower() == k]
        refs.sort(key=lambda x: x["video_created"] or 0)
        master.append(
            {
                "repo": p["repo"],
                "url": f"https://github.com/{p['repo']}",
                "stars": m.get("stars"),
                "language": m.get("language"),
                "description": m.get("description") or "",
                "archived": m.get("archived", False),
                "pushed_at": m.get("pushed_at"),
                "license": m.get("license"),
                "first_video_bvid": refs[0]["video_bvid"],
                "first_video_title": refs[0]["video_title"],
                "first_video_url": refs[0]["video_url"],
                "first_video_created": refs[0]["video_created"],
                "platform": refs[0].get("platform", "B站"),
                "video_count": len(refs),
                "video_bvids": [r["video_bvid"] for r in refs if r["video_bvid"]],
            }
        )
    # 按「首次推荐时间」倒序，最近推荐的排在最前；日期未知（抖音）置顶
    master.sort(key=lambda x: (-(x["first_video_created"] or 4102444800),
                               -(x["stars"] or 0), x["repo"].lower()))

    with open(os.path.join(DATA, "repos.json"), "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)
    with open(os.path.join(DATA, "repos.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["repo", "url", "stars", "language", "description", "archived",
                    "pushed_at", "first_video_bvid", "first_video_title", "video_count"])
        for x in master:
            w.writerow([x["repo"], x["url"], x["stars"], x["language"], x["description"],
                        x["archived"], x["pushed_at"], x["first_video_bvid"],
                        x["first_video_title"], x["video_count"]])

    print(f"主表 {len(master)} 个仓库；剔除 {len(dropped)} 条 -> {[d['repo'] for d in dropped]}")

    # ---- 生成 README ----
    lines = []
    A = lines.append
    total_stars = sum(x["stars"] or 0 for x in master)
    dated = [v for v in videos if v["created"]]
    span = f"{fmt_ts(min(v['created'] for v in dated))} ~ {fmt_ts(max(v['created'] for v in dated))}"

    # 只有「确实给出仓库地址」的期数才算开源推荐期，其余（旅游/舞蹈/闲聊）一律不入表
    def valid_repos(bvid):
        out, seen = [], set()
        for r in projects:
            if r["video_bvid"] != bvid:
                continue
            k = r["repo"].lower()
            if k in seen:
                continue
            seen.add(k)
            m = meta.get(k, {})
            if k in MANUAL_DROP or not m.get("exists"):
                continue
            out.append((r["repo"], m))
        return out

    src_videos = []
    for v in videos:
        rows = valid_repos(v["bvid"])
        if rows:
            src_videos.append((v, rows))
    src_videos.sort(key=lambda t: -(t[0]["created"] or 0))

    # B 站之外的推广条目（抖音等）
    extra_rows = []
    for e in EXTRA_ENTRIES:
        m = meta.get(e["repo"].lower(), {})
        if m.get("exists"):
            extra_rows.append((e, m))

    # 标题明显是开源推荐、但简介里没留地址的期数 → 单独列在末尾待补
    has_repo = {p["video_bvid"] for p in projects}
    pending = [
        v for v in videos
        if v["bvid"] not in has_repo
        and v["bvid"] not in excluded
        and OPEN_SRC_RE.search(v["title"] or "")
    ]
    pending.sort(key=lambda x: -(x["created"] or 0))

    A("# 小锅饭 · B站开源推荐档案")
    A("")
    A("把 B 站 UP 主 [@小锅饭Official](%s) 每期视频简介里推荐过的 GitHub 开源项目，全部抓下来做成可检索的档案。" % SPACE)
    A("每条记录都保留**出处视频**（BV 号 + 标题 + 发布时间）和**简介原文片段**，方便回到原片核对。")
    A("")
    A("| 统计项 | 数值 |")
    A("|---|---|")
    A(f"| UP 主空间 | [{MID}]({SPACE}) |")
    A(f"| 推荐内容 | **B 站 {len(src_videos)} 期**（空间共 {len(videos)} 条投稿，其余为非开源内容）"
      f"{' + 抖音 ' + str(len(EXTRA_ENTRIES)) + ' 条' if EXTRA_ENTRIES else ''} |")
    A(f"| 去重仓库 | **{len(master)} 个**（累计 ★ {total_stars:,}） |")
    A(f"| 时间跨度 | {span} |")
    A(f"| 最近更新 | {datetime.now().strftime('%Y-%m-%d %H:%M')} |")
    A("")
    A("> 数据自动生成：`scripts/fetch_bili_space.py` → `scripts/extract_repos.py` → `scripts/build_archive.py`。")
    A("> 简介里的链接有 `https://github.com/owner/repo` 和裸写 `owner/repo` 两种形式，脚本都已覆盖；")
    A("> 所有仓库都通过了 GitHub API 校验（不存在的笔误写法会被剔除）。")
    A("> 一期塞进二三十个项目的《大肥鱼开源榜》噪音过大，未计入本档案。")
    A("> 两张表均按**推荐时间倒序**，最新一期在最上面。")
    A("")
    A("## 项目总表（按首次推荐时间倒序，{n} 个）".format(n=len(master)))
    A("")
    A("| # | 项目 | ★ | 语言 | 一句话简介 | 首次推荐 | 出处 |")
    A("|---:|---|---:|---|---|---|---|")
    for i, x in enumerate(master, 1):
        desc = cut(x["description"], 80)
        star_flag = " 🗄️" if x["archived"] else ""
        if x["first_video_bvid"]:
            src = f"[`{x['first_video_bvid']}`]({x['first_video_url']})"
        else:
            src = f"[{x['platform']}]({x['first_video_url']})"
        A(f"| {i} | [{x['repo']}]({x['url']}){star_flag} | {fmt_stars(x['stars'])} | "
          f"{x['language'] or '-'} | {desc or '-'} | {fmt_ts(x['first_video_created']) or '—'} | {src} |")
    A("")
    A(f"## 按视频归档（{len(src_videos)} 期，最近在前）")
    A("")
    for v, rows in src_videos:
        A(f"### {fmt_ts(v['created'])} · [{esc(v['title'])}]({v['url']})")
        A("")
        meta_bits = [f"`{v['bvid']}`", f"时长 {v['length']}"]
        if v.get("play") is not None:
            meta_bits.append(f"播放 {v['play']:,}")
        A("　".join(meta_bits))
        A("")
        A("| 项目 | ★ | 语言 | 简介 |")
        A("|---|---:|---|---|")
        for name, m in rows:
            A(f"| [{name}](https://github.com/{name}) | {fmt_stars(m.get('stars'))} | "
              f"{m.get('language') or '-'} | {cut(m.get('description'), 70) or '-'} |")
        A("")
        if v["bvid"] in MANUAL_REPOS:
            A("> 该期简介未写仓库地址，表格中的仓库由作者确认后补入。")
            A("")

    if extra_rows:
        A(f"## 其他平台推广（{len(extra_rows)} 条）")
        A("")
        A("B 站之外同步发过的推广，人工登记。")
        A("")
        A("| 日期 | 平台 | 视频 | 项目 | ★ |")
        A("|---|---|---|---|---:|")
        for e, m in extra_rows:
            A(f"| {fmt_ts(e.get('created')) or '—'} | {e['platform']} | [{esc(e['title'])}]({e['url']}) | "
              f"[{e['repo']}](https://github.com/{e['repo']}) | {fmt_stars(m.get('stars'))} |")
        A("")

    if pending:
        A(f"## 待补：标题提到开源项目但简介没留地址（{len(pending)} 期）")
        A("")
        A("这几期看标题是在推荐开源项目，但简介正文为空或没有写地址，脚本无法自动收录。补完简介后重跑即可。")
        A("")
        A("| 日期 | 视频 | 时长 |")
        A("|---|---|---|")
        for v in pending:
            A(f"| {fmt_ts(v['created'])} | [{esc(v['title'])}]({v['url']}) | {v['length']} |")
        A("")

    A("## 数据文件")
    A("")
    A("| 文件 | 说明 |")
    A("|---|---|")
    A("| `data/repos.json` / `data/repos.csv` | 去重后的仓库主表（含 stars、语言、首次推荐视频） |")
    A("| `data/projects.json` / `data/projects.csv` | 「视频 → 仓库」明细，含简介原文片段 |")
    A(f"| `data/videos.json` / `data/videos.csv` | {len(videos)} 条投稿清单（标题、时长、播放、命中仓库数） |")
    A("| `data/raw/videos.json` | 原始抓取结果（含每期简介全文） |")
    A("")
    A("## 复现")
    A("")
    A("```bash")
    A("# 1) 抓全量视频与简介（需要 B 站 cookie，见脚本内 BILI_COOKIE_FILE）")
    A("python scripts/fetch_bili_space.py --mid %s" % MID)
    A("# 2) 从简介中提取 GitHub 仓库")
    A("python scripts/extract_repos.py")
    A("# 3) 补 GitHub 元数据并重建 README（需 GITHUB_TOKEN，否则会限流）")
    A("python scripts/build_archive.py")
    A("```")
    A("")
    A("---")
    A("")
    A("## 许可证")
    A("")
    A("本仓库的抓取脚本与整理后的数据以 **GNU AGPL-3.0** 授权（见 [LICENSE](LICENSE)）。")
    A("被收录项目的代码版权归各自作者所有，请遵循各项目自身的开源许可。")

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"README.md 已生成：{len(src_videos)} 期开源推荐 / {len(master)} 个仓库 / 待补 {len(pending)} 期")


if __name__ == "__main__":
    sys.exit(main())
