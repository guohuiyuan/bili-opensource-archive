# -*- coding: utf-8 -*-
"""从视频简介中提取 GitHub 仓库地址，产出结构化档案数据。

输入：data/raw/videos.json（fetch_bili_space.py 产物）
输出：
  data/projects.json  —— 每条「视频 → 仓库」记录（含上下文片段）
  data/videos.json    —— 视频维度的汇总（含提取到的仓库数与引用他站视频）
  data/projects.csv / data/videos.csv
"""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

RE_URL = re.compile(
    r"(?:https?://)?(?:www\.)?github\.com/([A-Za-z0-9][A-Za-z0-9_.-]*)/([A-Za-z0-9][A-Za-z0-9_.-]*)",
    re.I,
)
# 裸 owner/repo：出现在「项目名：owner/repo」这类写法里
RE_BARE = re.compile(
    r"(?<![\w./@-])([A-Za-z0-9][A-Za-z0-9_.-]{1,38})/([A-Za-z0-9][A-Za-z0-9_.-]{1,58})(?![\w/.-])"
)
RE_BV = re.compile(r"BV[0-9A-Za-z]{10}")

# 裸写法误报过滤
BAD_OWNER = {
    "http", "https", "www", "com", "cn", "net", "org", "io", "co", "me",
    "and", "or", "per", "vs", "e", "g", "i", "n", "so", "if", "in", "on",
    "wasm", "web", "app", "api", "cdn", "ppt", "pdf", "ai", "ui", "os",
}
BAD_REPO = {
    "com", "cn", "net", "org", "html", "htm", "php", "jpg", "png", "mp4",
    "js", "css", "py", "io", "me", "co", "gov", "edu", "zip", "rar",
}


def clean_repo(owner, repo):
    repo = re.sub(r"\.git$", "", repo)
    repo = repo.rstrip(".,;:)'\"）】]，。")
    owner = owner.strip()
    if not owner or not repo:
        return None
    if owner.lower() in BAD_OWNER:
        return None
    if repo.lower() in BAD_REPO:
        return None
    if repo.isdigit() or owner.isdigit():
        return None
    # 排除 时间 03/00、日期 2026/01、纯数字比例
    if re.fullmatch(r"[\d.]+", owner) or re.fullmatch(r"[\d.]+", repo):
        return None
    # 排除文件名式 a/b.py 之类（保留 . 但要求有字母）
    if not re.search(r"[A-Za-z]", owner) or not re.search(r"[A-Za-z]", repo):
        return None
    return owner, repo


def snippet(text, key, width=60):
    i = text.lower().find(key.lower())
    if i < 0:
        return ""
    s = max(0, i - width)
    e = min(len(text), i + len(key) + width)
    return text[s:e].replace("\n", " ").strip()


def extract(text):
    """返回 [(owner, repo, 命中原文)]，按出现顺序去重。"""
    hits = []
    seen = set()

    def add(owner, repo, key):
        c = clean_repo(owner, repo)
        if not c:
            return
        k = f"{c[0]}/{c[1]}".lower()
        if k in seen:
            return
        seen.add(k)
        hits.append((c[0], c[1], snippet(text, key)))

    for m in RE_URL.finditer(text):
        add(m.group(1), m.group(2), m.group(0))

    # 去掉已识别的 URL 片段再找裸写法，避免重复命中
    stripped = RE_URL.sub(" ", text)
    for m in RE_BARE.finditer(stripped):
        owner, repo = m.group(1), m.group(2)
        # 裸写法要求两侧有中文/标点语境（简介里通常是「名称：owner/repo」）
        before = stripped[max(0, m.start() - 1): m.start()]
        if before and re.match(r"[A-Za-z0-9]", before):
            continue
        add(owner, repo, m.group(0))

    return hits


def main():
    videos = json.load(open(os.path.join(DATA, "raw", "videos.json"), encoding="utf-8"))
    projects = []
    vsum = []
    for v in videos:
        desc = v.get("desc") or ""
        hits = extract(desc)
        bv_refs = sorted(set(RE_BV.findall(desc)) - {v["bvid"]})
        for owner, repo, ctx in hits:
            projects.append(
                {
                    "repo": f"{owner}/{repo}",
                    "url": f"https://github.com/{owner}/{repo}",
                    "owner": owner,
                    "name": repo,
                    "video_bvid": v["bvid"],
                    "video_url": v["url"],
                    "video_title": v["title"],
                    "video_created": v["created"],
                    "video_length": v["length"],
                    "context": ctx,
                }
            )
        vsum.append(
            {
                "bvid": v["bvid"],
                "title": v["title"],
                "url": v["url"],
                "created": v["created"],
                "length": v["length"],
                "play": v.get("play"),
                "desc_len": len(desc),
                "repo_count": len(hits),
                "repos": [f"{o}/{r}" for o, r, _ in hits],
                "referenced_bv": bv_refs,
            }
        )

    os.makedirs(DATA, exist_ok=True)
    json.dump(projects, open(os.path.join(DATA, "projects.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    json.dump(vsum, open(os.path.join(DATA, "videos.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)

    with open(os.path.join(DATA, "projects.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["repo", "url", "video_bvid", "video_title", "video_url", "video_created", "context"])
        for p in projects:
            w.writerow([p["repo"], p["url"], p["video_bvid"], p["video_title"],
                        p["video_url"], p["video_created"], p["context"]])
    with open(os.path.join(DATA, "videos.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["bvid", "title", "url", "created", "length", "play", "repo_count", "repos"])
        for v in vsum:
            w.writerow([v["bvid"], v["title"], v["url"], v["created"], v["length"],
                        v["play"], v["repo_count"], "; ".join(v["repos"])])

    uniq = {p["repo"].lower() for p in projects}
    print(f"视频 {len(vsum)} 个，命中仓库记录 {len(projects)} 条，去重仓库 {len(uniq)} 个")
    print(f"无仓库的视频 {sum(1 for v in vsum if v['repo_count'] == 0)} 个")
    for v in vsum:
        print(f"  {v['bvid']} {v['repo_count']:>2} 个 | {v['title'][:40]}")


if __name__ == "__main__":
    sys.exit(main())
