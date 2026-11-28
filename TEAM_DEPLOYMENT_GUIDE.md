# ViralPulse Studio Pro — 0 成本企业团队部署与自动更新指南

## 1. 免费部署上线（GitHub Pages / Cloudflare Pages）
1. 在 GitHub 创建一个免费仓库，将本压缩包内全部文件上传推送。
2. 进入仓库 **Settings → Pages**，选择 `main` 分支根目录保存，1 分钟内即可获得免费 HTTPS 专属网址（`https://你的用户名.github.io/仓库名/`）。
3. 手机/iPad 打开该网址点「添加到主屏幕」，即可全屏免商店安装使用。

## 2. 开启每日定时自动更新爆点（$0 费用）
1. 本仓库已内置 `.github/workflows/update-trends.yml` 与 `scripts/fetch_trends.py`。
2. 推送到 GitHub 后，每天北京时间 **08:00** 会自动抓取公开对标频道最新爆款并更新 `trends.json`（也可在 GitHub Actions 页面随时手动点 `Run workflow`）。
3. 在网站「爆点雷达 → 配置自动更新源」填入 `https://你的用户名.github.io/仓库名/trends.json`，即可一键拉取最新数据。
4. 想监控更多对标博主？只需在 `scripts/fetch_trends.py` 的 `YOUTUBE_CHANNELS` 列表里添加对应频道的 `channel_id` 即可。

## 3. 团队协作与专业剪辑流转 SOP
- **剪辑与导出**：在「专业剪辑台」导入本地 `.mp4/.webm` 母版与 `.mp3` 配乐 → 调整入出点与调色 → 在「中英双语字幕轨」编辑双语时间轴 → 分别切换「纯净母版 / 中文版 / 英文版」直接渲染导出 `.webm` 成片及 `.srt` 字幕。
- **交给 AI 精修或团队交接**：点击「复制 AI 剪辑指令单」或「导出团队工程 JSON」，把精确时间戳、调色参数和字幕直接交接给剪辑师或发给 AI 助手。
- **多人分工**：在「团队看板」按 `选题池 → AI 生成中 → 剪辑制作 → 主管审片 → 已发布` 流转，并用「导出/导入看板 JSON」同步进度。
