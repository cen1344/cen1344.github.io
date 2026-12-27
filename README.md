# cen1344.github.io 个人研究 · 博客 · 资源 · 游戏站点

这是一套结构清晰、方便长期管理与上传的 GitHub Pages 静态站点模板，包含 **首页、研究情况、博客、资源下载、小游戏、关于与架构** 六大模块。

## 目录架构
```text
cen1344.github.io/
├── index.html                  # 主站点入口（内置《星轨打砖块》小游戏）
├── games/                      # 独立小游戏目录
│   └── skybreaker-3d.html      # 3D 剧情空战射击《苍穹断刃：星门防线》
├── downloads/                  # 真实可下载的小文件目录
│   ├── python-data-utils.py    # 数据处理小脚本
│   ├── research-log-tpl.md     # 研究实验记录模板
│   ├── markdown-cheatsheet.md  # Markdown 写作速查
│   ├── git-cheatsheet.txt      # Git 常用命令清单
│   └── site-config.json        # 站点配置示例
├── _posts/                     # Markdown 博客文章归档目录
├── data/                       # 预留数据目录
├── assets/                     # 预留图片与静态资源目录
└── README.md                   # 本说明文档
```

## 3 步上线到 GitHub Pages
1. 在 GitHub 新建公开仓库 `cen1344.github.io`。
2. 解压本压缩包，将里面的全部文件与文件夹直接拖入仓库根目录并点击 **Commit changes**。
3. 进入 **Settings → Pages**，在 **Branch** 选择 `main` / `/ (root)` 并保存，等待 1～2 分钟访问 `https://cen1344.github.io`。

## 后续如何快速修改？
- **改研究课题**：在 `index.html` 中搜索 `RESEARCH_PROJECTS`。
- **改博客文章**：在 `index.html` 中搜索 `DEFAULT_POSTS`，或在网页里点击「写新文章 / 导出」生成 `.md` 后放入 `_posts/`。
- **改下载文件**：把新文件放到 `downloads/`，并在 `index.html` 的 `DOWNLOAD_FILES` 数组里补一条记录。
- **加新小游戏**：把新的单文件 `.html` 游戏放进 `games/`，在网页「小游戏」模块加一张跳转卡片即可。
