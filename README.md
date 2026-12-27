# cen1344.github.io

> 个人主页 · 研究进展 · 博客 · 资源下载 · 小游戏 —— 一个零构建的纯静态站点

🔗 **线上站点**：https://cen1344.github.io ｜ 📦 **仓库**：https://github.com/cen1344/cen1344.github.io

---

## 快速认知

| 项目 | 说明 |
| :--- | :--- |
| 技术栈 | 原生 HTML + Tailwind CSS (CDN) + 原生 JavaScript；无 npm、无打包、无后端 |
| 站点形态 | 单页应用：`index.html` 内用 `switchView()` 切换 6 个 `<section>` 视图，**不是多页网站** |
| 数据来源 | `index.html` 中的 `RESEARCH_PROJECTS` / `DEFAULT_POSTS` / `DOWNLOAD_FILES` 三个常量 |
| 用户数据 | 自定义文章、主题、语言、游戏最高分存在浏览器 `localStorage`，站点本身无数据库 |
| 外部请求 | Tailwind CSS CDN、Three.js CDN、`api.github.com`（仓库同步，匿名限额 60 次/小时/IP） |
| 发布方式 | GitHub Pages 直接托管仓库根目录，`.nojekyll` 保证跳过 Jekyll、按原样发布 |

## 目录结构

```text
cen1344.github.io/
├── index.html                  # ★ 主站点入口：六大视图 + 样式 + 逻辑 + 数据 + 内置打砖块游戏
├── .nojekyll                   # 跳过 Jekyll 构建（必须保留）
├── .gitignore                  # 忽略系统与编辑器产生的垃圾文件
├── README.md                   # 本文档：部署与维护手册
├── games/                      # 独立小游戏（单文件 HTML，可单独打开）
│   └── skybreaker-3d.html      # 3D 剧情空战射击《苍穹断刃：星门防线》(Three.js)
├── downloads/                  # 真实可下载的源文件
│   ├── python-data-utils.py    # 数据处理小脚本
│   ├── research-log-tpl.md     # 研究实验记录模板
│   ├── markdown-cheatsheet.md  # Markdown 写作速查
│   ├── git-cheatsheet.txt      # Git 常用命令清单
│   └── site-config.json        # 站点配置示例
├── _posts/                     # Markdown 文章归档（本站不跑 Jekyll，仅作备份）
│   └── 2026-12-27-hello-world.md
├── data/                       # 预留 JSON 数据目录（见 data/README.md）
└── assets/                     # 预留静态资源目录（见 assets/README.md）
```

## 六大模块

| 模块 | 视图 id | 主要内容 |
| :--- | :--- | :--- |
| 首页 | `view-home` | 概览统计、研究/博客最新条目快捷入口 |
| 研究情况 | `view-research` | 课题卡片、状态筛选、进度条、GitHub 仓库实时同步 |
| 博客 | `view-blog` | 文章列表、搜索与分类、阅读弹窗、在线撰写并导出 `.md` |
| 资源下载 | `view-downloads` | 文件卡片、分类筛选、内容预览弹窗与一键下载 |
| 小游戏 | `view-games` | 内置 Canvas《星轨打砖块》+ 独立 3D 游戏跳转卡片；支持陀螺仪 / 触摸 / 鼠标键盘三端输入 |
| 关于与架构 | `view-about` | 站点介绍、技术栈标签、文件架构树 |

另支持：中英文切换（`I18N_UI` / `EN_*`）、深浅色主题（`THEME_KEY`）、移动端菜单。

## 游戏操控说明

| 设备 | 打砖块 | 3D 空战 |
| :--- | :--- | :--- |
| 电脑 | 鼠标悬停移动挡板 / `← →`、`A D` 键 | 鼠标悬停移动战机 / `WASD`、方向键；空格射击、`Shift` / `E` 或右键放 EMP |
| 手机触摸 | 手指在画布上**相对拖动**（不遮挡小球），点击画布直接开局 | 手指在屏幕任意位置**相对拖动**，不遮挡战机与准星；触控栏含自动射击、EMP、陀螺仪 |
| 手机陀螺仪 | 点「📱 陀螺仪」开启，左右倾斜控制挡板 | 点标题页「开启陀螺仪」或触控栏 📱，倾斜机身控制战机上下左右 |

要点：
- 陀螺仪基于 `DeviceOrientationEvent`，**iOS 13+ 需用户手势授权**，且必须在 **HTTPS** 下工作（GitHub Pages 默认满足；本地 `http://127.0.0.1` 也属安全上下文）。仅 iOS 走 `requestPermission()`，桌面浏览器直接监听事件。
- 横屏会自动换算 `gamma` / `beta`，并做首次读数校准、2.5° 死区与平滑跟随；触摸后约 1 秒内以触摸为准，避免两种输入互相打架。
- 3D 游戏按屏幕宽高比调整 `camera.fov` 与战机活动边界，竖屏不易飞出视野；桌面端自动隐藏陀螺仪入口并切换到鼠标/键盘提示。
- 打砖块画布逻辑分辨率固定 640×400，按 `devicePixelRatio`（上限 2）放大实际像素，高分屏不模糊；触摸用 Pointer Events + 指针捕获，手指移出画布仍可跟随。

## 本地预览

**方式 A（最省事）**：直接双击 `index.html`。无需服务器，联网即可（CDN 依赖需能访问）；仅 GitHub 仓库同步功能在 `file://` 下可能受限。

**方式 B（推荐，路径行为与线上一致）**：

```bash
cd cen1344.github.io
python -m http.server 8000     # Windows 可用 py -m http.server 8000
# 浏览器打开 http://localhost:8000
```

> 「↻ 同步 GitHub 仓库」按钮调用 `api.github.com` 匿名接口，短时间频繁点击可能触发 403 限额，属正常现象，稍后再试即可。

## 部署到 GitHub Pages

```bash
git clone https://github.com/cen1344/cen1344.github.io.git
cd cen1344.github.io
# ...修改文件...
git add .
git commit -m "update: 新增博客文章与资源"
git push origin main
```

首次启用：仓库 **Settings → Pages → Build and deployment** 选择 **Deploy from a branch**，分支 `main`、目录 `/ (root)`，保存后等 1～2 分钟访问 https://cen1344.github.io 。此后每次 `push` 自动重新发布。

注意：
- 保留 `.nojekyll`，否则 Pages 默认会跑 Jekyll，`_posts/` 等下划线目录可能被额外处理；
- 若要绑定自定义域名，在根目录加 `CNAME` 文件并在 DNS 配置对应 CNAME 记录。

## 日常维护速查

| 想做的事 | 改哪里 |
| :--- | :--- |
| 改研究课题 | 搜 `RESEARCH_PROJECTS`；英文版同步 `EN_RESEARCH` |
| 加博客文章 | 网页点「+ 写新文章 / 导出」生成 `.md` → 放入 `_posts/` → **同时**在 `DEFAULT_POSTS` 补一条（英文可选 `EN_POSTS`） |
| 加下载文件 | 文件放 `downloads/` → 在 `DOWNLOAD_FILES` 补一条，其中 `content` 是预览弹窗与「立即下载」的内容源 |
| 加小游戏 | 单文件 `.html` 放进 `games/` → 在 `view-games` 里复制一张卡片改链接 |
| 改导航 / 界面文案 | `<header>` 与 `I18N_UI`（中英双份） |
| 改站点标题 / 页脚 | `<title>`、页脚 `© 2026 cen1344`、`downloads/site-config.json` |
| 改主题色 / 样式 | `<style>` 块与 `tailwind.config` |
| 改内置打砖块游戏 | `index.html` 搜 `内置小游戏：星轨打砖块`（约 1351 行起） |
| 改 3D 游戏输入 / 陀螺仪 | `games/skybreaker-3d.html` 搜 `输入：键盘 / 鼠标 / 触摸 / 陀螺仪`（约 1225 行起） |

### ⚠️ 重要：数据是「双份」的

`downloads/` 里的实体文件与 `DOWNLOAD_FILES[].content` 是两份独立内容；`_posts/*.md` 与 `DEFAULT_POSTS` 同理。
**网站展示与下载用的是 `index.html` 内嵌的那份**，目录中的文件主要用于归档和 Git 备份。
因此每次改动必须两处一起改，否则「仓库里的文件」和「网站上的内容」会悄悄不一致（本次已把 `site-config.json` 的 `modules` 与内嵌副本同步为六大模块）。

## 已知限制与后续优化方向

1. **CDN 依赖**：Tailwind Play CDN 官方标注不适用于生产环境，Three.js 用的是 r128 旧版且来自 cdnjs；国内网络或离线时样式/游戏可能加载失败 → 可把依赖下载到 `assets/vendor/` 改为本地引用。
2. **`index.html` 过大**（约 87 KB / 1560 行）：结构、样式、逻辑、数据、游戏全在一个文件，diff 难读、定位困难 → 可拆为 `assets/css/site.css` 与 `assets/js/{data,i18n,views,github,game}.js`。
3. **数据双份维护** → 抽到 `data/*.json` 作为唯一数据源，用 `fetch` 渲染（注意本地预览需起 HTTP 服务）。
4. **缺常见 Pages 配件**：`404.html`、`favicon.ico`、`<meta name="description">` 与 OG 信息、`sitemap.xml`、`LICENSE`。
5. **无自动化校验**：可加 GitHub Actions 做 HTML 结构检查与死链检测。

## 文档索引

- `README.md` —— 部署与维护手册（本文）
- `assets/README.md` —— 静态资源目录约定
- `data/README.md` —— 数据目录说明与 JSON 化改造提示
