# Sticker Archive

一个深色战术终端风格的个人表情包收藏馆。纯静态网页，无需数据库或后端。

## 功能

- 按 `stickers/` 下的文件夹自动分类。
- 搜索合集名称和文件名。
- 收藏与取消收藏（保存在浏览器 localStorage）。
- 大图预览与原图下载。
- 桌面和移动端自适应。
- GitHub Actions 自动扫描目录、生成索引并部署 GitHub Pages。

## 添加表情包

在 `stickers/` 下新建合集目录并放入图片：

```text
stickers/
├── 韩国初音抽象表情包/
│   ├── 贴纸图片.png
│   └── 贴纸图片 (2).jpg
└── 新合集/
    ├── happy.png
    └── funny.webp
```

支持 PNG、JPG、JPEG、GIF、WEBP、AVIF。提交到 `main` 后，Actions 会自动重新扫描目录并部署。无需修改网页代码或手动编辑 `stickers/manifest.json`。

## 启用 GitHub Pages

仓库 Settings → Pages → Build and deployment → Source 选择 **GitHub Actions**。之后每次推送到 `main` 都会自动部署。

网址：<https://WEOpenWORLDS.github.io/Sticker-Archive/>

## 本地预览

```bash
python scripts/generate_manifest.py
python -m http.server 8000
```

打开 http://localhost:8000。

## 收藏数据

收藏状态仅保存在当前浏览器，不会跨设备同步。请仅上传你有权公开分享的图片。

## License

MIT

## Import the first collection archive

For the prepared first batch, upload `Sticker-Archive.zip` to the repository root and commit it to `main`. The deployment workflow will extract only the `Sticker-Archive/stickers/` directory, commit the image files into `stickers/`, remove the uploaded archive, regenerate the manifest, and publish the site.

After the first import, add future collections directly as folders under `stickers/`; each push to `main` automatically rebuilds the index and deploys the site.
