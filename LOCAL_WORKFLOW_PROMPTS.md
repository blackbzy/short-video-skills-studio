# 本地短视频剪辑 & 画转视频提示词手册

本文件收录了在本地克隆本仓库后，直接可用的 **AI Coding Agent 提示词**（Antigravity / Claude Code / Codex）以及 **AI 视频模型（即梦 Seedance 2.5 / 可灵 Kling 3.0 / Gemini Omni）画转视频提示词**。

---

## 一、给本地 AI Agent 的「户外画画 + 画转视频」万能接手提示词

> **使用方式**：在本地打开本仓库目录，把画作放进 `workspace/drawings/`、实拍/延时视频放进 `workspace/footage/`（如有音乐/环境音放 `workspace/audio/`），然后把下面整段提示词发给本地的 Antigravity / Claude Code / Codex：

```text
请先阅读本仓库的 AGENTS.md 和 .agents/skills/ 下的相关 Skill，并运行 python scripts/check_env.py 确认本地 FFmpeg / Python 环境就绪。

我的素材已放在：
- 画作图片：workspace/drawings/
- 实拍/延时视频：workspace/footage/
- 音频（可选）：workspace/audio/

请按以下要求帮我在本地制作一条 9:16 竖屏高清短视频（1080×1920，30fps，H.264 yuv420p，CRF 18，音频归一化 -16 LUFS），输出到 workspace/outputs/：

1. **优先调用仓库内的成熟 Skill**：
   - 剪辑节奏与户外写生调色：遵循 `outdoor-painting-vlog` + `ffmpeg-skill`
   - 若需要把单张画作做成 2.5D 景深运镜：调用 `banana3-25d-parallax`
   - 若需要做剪映二次精修草稿：调用 `capcut-edit`
2. **画面与清晰度铁律**：
   - 严禁压缩或降低原画清晰度，画作展示与结尾定格必须保持原生高分辨率锐利线条（不要糊、不要过度叠雾化光晕压低黑墨对比度）。
   - 若视频为横屏 16:9，请先分析画本和主体位置再做精准 9:16 居中裁切，确保画作主体完整。
   - 落笔延时段与高清成画之间做丝滑转场（暖光叠化或擦除转场），衔接位置对齐画作主体，不跳帧、不露黑边。
3. **成片风格**：
   - 纯画面情绪为主（除非我额外指定，否则不加多余大字字幕），保留画纸暖光与颜料/钢笔质感。
   - 保留真实画笔/铅笔声或配轻柔治愈系环境音，无爆音、淡入淡出自然。
4. **交付前自检**：
   - 导出后用 ffprobe 检查分辨率、帧率、时长与音轨，并抽 4~6 帧拼图给我看，确认清晰无瑕疵再结束。
```

---

## 二、即梦 Seedance 2.5 画转视频提示词（暖灯速写 · 落笔转成画活过来）

> **适用工具**：即梦 / Dreamina **Seedance 2.5**（多模态参考模式）
> **素材上传**：
> - `@Video 1`：上传你的落笔延时实拍视频（如 `paint2026-12-30.mp4`）
> - `@Image 1`：上传你的高清暖灯钢笔成画照片（如 `IMG_0068.jpeg`）
>
> 如只用单张成画做「画作活过来」，删掉 `@Video 1` 相关段落即可。

### 模式 A：单张高清成画 → 6~8 秒「暖灯下速写苏醒」（推荐，画质最稳、手部最清）

```text
请以 @Image 1 作为唯一首帧与视觉基准，生成一段 8 秒、9:16 竖屏、24fps 的治愈系手绘速写微动短视频。画面全程严格保留 @Image 1 中线圈速写本、粗糙暖白纸纹、右上角圆柱暖黄露营灯的真实光线方向，以及钢笔点描、排线与铅笔底稿的全部原始线条细节。

【时间轴执行】
- 0-2.5s：固定微距俯拍视角，画面保持 @Image 1 原貌的极高清晰度。右上角露营灯发出极轻柔的暖金色呼吸光晕，光束中缓缓飘过几粒细微的暖金色光尘，纸面光影自然温润。
- 2.5-6.0s：在完全不改变线条风格与人物结构的前提下，画中产生极其克制、温柔的二维手绘微动——上方人物的发丝与肩部随轻缓呼吸微微起伏，上方垂落的手与下方伸出的手各自沿着手腕自然极轻微地靠拢、指节轻颤（类似 12fps 传统二维手绘动画的轻柔生命力），墨线边缘保持清晰锐利，无扭曲、无融化。
- 6.0-8.0s：镜头极其缓慢、平稳地小幅推近（推进幅度不超过 5%）聚焦于轻靠在一起的双手，随即静止定格。露营灯暖光柔和包裹纸面，光尘缓缓飘散，留出安静治愈的结尾停顿。

【音频指示】
纯环境氛围音，无人声、无台词、无字幕：极轻的夜晚微风与温暖室内空气底噪，伴随若有若无的轻柔钢琴/八音盒单音和弦，情绪安静治愈，结尾 1 秒自然渐弱。

【连续性与禁止项】
- 严格锁定钢笔线稿 + 纸面速写媒介，手部所有排线与点描细节必须清晰锐利。
- 严禁将二维钢笔速写转化为三维 CG、写实真人摄影、光滑塑料质感或厚涂油画。
- 严禁手指多长、变形、糊成一团、线条闪烁融化，严禁出现多余物体、文字、水印或大幅甩镜。
```

### 模式 B：延时实拍 + 高清成画 → 10 秒「落笔成画，画作苏醒」（双素材参考）

```text
结合 @Video 1（暖灯下铅笔与钢笔落笔绘画过程）与 @Image 1（完成的暖灯钢笔速写高清成画），生成一段 10 秒、9:16 竖屏治愈系短视频。

【素材角色锁定】
- @Video 1：提供 0-4s 的真实落笔绘画动作、手部握笔姿态、线圈速写本与暖灯构图。
- @Image 1：锁定 4-10s 的最终成画线条、双手姿态、枕畔侧影、靴子细节与右上角圆柱暖灯的暖色光影。

【时间轴执行】
- 0-4s：延续 @Video 1 的竖屏近景俯拍，手握钢笔在暖灯下的线圈速写本上勾勒最后几笔双手排线细节，笔尖落纸利落自然。
- 4-5.5s：画笔顺势退出画面右下方，右上角露营灯暖光轻柔呼吸般亮起一瞬并迅速回稳，画面无痕对齐过渡至 @Image 1 的清晰完整成画状态，每一根钢笔线条清晰锐利。
- 5.5-8.5s：保持 @Image 1 的纸面质感与钢笔笔触 100% 不变，画中两只轻靠的手产生极细微的温柔靠拢与呼吸起伏，上方发丝轻动，暖灯斜射的光柱里浮现少量缓慢飘落的细小暖金尘埃。
- 8.5-10s：画面平稳定格在清晰的完整手绘速写上，暖灯微光温柔收尾。

【音频指示】
0-4s 保留清晰克制的钢笔笔尖划纸沙沙声 ASMR；4s 起随笔尖离开自然淡入轻柔温暖的钢琴氛围和弦，无人声对话，无屏幕文字字幕。

【连续性与禁止项】
- 全程维持同一本线圈速写本、同一暖黄灯光色温与同一钢笔速写画风。
- 严禁画作写实化、3D 化、过度磨皮或手指畸变模糊；严禁突然切镜或画面比例跳变。
```

---

## 三、可灵 Kling 3.0 / Gemini Omni 1.2 Flash 通用图生视频提示词（英文精简版）

> 上传 `IMG_0068.jpeg` 作为 **Start Frame（首帧）**（如需无缝循环，同时设为 **End Frame 尾帧**）：

```text
Use this image as the starting frame. Strictly preserve 100% of the hand-inked fountain pen linework, crisp crosshatching, fine stippling on the hands, spiral sketchbook paper grain, and the warm golden lighting from the top-right camping lantern. In a single unbroken locked-off shot (with at most a 3% ultra-slow gentle push-in), the warm lantern light gently breathes, tiny golden dust motes drift slowly diagonally through the warm light beam, and the two hand-drawn ink hands move with barely perceptible, tender 2D hand-drawn breathing motion while keeping every finger contour and ink dot razor-sharp. Strictly flat 2D ink-on-paper sketchbook aesthetic, subtle 12fps hand-drawn charm. Soft night-room ambience and gentle warm piano chord, no dialogue, no text. Negative: photorealistic skin, 3D CGI, plastic shading, blurry fingers, melting lines, extra fingers, flickering ink, fast camera move, scene cuts.
```

---

## 四、本地 FFmpeg 快速参考命令（拿到 AI 生成的「画作动起来」片段后，与实拍延时无损拼接）

当你用即梦 Seedance 2.5 / 可灵 3.0 生成了 6~8 秒高清「画作动起来」视频 `living_art.mp4`，直接把 `paint2026-12-30.mp4` 和 `living_art.mp4` 放进 `workspace/footage/`，用本地 FFmpeg 即可 3 秒无损拼出 1080×1920 成品：

```bash
# 1. 把 16:9 延时实拍精准裁成 9:16（聚焦线圈速写本与画作主体）并适当放慢 1.8x
ffmpeg -i workspace/footage/paint2026-12-30.mp4 \
  -vf "crop=608:1080:610:0,scale=1080:1920:flags=lanczos,setpts=1.8*PTS,fps=30,eq=contrast=1.05:saturation=1.06" \
  -an -c:v libx264 -crf 17 -pix_fmt yuv420p workspace/outputs/part1_timelapse.mp4

# 2. 统一 AI 画转视频片段的规格为 1080x1920 30fps
ffmpeg -i workspace/footage/living_art.mp4 \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" \
  -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k workspace/outputs/part2_living.mp4

# 3. 叠化无缝拼接（offset=2.6 表示在第 2.6 秒开始做 0.6 秒丝滑叠化）
ffmpeg -i workspace/outputs/part1_timelapse.mp4 -i workspace/outputs/part2_living.mp4 \
  -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.6:offset=2.6,format=yuv420p[v]" \
  -map "[v]" -map 1:a? -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k \
  workspace/outputs/final_short_1080p.mp4
```
