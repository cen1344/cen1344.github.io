# data/ 数据目录

预留给从 `index.html` 抽离出来的结构化数据，例如：

| 文件 | 对应 index.html 中的常量 |
| :--- | :--- |
| `research.json` | `RESEARCH_PROJECTS`（研究课题） |
| `posts.json` | `DEFAULT_POSTS`（博客文章） |
| `downloads.json` | `DOWNLOAD_FILES`（下载清单） |

## 当前状态
**站点并不读取本目录的文件。** 所有数据内联在 `index.html` 的 `<script>` 里，浏览器直接解析，无需 `fetch`，因此双击本地文件也能正常打开。

## 若改为 JSON 驱动
1. 在 `index.html` 中用 `fetch('data/xxx.json')` 异步加载后再调用渲染函数；
2. 本地双击打开时 `fetch` 会受 `file://` 的 CORS 限制而失败，预览必须起本地 HTTP 服务（见根目录 README）；
3. 改完同步更新根目录 README 的「维护速查」表，避免文档与实际数据源脱节。
