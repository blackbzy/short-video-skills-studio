# 剪短视频工作仓（户外画画 · 画转视频 · 短视频剪辑）

本仓库是一个面向 AI Coding Agent（Antigravity / Claude Code / Codex 等）的**短视频创作与剪辑仓库**，聚焦三大场景：

1. **户外画画 / 写生内容创作**（户外写生 Vlog 节奏、水彩/油画/山水等 83 种画风、线稿显现与渐变上色）
2. **画转视频 / 手绘转动画 / 图生视频**（零成本本地 Canvas 沸腾线动画、2.5D 视差景深、代码艺术动画、即梦 Seedance 2.5 / 可灵 Kling 3.0 / Gemini Omni 导演工作流）
3. **短视频剪辑与后期**（FFmpeg 裁切/调色/变速/混音、全链路剪辑流、CapCut/剪映草稿编辑、Remotion 代码包装）

所有引入的成熟开源 Skill 均放置在 `.agents/skills/` 目录下，符合开放 `SKILL.md` 规范，可被 Antigravity 自动发现与按需调用。

---

## 目录结构

```text
.
├── .agents/skills/          # 14 个本仓工作区 Skill（自动发现）
├── workspace/
│   ├── drawings/            # 放手绘画作 / 写生照片 / 线稿（测试画转视频放这里）
│   ├── footage/             # 放户外画画实拍 / 延时视频 / 空镜素材
│   ├── audio/               # 放 BGM / 户外风声鸟鸣 / 画笔 ASMR / 旁白
│   └── outputs/             # 导出的短视频成品（MP4 / GIF / HTML 预览 / 剪映草稿）
├── scripts/
│   ├── check_env.py         # 环境与 Skill 一键自检脚本
│   ├── setup_local.ps1      # Windows 一键安装 FFmpeg 与 Python 依赖
│   └── setup_local.sh       # macOS / Linux 一键安装依赖
├── LOCAL_WORKFLOW_PROMPTS.md # 本地 Agent 剪辑提示词 + 即梦 Seedance 2.5 / 可灵 3.0 画转视频提示词
├── AGENTS.md                # Agent 自动路由与成片规范
└── SKILLS_MANIFEST.json     # 开源 Skill 上游来源、Star 数、Commit 与协议清单
```

---

## 已搜集的成熟 Skill 清单

### 一、户外画画 / 绘画风格 / 过程展示

| Skill 目录 | 上游仓库 | 社区热度 | 协议 | 核心能力 |
| :--- | :--- | :---: | :---: | :--- |
| [`outdoor-painting-vlog`](.agents/skills/outdoor-painting-vlog/SKILL.md) | 本仓定制 | — | MIT | 户外画画写生短视频导演：实景×画作转场、延时变速节奏、水彩/油画调色、画笔 ASMR 混音与防塑料感规范 |
| [`claude-drawing-skill`](.agents/skills/claude-drawing-skill/SKILL.md) | [cloveric/claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) | ★ 829 | MIT | 零生图模型、纯代码程序化绘画：内置 83 种画风（水彩、油画、水墨山水、粉彩、炭笔、浮世绘等） |
| [`story-to-handdrawn-video`](.agents/skills/story-to-handdrawn-video/SKILL.md) | [gnipbao/story-to-handdrawn-video](https://github.com/gnipbao/story-to-handdrawn-video) | ★ 2.7k | MIT | 手绘日记漫画风竖屏短视频：故事文案或有序画稿转三阶段揭示动画 |
| [`handdraw-story-video`](.agents/skills/handdraw-story-video/SKILL.md) | [xiejunjie524/handdraw-story-video](https://github.com/xiejunjie524/handdraw-story-video) | ★ 843 | MIT | 手绘插画转「线稿逐步显现 + 渐变上色」35–45 秒治愈系竖屏短视频 |
| [`visual-director-image`](.agents/skills/visual-director-image/SKILL.md) | [smixs/visual-skills](https://github.com/smixs/visual-skills) (`image/`) | ★ 1.1k | CC-BY-4.0 | AI 绘画视觉导演：光影、构图、写生画风与画面一致性提示词设计 |

### 二、画转视频 / 手绘转动画 / 图生视频

| Skill 目录 | 上游仓库 | 社区热度 | 协议 | 核心能力 |
| :--- | :--- | :---: | :---: | :--- |
| [`huashu-art-motion`](.agents/skills/huashu-art-motion/SKILL.md) | [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | ★ 9.3k | MIT | 花叔艺术动画 Skill：35+ 种艺术风格与 9 种解说动画语法，用代码让静态画作动起来 |
| [`banana3-25d-parallax`](.agents/skills/banana3-25d-parallax/SKILL.md) | [maobao-ai/banana3-25d-parallax](https://github.com/maobao-ai/banana3-25d-parallax) | ★ 1.4k | MIT | 单张平面画作转 60fps 2.5D 视差景深短视频：保留原图像素，特别适合风景画立体运镜 |
| [`visual-director-video`](.agents/skills/visual-director-video/SKILL.md) | [smixs/visual-skills](https://github.com/smixs/visual-skills) (`video/`) | ★ 1.1k | CC-BY-4.0 | 电影级 AI 视频导演：面向 Seedance 2.5、Kling 3.0 可灵、Veo、Runway 的图生视频与分镜运镜提示词 |
| [`seedance-2-5-video-director`](.agents/skills/seedance-2-5-video-director/SKILL.md) | [liyue-aigc/seedance-2-5-video-director](https://github.com/liyue-aigc/seedance-2-5-video-director) | ★ 994 | MIT | 中文即梦 Seedance 2.5 视频导演：图生视频、首尾帧平滑过渡、人物/画风锁定与续写 |
| [`painted-animation`](.agents/skills/painted-animation/SKILL.md) | [tuzhechen2005/opus-video-skills](https://github.com/tuzhechen2005/opus-video-skills) | ★ 665 | 见上游 | 水彩墨线手绘动画引擎（p5.js + p5.brush）：沸腾线条、水彩晕染笔触、无头浏览器逐帧渲染 MP4 |
| *(内置)* `sketch-to-short-animation` | 环境内置 | — | — | 手绘草图/插画转 3–30s 短动画：零 API 依赖 Canvas 2D 分层 12fps 沸腾线 + SVG 笔画生长 + 交互式 HTML/MP4 |
| *(内置)* `gemini-omni-flash-api` | 环境内置 | — | — | Gemini Omni 1.2 Flash 首帧/首尾帧图生视频与生成式视频编辑 |

### 三、剪短视频 / 剪辑后期与代码合成

| Skill 目录 | 上游仓库 | 社区热度 | 协议 | 核心能力 |
| :--- | :--- | :---: | :---: | :--- |
| [`ffmpeg-skill`](.agents/skills/ffmpeg-skill/SKILL.md) | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | ★ 19.3k | 见上游 | FFmpeg 智能剪辑：一句指令完成裁切、拼接、竖屏转换、调色、字幕、变速与自动结果检查 |
| [`remotion-best-practices`](.agents/skills/remotion-best-practices/SKILL.md) | [remotion-dev/skills](https://github.com/remotion-dev/skills) | ★ 10.6k | 见上游 | Remotion 官方 Agent Skill：用 React/TypeScript 程序化制作动效标题、字幕与短视频模板 |
| [`capcut-edit`](.agents/skills/capcut-edit/SKILL.md) | [renezander030/capcut-cli](https://github.com/renezander030/capcut-cli) | ★ 1.5k | MIT | CapCut / 剪映草稿编辑 Skill：管理字幕、轨道时间线，导出草稿供剪映直接二次精修 |
| [`video-editing`](.agents/skills/video-editing/SKILL.md) | [affaan-m/ECC](https://github.com/affaan-m/ECC) (`skills/video-editing`) | ★ 332k | MIT | 全链路 AI 视频剪辑工作流：从实拍原始素材到 FFmpeg 粗剪、Remotion 动效包装与交付 |

---

## 快速上手：待会这样试画和视频

1. **检查环境**：
   ```bash
   python3 scripts/check_env.py
   ```
2. **试「画转视频」**：
   - 把一张你的户外画作或草图放进 `workspace/drawings/`（或直接在对话中上传图片），说：
     - *「用本地零成本方案让这张画动起来，保留水彩纸纹，做成 9:16 竖屏预览 + MP4」*（触发 `sketch-to-short-animation` / `outdoor-painting-vlog`）
     - *「把这张风景画做成 2.5D 景深视差短视频」*（触发 `banana3-25d-parallax`）
     - *「给我写一套即梦 Seedance 2.5 / 可灵 Kling 3.0 的画转视频首尾帧提示词」*（触发 `seedance-2-5-video-director` / `visual-director-video`）
3. **试「代码画画 + 动画」**：
   - *「先用 claude-drawing-skill 画一幅户外湖边日落水彩写生，再用 huashu-art-motion / painted-animation 让它动起来」*
4. **试「户外写生实拍剪辑」**：
   - 把户外实拍/延时素材放进 `workspace/footage/`，说：
     - *「按户外写生延时 Vlog 节奏剪成 30 秒 9:16 竖屏，加速画画过程并在高光处恢复原速，最后做实景到画作的擦除转场」*（触发 `outdoor-painting-vlog` + `ffmpeg-skill`）
