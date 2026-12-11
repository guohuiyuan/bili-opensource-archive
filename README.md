# 小锅饭 · B站开源推荐档案

把 B 站 UP 主 [@小锅饭Official](https://space.bilibili.com/3493078960703680) 每期视频简介里推荐过的 GitHub 开源项目，全部抓下来做成可检索的档案。
每条记录都保留**出处视频**（BV 号 + 标题 + 发布时间）和**简介原文片段**，方便回到原片核对。

| 统计项 | 数值 |
|---|---|
| UP 主空间 | [3493078960703680](https://space.bilibili.com/3493078960703680) |
| 推荐内容 | **B 站 42 期**（空间共 70 条投稿，其余为非开源内容） + 抖音 1 条 |
| 去重仓库 | **43 个**（累计 ★ 573,349） |
| 时间跨度 | 2022-11-26 ~ 2026-12-10 |
| 最近更新 | 2026-12-11 10:49 |

> 数据自动生成：`scripts/fetch_bili_space.py` → `scripts/extract_repos.py` → `scripts/build_archive.py`。
> 简介里的链接有 `https://github.com/owner/repo` 和裸写 `owner/repo` 两种形式，脚本都已覆盖；
> 所有仓库都通过了 GitHub API 校验（不存在的笔误写法会被剔除）。
> 一期塞进二三十个项目的《大肥鱼开源榜》噪音过大，未计入本档案。
> 两张表均按**推荐时间倒序**，最新一期在最上面。

## 项目总表（按首次推荐时间倒序，43 个）

| # | 项目 | ★ | 语言 | 一句话简介 | 首次推荐 | 出处 |
|---:|---|---:|---|---|---|---|
| 1 | [BilibiliSponsorBlock/plugin](https://github.com/BilibiliSponsorBlock/plugin) | 1.2k | TypeScript | 小电视空降助手（Re 复活版？） | — | [抖音](https://www.douyin.com/video/7717537303664626979) |
| 2 | [andrewngcanton-gif/MCP-SuperAssistant-G](https://github.com/andrewngcanton-gif/MCP-SuperAssistant-G) | 746 | TypeScript | Turn Gemini Web & Google AI Studio into a local coding agent via MCP — read/edit… | 2026-12-10 | [`BV1XcCjzZERn`](https://www.bilibili.com/video/BV1XcCjzZERn) |
| 3 | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 33.1k | TypeScript | Clone any viral video with AI agents. Not just a script, the whole workflow: swa… | 2026-12-09 | [`BV1UnCazcEYF`](https://www.bilibili.com/video/BV1UnCazcEYF) |
| 4 | [Kiteretsu77/CodecOPSD](https://github.com/Kiteretsu77/CodecOPSD) | 149 | Python | Drop redundant condition tokens, keep the quality, generate faster on H3-Ref2VA… | 2026-12-09 | [`BV1WPCbzLEWR`](https://www.bilibili.com/video/BV1WPCbzLEWR) |
| 5 | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | 5.1k | Python | Motion films that never cut to the next slide: every beat grows out of the one b… | 2026-12-07 | [`BV1fFkUzREPA`](https://www.bilibili.com/video/BV1fFkUzREPA) |
| 6 | [yuan278501381/Tools3000](https://github.com/yuan278501381/Tools3000) | 1.2k | C++ | Native C++20/Rust 28-tool Windows suite (~7.6 MB idle, 0 Electron): instant NTFS… | 2026-12-05 | [`BV1e5CwzXEzc`](https://www.bilibili.com/video/BV1e5CwzXEzc) |
| 7 | [Anduin2017/HowToCook](https://github.com/Anduin2017/HowToCook) | 104.7k | - | Programmer's guide about how to cook at home. | 2026-12-05 | [`BV1ra1YzbEQo`](https://www.bilibili.com/video/BV1ra1YzbEQo) |
| 8 | [Molunerfinn/PicGo](https://github.com/Molunerfinn/PicGo) | 27.6k | TypeScript | :rocket: The Ultimate Image Uploader for Efficient Creators. Supports Obsidian,… | 2026-12-04 | [`BV1VmkWz2Etf`](https://www.bilibili.com/video/BV1VmkWz2Etf) |
| 9 | [billryan/resume](https://github.com/billryan/resume) | 11.6k | TeX | An elegant \LaTeX\ résumé template. 大陆镜像 https://gods.coding.net/p/resume/git | 2026-12-04 | [`BV1XK1hzBEwB`](https://www.bilibili.com/video/BV1XK1hzBEwB) |
| 10 | [hijiangtao/resume](https://github.com/hijiangtao/resume) | 3.8k | TeX | 个人中文简历 Latex 源码 https://hijiangtao.github.io/ | 2026-12-04 | [`BV1XK1hzBEwB`](https://www.bilibili.com/video/BV1XK1hzBEwB) |
| 11 | [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 83.0k | Python | Learn AI Engineering! Learn it. Build it. Ship it for others. | 2026-12-03 | [`BV1Cs1hzxE2D`](https://www.bilibili.com/video/BV1Cs1hzxE2D) |
| 12 | [itorr/nbnhhsh](https://github.com/itorr/nbnhhsh) | 6.3k | JavaScript | 😩「能不能好好说话？」 拼音首字母缩写翻译工具 | 2026-12-02 | [`BV1KE1hzhEQ3`](https://www.bilibili.com/video/BV1KE1hzhEQ3) |
| 13 | [BigKunLun/Agent-Interview-100](https://github.com/BigKunLun/Agent-Interview-100) | 542 | HTML | AI Agent 面试知识库 100 题 \| 涵盖 Agent 架构、RAG、工具使用、多 Agent、记忆、规划推理、提示工程、评估、安全对齐、生产部署、框… | 2026-12-01 | [`BV12k1RzwEkY`](https://www.bilibili.com/video/BV12k1RzwEkY) |
| 14 | [sol1560/Captae](https://github.com/sol1560/Captae) | 2.4k | Rust | Local media downloader and library for macOS, Windows and Linux, with a browser… | 2026-11-30 | [`BV1hf12zEEQ9`](https://www.bilibili.com/video/BV1hf12zEEQ9) |
| 15 | [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) | 2.9k | JavaScript | 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏 | 2026-11-29 | [`BV1XY13zEEcx`](https://www.bilibili.com/video/BV1XY13zEEcx) |
| 16 | [guohuiyuan/shotcraft](https://github.com/guohuiyuan/shotcraft) | 3 | Python | 自动化人像摄影技巧图文生成引擎 & Agent Skill｜联动 PoseWear 参考图库、Female Portrait Director 导演优化与 Na… | 2026-11-28 | [`BV1AT1uzbE55`](https://www.bilibili.com/video/BV1AT1uzbE55) |
| 17 | [guohuiyuan/sprite2video](https://github.com/guohuiyuan/sprite2video) | 3 | TypeScript | 一篇文章 / GitHub 仓库 → 带角色贴图库、连续代码动效、动作绑定音效、AI 配音与 B 站投稿三件套的 Remotion 视频工作台 & Agent… | 2026-11-28 | [`BV1Ni1tzHEe2`](https://www.bilibili.com/video/BV1Ni1tzHEe2) |
| 18 | [eternity4719/HowToLiveBetter](https://github.com/eternity4719/HowToLiveBetter) | 79.0k | HTML | 高性价比人生指南: 长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条写明成本、收益、证据等级和原… | 2026-11-27 | [`BV1W91szGEQs`](https://www.bilibili.com/video/BV1W91szGEQs) |
| 19 | [liyue-aigc/female-portrait-director](https://github.com/liyue-aigc/female-portrait-director) | 1.8k | - | A modular Codex Skill for directing and expanding detailed AI female portrait pr… | 2026-11-27 | [`BV1Nb1Wz6EcA`](https://www.bilibili.com/video/BV1Nb1Wz6EcA) |
| 20 | [darkmatter2048/WindowsCleaner](https://github.com/darkmatter2048/WindowsCleaner) | 5.4k | Rust | Windows Cleaner——专治C盘爆红及各种不服！ | 2026-11-27 | [`BV15w1JzkE3K`](https://www.bilibili.com/video/BV15w1JzkE3K) |
| 21 | [able8/weread-hot-booklists](https://github.com/able8/weread-hot-booklists) | 1.1k | Go | 微信读书 热门书单榜 热门笔记 | 2026-11-26 | [`BV1X21JzrEaz`](https://www.bilibili.com/video/BV1X21JzrEaz) |
| 22 | [1c7/chinese-independent-developer](https://github.com/1c7/chinese-independent-developer) | 62.7k | - | 👩🏿‍💻👨🏾‍💻👩🏼‍💻👨🏽‍💻👩🏻‍💻中国独立开发者项目列表 -- 分享大家都在做什么 | 2026-11-25 | [`BV1SyyrzbE3z`](https://www.bilibili.com/video/BV1SyyrzbE3z) |
| 23 | [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 7.9k | TypeScript | - | 2026-11-25 | [`BV1ZAy6zBEfv`](https://www.bilibili.com/video/BV1ZAy6zBEfv) |
| 24 | [SXP-Simon/Panache](https://github.com/SXP-Simon/Panache) | 1.0k | Rust | 「予你勇气，写你所想」Design and export handwritten pages with your choice of paper, ink, a… | 2026-11-24 | [`BV1yxyfzvEG3`](https://www.bilibili.com/video/BV1yxyfzvEG3) |
| 25 | [atuizz/posewear](https://github.com/atuizz/posewear) | 2.6k | JavaScript | 12 个视觉参考图库与浏览器无限画布 AI 创作台（5,700+ 素材、中英提示词、多图对比、ComfyUI & MCP）· Visual reference… | 2026-11-23 | [`BV1ExyXzGE9W`](https://www.bilibili.com/video/BV1ExyXzGE9W) |
| 26 | [Cute-Dress/Dress](https://github.com/Cute-Dress/Dress) | 3.5k | Python | 好耶 是女装 \| 备份·接受PR | 2026-11-23 | [`BV1PgyDzyE9Q`](https://www.bilibili.com/video/BV1PgyDzyE9Q) |
| 27 | [cv-cat/ZhihuApis](https://github.com/cv-cat/ZhihuApis) | 66 | JavaScript | 知乎算法逆向 | 2026-11-22 | [`BV1rXy5zuE4E`](https://www.bilibili.com/video/BV1rXy5zuE4E) |
| 28 | [cv-cat/Spider_XHS](https://github.com/cv-cat/Spider_XHS) | 8.7k | Python | 小红书爬虫数据采集，小红书逆向，私信，直播，小红书全域运营解决方案 | 2026-11-22 | [`BV1z3yGzbEHo`](https://www.bilibili.com/video/BV1z3yGzbEHo) |
| 29 | [Achilng/floral-notepaper](https://github.com/Achilng/floral-notepaper) | 5.7k | Rust | 花笺，轻量优雅的跨平台桌面便签工具，支持 Markdown 编辑与预览 | 2026-11-20 | [`BV1BaypzREST`](https://www.bilibili.com/video/BV1BaypzREST) |
| 30 | [wechatsync/Wechatsync](https://github.com/wechatsync/Wechatsync) | 6.7k | TypeScript | 一键同步文章到多个内容平台，支持今日头条、WordPress、知乎、简书、掘金、CSDN、typecho各大平台，一次发布，多平台同步发布。解放个人生产力 | 2026-11-19 | [`BV1uLsY6BELg`](https://www.bilibili.com/video/BV1uLsY6BELg) |
| 31 | [guohuiyuan/novel-scan](https://github.com/guohuiyuan/novel-scan) | 13 | Python | 长篇网文扫书 Agent Skill：一本 .txt 进去，出来一套能直接发的扫书稿（标题党大标题 + 封面 + 8 维评分 + 简介 + 男主卡 + 女主逐条… | 2026-11-19 | [`BV17Rs865EaV`](https://www.bilibili.com/video/BV17Rs865EaV) |
| 32 | [Mouseww/anything-analyzer](https://github.com/Mouseww/anything-analyzer) | 4.0k | TypeScript | 全能协议分析工具：浏览器抓包 + MITM 代理 + 指纹伪装 + AI 分析 + MCP Server 无缝对接 AI Agent/IDE   \|  All… | 2026-11-18 | [`BV1VYsm6pEfm`](https://www.bilibili.com/video/BV1VYsm6pEfm) |
| 33 | [guohuiyuan/go-music-dl](https://github.com/guohuiyuan/go-music-dl) | 7.3k | Go | 一个基于 Go 语言的全网音乐搜索与下载工具。支持 CLI 命令行与 Web 服务双模式，内置网易云、QQ、酷狗、Bilibili、汽水音乐等 10+ 个主流平… | 2026-11-17 | [`BV1P7s66nE6T`](https://www.bilibili.com/video/BV1P7s66nE6T) |
| 34 | [webadderallorg/Recordly](https://github.com/webadderallorg/Recordly) | 38.3k | TypeScript | Create polished demo videos without editing skills. Mac/Windows/Linux | 2026-11-17 | [`BV1ZVsu6QEC4`](https://www.bilibili.com/video/BV1ZVsu6QEC4) |
| 35 | [maile456/mcp-chat](https://github.com/maile456/mcp-chat) | 43 | Vue | 把 IDE 里的 AI（Copilot/Cursor/Windsurf）变成 ChatGPT + OpenAI API。一次对话，无限调用 | 2026-04-27 | [`BV14WorBTEBU`](https://www.bilibili.com/video/BV14WorBTEBU) |
| 36 | [guohuiyuan/go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) | 496 | Go | go-novel-dl 是 Go 语言开发的多源小说下载器，支持 CLI 与 Web 界面，可跨站点并发搜索、一键下载并导出，已适配 ESJZone、SFACG… | 2026-04-04 | [`BV1tdDuBeE3b`](https://www.bilibili.com/video/BV1tdDuBeE3b) |
| 37 | [shskjw/astrbot_plugin_shoubanhua](https://github.com/shskjw/astrbot_plugin_shoubanhua) | 75 | Python | 支持第三方所有OpenAI绘图格式和原生Google Gemini 终极缝合怪，文生图/图生图插件 | 2026-03-13 | [`BV1rzwJzLEfr`](https://www.bilibili.com/video/BV1rzwJzLEfr) |
| 38 | [YaoFANGUK/video-subtitle-remover](https://github.com/YaoFANGUK/video-subtitle-remover) | 14.1k | Python | 基于AI的图片/视频硬字幕去除、文本水印去除，无损分辨率生成去字幕、去水印后的图片/视频文件。无需申请第三方API，本地实现。AI-based tool for… | 2026-03-07 | [`BV1TwNAz7EBC`](https://www.bilibili.com/video/BV1TwNAz7EBC) |
| 39 | [guohuiyuan/bilibili-up-admin](https://github.com/guohuiyuan/bilibili-up-admin) | 25 | Go | - | 2026-03-07 | [`BV1TmPYzNEQe`](https://www.bilibili.com/video/BV1TmPYzNEQe) |
| 40 | [guohuiyuan/ky-score-system](https://github.com/guohuiyuan/ky-score-system) | 0 | Go Template | 基于 Go 语言和动态配置构建的高性能、极简、开箱即用的考研估分与志愿填报辅助系统。 | 2026-03-01 | [`BV1WXAizeEZ9`](https://www.bilibili.com/video/BV1WXAizeEZ9) |
| 41 | [guohuiyuan/qzonewall-go](https://github.com/guohuiyuan/qzonewall-go) | 11 | Go | 一个给 QQ 群用的「表白墙/投稿墙」服务。 | 2026-02-14 | [`BV16BcpzUErv`](https://www.bilibili.com/video/BV16BcpzUErv) |
| 42 | [FloatTech/ZeroBot-Plugin](https://github.com/FloatTech/ZeroBot-Plugin) | 2.6k | Go | 基于 ZeroBot 的 OneBot 插件 | 2023-03-14 | [`BV1684y1A76v`](https://www.bilibili.com/video/BV1684y1A76v) |
| 43 | [filebrowser/filebrowser](https://github.com/filebrowser/filebrowser) 🗄️ | 35.8k | Go | File Browser provides a file managing interface within a specified directory and… | 2023-01-08 | [`BV1Wd4y1E7Q2`](https://www.bilibili.com/video/BV1Wd4y1E7Q2) |

## 按视频归档（42 期，最近在前）

### 2026-12-10 · [反重力额度又见底了？GitHub 这款开源神器直接救场！复用网页端订阅额度，让网页 AI 秒变本地编程助手](https://www.bilibili.com/video/BV1XcCjzZERn)

`BV1XcCjzZERn`　时长 01:31　播放 3,029

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [andrewngcanton-gif/MCP-SuperAssistant-G](https://github.com/andrewngcanton-gif/MCP-SuperAssistant-G) | 746 | TypeScript | Turn Gemini Web & Google AI Studio into a local coding agent via MCP —… |

### 2026-12-09 · [GitHub狂揽3.28万星！开源神器Hypit一键复刻任何爆款，大肥鱼版奥利给实测](https://www.bilibili.com/video/BV1UnCazcEYF)

`BV1UnCazcEYF`　时长 01:06　播放 10,958

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | 33.1k | TypeScript | Clone any viral video with AI agents. Not just a script, the whole wor… |

### 2026-12-09 · [MiniMax-H3视频生成提速8.4倍！CodecOPSD删掉70%冗余词元，单卡L20实测](https://www.bilibili.com/video/BV1WPCbzLEWR)

`BV1WPCbzLEWR`　时长 00:52　播放 2,775

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Kiteretsu77/CodecOPSD](https://github.com/Kiteretsu77/CodecOPSD) | 149 | Python | Drop redundant condition tokens, keep the quality, generate faster on… |

### 2026-12-07 · [AI做宣传片天花板来了！4.9k星，onetake一镜到底不翻PPT](https://www.bilibili.com/video/BV1fFkUzREPA)

`BV1fFkUzREPA`　时长 02:14　播放 7,197

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | 5.1k | Python | Motion films that never cut to the next slide: every beat grows out of… |

### 2026-12-05 · [Snipaste可以卸了！28款神器合体才占7.6MB，Tools3000太狠了](https://www.bilibili.com/video/BV1e5CwzXEzc)

`BV1e5CwzXEzc`　时长 01:34　播放 31,115

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [yuan278501381/Tools3000](https://github.com/yuan278501381/Tools3000) | 1.2k | C++ | Native C++20/Rust 28-tool Windows suite (~7.6 MB idle, 0 Electron): in… |

### 2026-12-05 · [劝你别再信网上「盐适量、油少许」的玄学菜谱了！这个狂揽 10.4 万星的开源神库把 374 道菜写成精确公式，连今晚吃什么都用 JS 算！](https://www.bilibili.com/video/BV1ra1YzbEQo)

`BV1ra1YzbEQo`　时长 03:13　播放 695

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Anduin2017/HowToCook](https://github.com/Anduin2017/HowToCook) | 104.7k | - | Programmer's guide about how to cook at home. |

### 2026-12-04 · [GitHub图床天花板！2.75万星PicGo一键出外链](https://www.bilibili.com/video/BV1VmkWz2Etf)

`BV1VmkWz2Etf`　时长 01:00　播放 1,345

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Molunerfinn/PicGo](https://github.com/Molunerfinn/PicGo) | 27.6k | TypeScript | :rocket: The Ultimate Image Uploader for Efficient Creators. Supports… |

### 2026-12-04 · [劝你投简历前别再用 Word 硬调格式了！一改两行就崩成两页？这个 3.7k 星开源中文 LaTeX 简历模板自带字体，3 分钟导出出版级一页纸 PDF！](https://www.bilibili.com/video/BV1XK1hzBEwB)

`BV1XK1hzBEwB`　时长 02:48　播放 499

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [hijiangtao/resume](https://github.com/hijiangtao/resume) | 3.8k | TeX | 个人中文简历 Latex 源码 https://hijiangtao.github.io/ |
| [billryan/resume](https://github.com/billryan/resume) | 11.6k | TeX | An elegant \LaTeX\ résumé template. 大陆镜像 https://gods.coding.net/p/res… |

### 2026-12-03 · [劝你别再当 AI 调包侠了！一训崩或死循环就抓瞎？这个 8.1 万星开源神库用 542 节课带你手写底层，还白送 414 个 Skills 和 6 卷书！](https://www.bilibili.com/video/BV1Cs1hzxE2D)

`BV1Cs1hzxE2D`　时长 03:24　播放 390

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch) | 83.0k | Python | Learn AI Engineering! Learn it. Build it. Ship it for others. |

### 2026-12-02 · [GitHub 又出狠活！4 个字母敲进去，一屏黑话全给翻译出来——能不能好好说话](https://www.bilibili.com/video/BV1KE1hzhEQ3)

`BV1KE1hzhEQ3`　时长 01:08　播放 848

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [itorr/nbnhhsh](https://github.com/itorr/nbnhhsh) | 6.3k | JavaScript | 😩「能不能好好说话？」 拼音首字母缩写翻译工具 |

> 该期简介未写仓库地址，表格中的仓库由作者确认后补入。

### 2026-12-01 · [劝你别再死背 AI Agent 八股文了！面试官一问排障和追问链当场哑火？这套开源 100 题全景知识库直接带交互网页和四周通关路线！](https://www.bilibili.com/video/BV12k1RzwEkY)

`BV12k1RzwEkY`　时长 03:25　播放 543

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [BigKunLun/Agent-Interview-100](https://github.com/BigKunLun/Agent-Interview-100) | 542 | HTML | AI Agent 面试知识库 100 题 \| 涵盖 Agent 架构、RAG、工具使用、多 Agent、记忆、规划推理、提示工程、评估、安… |

### 2026-11-30 · [开源又出狠活！12 个 AI 工具加离线字幕素材库，斩获 1.1k Stars——Captae](https://www.bilibili.com/video/BV1hf12zEEQ9)

`BV1hf12zEEQ9`　时长 00:58　播放 893

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [sol1560/Captae](https://github.com/sol1560/Captae) | 2.4k | Rust | Local media downloader and library for macOS, Windows and Linux, with… |

> 该期简介未写仓库地址，表格中的仓库由作者确认后补入。

### 2026-11-29 · [开源又出狠活！一句话把视频填进 7 个平台，斩获 2.4k Stars——麦田](https://www.bilibili.com/video/BV1XY13zEEcx)

`BV1XY13zEEcx`　时长 01:23　播放 2,072

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) | 2.9k | JavaScript | 麦田：自媒体多平台发布中控与数据监控（B站/抖音/小红书/视频号/YouTube/X），飞书卡片通知 + 数据大屏 |

### 2026-11-28 · [不用买相机也不用请摄影师！我把两个开源 AI 神器合体成 ShotCraft，用群友照片+公益站一口气直出 6 张咖啡馆法式大片和完整攻略帖！](https://www.bilibili.com/video/BV1AT1uzbE55)

`BV1AT1uzbE55`　时长 02:45　播放 381

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/shotcraft](https://github.com/guohuiyuan/shotcraft) | 3 | Python | 自动化人像摄影技巧图文生成引擎 & Agent Skill｜联动 PoseWear 参考图库、Female Portrait Directo… |
| [atuizz/posewear](https://github.com/atuizz/posewear) | 2.6k | JavaScript | 12 个视觉参考图库与浏览器无限画布 AI 创作台（5,700+ 素材、中英提示词、多图对比、ComfyUI & MCP）· Visual… |
| [liyue-aigc/female-portrait-director](https://github.com/liyue-aigc/female-portrait-director) | 1.8k | - | A modular Codex Skill for directing and expanding detailed AI female p… |

### 2026-11-28 · [GitHub 又出狠活！12 表情贴图配 2 套横竖版式，丢个链接自动出片——sprite2video](https://www.bilibili.com/video/BV1Ni1tzHEe2)

`BV1Ni1tzHEe2`　时长 01:24　播放 604

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/sprite2video](https://github.com/guohuiyuan/sprite2video) | 3 | TypeScript | 一篇文章 / GitHub 仓库 → 带角色贴图库、连续代码动效、动作绑定音效、AI 配音与 B 站投稿三件套的 Remotion 视频工作… |

### 2026-11-27 · [GitHub 爆火 7.7 万 Stars！有人把整个人生拆成 774 条高性价比指南，只引顶刊论文和官方文件，连 AI 都能直接照书帮你拿主意！](https://www.bilibili.com/video/BV1W91szGEQs)

`BV1W91szGEQs`　时长 03:15　播放 1,331

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [eternity4719/HowToLiveBetter](https://github.com/eternity4719/HowToLiveBetter) | 79.0k | HTML | 高性价比人生指南: 长寿防病、急救、省钱理财、法律红线、失业与工伤、医保社保、恋爱婚育、怀孕育儿、创业与做平台合规、出国与技能。每条写明成本… |

> 该期简介未写仓库地址，表格中的仓库由作者确认后补入。

### 2026-11-27 · [GitHub 又出狠活！20 种人像风格导演式扩写，斩获 1.8k Stars——女性人像提示词导演](https://www.bilibili.com/video/BV1Nb1Wz6EcA)

`BV1Nb1Wz6EcA`　时长 01:22　播放 2,378

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [liyue-aigc/female-portrait-director](https://github.com/liyue-aigc/female-portrait-director) | 1.8k | - | A modular Codex Skill for directing and expanding detailed AI female p… |

### 2026-11-27 · [GitHub 又出狠活！Rust 重写、单文件仅 16.6 兆，专治 C 盘爆红的神器 WindowsCleaner，怒斩 5.2k Stars！](https://www.bilibili.com/video/BV15w1JzkE3K)

`BV15w1JzkE3K`　时长 01:52　播放 1,742

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [darkmatter2048/WindowsCleaner](https://github.com/darkmatter2048/WindowsCleaner) | 5.4k | Rust | Windows Cleaner——专治C盘爆红及各种不服！ |

### 2026-11-26 · [GitHub 又出狠活！98 个微信读书书单、2416 本好书划线全变 Markdown，斩获 1.0k Stars！](https://www.bilibili.com/video/BV1X21JzrEaz)

`BV1X21JzrEaz`　时长 01:37　播放 2,785

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [able8/weread-hot-booklists](https://github.com/able8/weread-hot-booklists) | 1.1k | Go | 微信读书 热门书单榜 热门笔记 |

### 2026-11-25 · [GitHub 狠活！3800 多个独立项目收进一张表，斩获 62.3k Stars——中国独立开发者项目列表](https://www.bilibili.com/video/BV1SyyrzbE3z)

`BV1SyyrzbE3z`　时长 00:42　播放 2,798

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [1c7/chinese-independent-developer](https://github.com/1c7/chinese-independent-developer) | 62.7k | - | 👩🏿‍💻👨🏾‍💻👩🏼‍💻👨🏽‍💻👩🏻‍💻中国独立开发者项目列表 -- 分享大家都在做什么 |

### 2026-11-25 · [GitHub 又出狠活！26 个 AI 技能，一本 40 万字的书读完再动笔——ljg-skills](https://www.bilibili.com/video/BV1ZAy6zBEfv)

`BV1ZAy6zBEfv`　时长 01:22　播放 13,054

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [lijigang/ljg-skills](https://github.com/lijigang/ljg-skills) | 7.9k | TypeScript | - |

### 2026-11-24 · [GitHub 又出狠活！9 款手写字体，AI 的 Markdown 一键排成作业纸——Panache](https://www.bilibili.com/video/BV1yxyfzvEG3)

`BV1yxyfzvEG3`　时长 01:12　播放 16,496

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [SXP-Simon/Panache](https://github.com/SXP-Simon/Panache) | 1.0k | Rust | 「予你勇气，写你所想」Design and export handwritten pages with your choice of pap… |

### 2026-11-23 · [GitHub 又出狠活！12 个素材库，连中英提示词都配好了——衣姿 PoseWear](https://www.bilibili.com/video/BV1ExyXzGE9W)

`BV1ExyXzGE9W`　时长 00:38　播放 2,335

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [atuizz/posewear](https://github.com/atuizz/posewear) | 2.6k | JavaScript | 12 个视觉参考图库与浏览器无限画布 AI 创作台（5,700+ 素材、中英提示词、多图对比、ComfyUI & MCP）· Visual… |

### 2026-11-23 · [GitHub 又出狠活！3.4k 星的 Git 练习场，交张女装照——Dress](https://www.bilibili.com/video/BV1PgyDzyE9Q)

`BV1PgyDzyE9Q`　时长 00:39　播放 3,455

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Cute-Dress/Dress](https://github.com/Cute-Dress/Dress) | 3.5k | Python | 好耶 是女装 \| 备份·接受PR |

### 2026-11-22 · [GitHub 又出狠活！知乎评论连楼中楼抓全，签名自己算——ZhihuApis](https://www.bilibili.com/video/BV1rXy5zuE4E)

`BV1rXy5zuE4E`　时长 00:36　播放 1,680

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [cv-cat/ZhihuApis](https://github.com/cv-cat/ZhihuApis) | 66 | JavaScript | 知乎算法逆向 |

### 2026-11-22 · [GitHub 又出狠活！小红书爬虫 8.5k 星，笔记评论私信全拿下——Spider_XHS](https://www.bilibili.com/video/BV1z3yGzbEHo)

`BV1z3yGzbEHo`　时长 00:37　播放 4,881

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [cv-cat/Spider_XHS](https://github.com/cv-cat/Spider_XHS) | 8.7k | Python | 小红书爬虫数据采集，小红书逆向，私信，直播，小红书全域运营解决方案 |

### 2026-11-20 · [GitHub 又出狠活！一个快捷键就冒出一张便签，Markdown 双栏实时预览，斩获 5.6k Stars——花笺](https://www.bilibili.com/video/BV1BaypzREST)

`BV1BaypzREST`　时长 00:44　播放 1,897

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Achilng/floral-notepaper](https://github.com/Achilng/floral-notepaper) | 5.7k | Rust | 花笺，轻量优雅的跨平台桌面便签工具，支持 Markdown 编辑与预览 |

### 2026-11-19 · [GitHub 又出狠活！一篇文章同步 29 个平台，斩获 6.6k Stars，公众号、知乎、掘金全给草稿——Wechatsync](https://www.bilibili.com/video/BV1uLsY6BELg)

`BV1uLsY6BELg`　时长 00:37　播放 1,569

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [wechatsync/Wechatsync](https://github.com/wechatsync/Wechatsync) | 6.7k | TypeScript | 一键同步文章到多个内容平台，支持今日头条、WordPress、知乎、简书、掘金、CSDN、typecho各大平台，一次发布，多平台同步发布。… |

### 2026-11-19 · [GitHub 又出狠活！一本 .txt 换 26 个文件：书评、人物卡、人物图全自动——novel-scan](https://www.bilibili.com/video/BV17Rs865EaV)

`BV17Rs865EaV`　时长 00:48　播放 3,558

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/novel-scan](https://github.com/guohuiyuan/novel-scan) | 13 | Python | 长篇网文扫书 Agent Skill：一本 .txt 进去，出来一套能直接发的扫书稿（标题党大标题 + 封面 + 8 维评分 + 简介 +… |

### 2026-11-18 · [好家伙！Github又出狠活神器！抓包、MITM、指纹伪装塞进一个客户端，斩获 3.9k Stars，AI 还能自己写协议分析报告](https://www.bilibili.com/video/BV1VYsm6pEfm)

`BV1VYsm6pEfm`　时长 00:54　播放 6,727

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [Mouseww/anything-analyzer](https://github.com/Mouseww/anything-analyzer) | 4.0k | TypeScript | 全能协议分析工具：浏览器抓包 + MITM 代理 + 指纹伪装 + AI 分析 + MCP Server 无缝对接 AI Agent/IDE… |

### 2026-11-17 · [狠活！Github又出狠活神器！斩获 6.5k Stars，音乐下载这块最高的山来了！一个搜索框搜遍网易云、QQ、酷狗、酷我、咪咕、汽水等 14 个音源](https://www.bilibili.com/video/BV1P7s66nE6T)

`BV1P7s66nE6T`　时长 00:54　播放 4,734

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/go-music-dl](https://github.com/guohuiyuan/go-music-dl) | 7.3k | Go | 一个基于 Go 语言的全网音乐搜索与下载工具。支持 CLI 命令行与 Web 服务双模式，内置网易云、QQ、酷狗、Bilibili、汽水音乐… |

### 2026-11-17 · [夯到爆！Github又出狠活神器！斩获36.9k Stars，录屏剪辑这块最高的山来了！支持自动缩放、光标美化、点击动效、一键套背景、60帧导出等功能](https://www.bilibili.com/video/BV1ZVsu6QEC4)

`BV1ZVsu6QEC4`　时长 01:18　播放 13,037

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [webadderallorg/Recordly](https://github.com/webadderallorg/Recordly) | 38.3k | TypeScript | Create polished demo videos without editing skills. Mac/Windows/Linux |

### 2026-11-15 · [GitHub届又传来喜讯！小说下载这块最高的山来了！一个 Go 写的多源小说下载器，22 个书源一键搜完，TXT / EPUB 全格式导出](https://www.bilibili.com/video/BV1ZWss6FEGE)

`BV1ZWss6FEGE`　时长 00:59　播放 20,296

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) | 496 | Go | go-novel-dl 是 Go 语言开发的多源小说下载器，支持 CLI 与 Web 界面，可跨站点并发搜索、一键下载并导出，已适配 ESJ… |

### 2026-04-27 · [无限白嫖 Copilot？MCP-Chat 开源神技实测！把 IDE AI 变成免费 OpenAI API，Token 随便刷不花钱！](https://www.bilibili.com/video/BV14WorBTEBU)

`BV14WorBTEBU`　时长 02:49　播放 4,101

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [maile456/mcp-chat](https://github.com/maile456/mcp-chat) | 43 | Vue | 把 IDE 里的 AI（Copilot/Cursor/Windsurf）变成 ChatGPT + OpenAI API。一次对话，无限调用 |

### 2026-04-04 · [【开源推荐】用Go语言打造的跨平台小说神器，支持Web与桌面端](https://www.bilibili.com/video/BV1tdDuBeE3b)

`BV1tdDuBeE3b`　时长 02:57　播放 1,232

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/go-novel-dl](https://github.com/guohuiyuan/go-novel-dl) | 496 | Go | go-novel-dl 是 Go 语言开发的多源小说下载器，支持 CLI 与 Web 界面，可跨站点并发搜索、一键下载并导出，已适配 ESJ… |

### 2026-03-13 · [🥵我的大刀早已饥渴难耐了🥵](https://www.bilibili.com/video/BV1rzwJzLEfr)

`BV1rzwJzLEfr`　时长 00:56　播放 386

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [shskjw/astrbot_plugin_shoubanhua](https://github.com/shskjw/astrbot_plugin_shoubanhua) | 75 | Python | 支持第三方所有OpenAI绘图格式和原生Google Gemini 终极缝合怪，文生图/图生图插件 |

### 2026-03-07 · [【开源推荐】拒绝水印烦恼！这款免费 AI 神器一键清除视频水印，画质无损还支持动态移除！](https://www.bilibili.com/video/BV1TwNAz7EBC)

`BV1TwNAz7EBC`　时长 02:05　播放 4,681

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [YaoFANGUK/video-subtitle-remover](https://github.com/YaoFANGUK/video-subtitle-remover) | 14.1k | Python | 基于AI的图片/视频硬字幕去除、文本水印去除，无损分辨率生成去字幕、去水印后的图片/视频文件。无需申请第三方API，本地实现。AI-base… |

### 2026-03-07 · [【开源推荐】B站运营黑科技！自动帮粉丝视频三连+查看热度标签，粉丝粘性暴涨！](https://www.bilibili.com/video/BV1TmPYzNEQe)

`BV1TmPYzNEQe`　时长 03:32　播放 6,464

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/bilibili-up-admin](https://github.com/guohuiyuan/bilibili-up-admin) | 25 | Go | - |

### 2026-03-01 · [【开源推荐】考研估分神器！Go语言打造实时排行榜系统，一键部署超简单](https://www.bilibili.com/video/BV1WXAizeEZ9)

`BV1WXAizeEZ9`　时长 03:05　播放 674

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/ky-score-system](https://github.com/guohuiyuan/ky-score-system) | 0 | Go Template | 基于 Go 语言和动态配置构建的高性能、极简、开箱即用的考研估分与志愿填报辅助系统。 |

### 2026-02-14 · [【开源项目推荐】QQ表白墙：自动化表白墙运营](https://www.bilibili.com/video/BV16BcpzUErv)

`BV16BcpzUErv`　时长 02:50　播放 3,985

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [guohuiyuan/qzonewall-go](https://github.com/guohuiyuan/qzonewall-go) | 11 | Go | 一个给 QQ 群用的「表白墙/投稿墙」服务。 |

### 2023-03-14 · [【开源项目推荐】go语言编写、github 1k fork的QQ机器人项目](https://www.bilibili.com/video/BV1684y1A76v)

`BV1684y1A76v`　时长 01:49　播放 3,793

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [FloatTech/ZeroBot-Plugin](https://github.com/FloatTech/ZeroBot-Plugin) | 2.6k | Go | 基于 ZeroBot 的 OneBot 插件 |

> 该期简介未写仓库地址，表格中的仓库由作者确认后补入。

### 2023-01-08 · [【开源项目推荐】把服务器变成一个云盘------filebrowser](https://www.bilibili.com/video/BV1Wd4y1E7Q2)

`BV1Wd4y1E7Q2`　时长 01:57　播放 13,129

| 项目 | ★ | 语言 | 简介 |
|---|---:|---|---|
| [filebrowser/filebrowser](https://github.com/filebrowser/filebrowser) | 35.8k | Go | File Browser provides a file managing interface within a specified dir… |

## 其他平台推广（1 条）

B 站之外同步发过的推广，人工登记（抖音视频页为 JS 渲染，脚本取不到发布日）。

| 日期 | 平台 | 视频 | 项目 | ★ |
|---|---|---|---|---:|
| — | 抖音 | [看B站总被恰饭打断？953星开源神器BilibiliSponsorBlock自动跳广告](https://www.douyin.com/video/7717537303664626979) | [BilibiliSponsorBlock/plugin](https://github.com/BilibiliSponsorBlock/plugin) | 1.2k |

## 数据文件

| 文件 | 说明 |
|---|---|
| `data/repos.json` / `data/repos.csv` | 去重后的仓库主表（含 stars、语言、首次推荐视频） |
| `data/projects.json` / `data/projects.csv` | 「视频 → 仓库」明细，含简介原文片段 |
| `data/videos.json` / `data/videos.csv` | 70 条投稿清单（标题、时长、播放、命中仓库数） |
| `data/raw/videos.json` | 原始抓取结果（含每期简介全文） |

## 复现

```bash
# 1) 抓全量视频与简介（需要 B 站 cookie，见脚本内 BILI_COOKIE_FILE）
python scripts/fetch_bili_space.py --mid 3493078960703680
# 2) 从简介中提取 GitHub 仓库
python scripts/extract_repos.py
# 3) 补 GitHub 元数据并重建 README（需 GITHUB_TOKEN，否则会限流）
python scripts/build_archive.py
```

---

## 许可证

本仓库的抓取脚本与整理后的数据以 **GNU AGPL-3.0** 授权（见 [LICENSE](LICENSE)）。
被收录项目的代码版权归各自作者所有，请遵循各项目自身的开源许可。
