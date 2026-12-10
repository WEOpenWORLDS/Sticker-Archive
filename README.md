# Sticker Archive

个人表情包收藏馆。网页程序与收藏素材分开管理，纯静态网页，无需数据库或后端。

## 项目目录

```text
Sticker-Archive/
├── index.html                  # 收藏馆网页
├── README.md                   # 项目说明
├── .github/workflows/deploy.yml # 自动扫描与部署
├── scripts/
│   └── generate_manifest.py    # 生成图片索引
└── stickers/                   # 只在这里存放表情包
    ├── README.md
    ├── manifest.json           # Actions 自动生成，请勿手动编辑
    ├── 韩国初音抽象表情包/
    │   ├── 贴纸图片.png
    │   └── ...
    └── 你的新合集/
        ├── happy.png
        └── funny.webp
```

## 功能

- 自动按 `stickers/` 下的文件夹分类。
- 搜索合集名称和文件名。
- 收藏与取消收藏（保存在当前浏览器）。
- 大图预览与原图下载。
- 桌面和移动端自适应。
- 每次向 `main` 提交后，GitHub Actions 自动扫描素材、更新索引并部署 GitHub Pages。

## 下次如何添加新合集

**只需要把新合集放进 `stickers/`，不要上传到仓库根目录。**

例如要添加一个「猫猫表情包」合集，最终目录应当是：

```text
stickers/
├── 韩国初音抽象表情包/
│   └── ...
└── 猫猫表情包/
    ├── 开心.png
    ├── 生气.jpg
    └── 摸鱼.gif
```

### 方法一：GitHub 网页上传

1. 打开仓库里的 `stickers/` 文件夹。
2. 点击 **Add file → Create new file**。
3. 文件名填写 `猫猫表情包/.gitkeep`，提交。这一步用于创建新文件夹。
4. 进入刚创建的 `stickers/猫猫表情包/` 文件夹。
5. 点击 **Add file → Upload files**，选择该合集的图片并提交。

### 方法二：GitHub Desktop（适合整批文件夹）

1. 将仓库 Clone 到电脑。
2. 在本地 `stickers/` 目录里直接复制整个新合集文件夹。
3. 在 GitHub Desktop 中 Commit to main，然后 Push origin。

支持 PNG、JPG、JPEG、GIF、WEBP、AVIF。文件名可以自由命名，合集文件夹名称就是网页上的分类名称。

提交后稍等 GitHub Actions 完成，网页就会自动显示新合集。无需修改 `index.html`，也不要手动修改 `stickers/manifest.json`。

## 网页地址

<https://weopenworlds.github.io/Sticker-Archive/>

## 本地预览

```bash
python scripts/generate_manifest.py
python -m http.server 8000
```

打开 http://localhost:8000。

## 收藏数据

收藏状态保存在当前浏览器的 localStorage，不会自动跨设备同步。请仅上传你有权公开分享的图片。

## License

MIT
