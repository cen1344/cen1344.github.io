# assets/ 静态资源目录

存放头像、项目截图、博客插图、自定义图标，以及日后可本地化的前端依赖（CSS / JS）。

## 引用方式
站点部署在仓库根目录，统一使用相对路径：

```html
<img src="assets/img/avatar.png" alt="头像">
<script src="assets/vendor/tailwind.js"></script>
```

## 约定
- 建议子目录：`img/`（图片）、`vendor/`（本地化依赖）、`fonts/`（字体）。
- 文件名用小写英文 + 连字符，避免空格和中文，防止 GitHub Pages 路径编码问题。
- 当前为空目录，靠本 README 保证被 Git 跟踪；新增文件后直接 `git add` 提交即可。
