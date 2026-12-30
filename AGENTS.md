# Short-Video Studio (剪短视频 & 户外画画 / 画转视频工作仓)

本仓库是面向 **短视频剪辑、户外画画（写生）内容创作、以及画转视频（手绘转动画 / 图生视频）** 的 AI Agent 工作仓库。
所有精选的成熟开源 Skill 均存放在 `.agents/skills/` 目录下，支持 Antigravity 及主流 Coding Agent 自动发现与按需加载。

## 目录结构

- `.agents/skills/` — 本仓集成的成熟 Skill 集合（见下方技能路由）
- `workspace/drawings/` — 放置手绘画作、写生照片、线稿、插画（画转视频输入）
- `workspace/footage/` — 放置户外画画实拍、延时摄影、空镜视频素材
- `workspace/audio/` — 放置 BGM、画笔 ASMR、户外环境音、旁白音频
- `workspace/outputs/` — 导出的短视频成品（MP4 / GIF / 交互式 HTML 预览 / 剪映草稿）
- `scripts/check_env.py` — 一键检测本地 FFmpeg / Python / Node / Skill 环境状态
- `SKILLS_MANIFEST.json` — 所有引入的开源 Skill 的上游仓库、Star 数、协议与 Commit 记录

## Skill 自动路由指南 (Agent Routing)

当用户发出以下需求时，优先激活对应 Skill：

1. **户外画画 Vlog / 实景对比 / 写生剪辑**
   - 主控导演：`outdoor-painting-vlog`
   - 底层剪辑与调色变速：`ffmpeg-skill`、`video-editing`
   - 导出/编辑剪映或 CapCut 草稿：`capcut-edit`
   - 程序化花字/字幕/包装：`remotion-best-practices`
2. **画画创作 / 风格参考 / 线稿逐步显现**
   - 83 种画风（水彩/油画/山水/水墨/写生等）代码绘画：`claude-drawing-skill`
   - 绘画与视觉构图/光影提示词：`visual-director-image`
   - 手绘插画 → 线稿显现 + 渐变上色治愈系短视频：`handdraw-story-video`
   - 手绘日记漫画风竖屏短视频：`story-to-handdrawn-video`
3. **画转视频 / 手绘转动画 / 图生视频**
   - 零 API 立刻出片（Canvas 2D 分层 12fps 沸腾线 / SVG 笔画生长 / 交互预览）：内置 `sketch-to-short-animation`
   - 单张平画 → 60fps 2.5D 视差景深短视频：`banana3-25d-parallax`
   - 35 种艺术风格代码动态画作：`huashu-art-motion`
   - p5.js + p5.brush 水彩墨线手绘动画：`painted-animation`
   - 即梦 Seedance 2.5 中文导演提示词（图生视频/首尾帧/画风锁定）：`seedance-2-5-video-director`
   - 跨模型图生视频导演（Seedance / Kling 3.0 可灵 / Veo / Runway）：`visual-director-video`
   - Gemini Omni 1.2 Flash 直接生成/编辑视频：内置 `gemini-omni-flash-api`

## 执行约定

- 任何画作或视频输入文件，默认保留原文件不覆盖，所有导出产物统一写入 `workspace/outputs/`。
- 画转视频时必须遵守 **媒介保真原则**：保留水彩纸纹、颜料晕染、油画笔触或铅笔线条，避免 AI 擅自“写实化/3D 塑料化”。
- 竖屏短视频默认输出 `1080×1920` (9:16)、`30fps`（或手绘动画 `24fps` + `12fps` on-twos）、`H.264 (yuv420p)`、音频归一化 `-16 LUFS`。
