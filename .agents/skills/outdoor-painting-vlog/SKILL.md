---
name: outdoor-painting-vlog
description: Direct, edit, and animate outdoor painting (plein air / 户外画画 / 户外写生) short videos for Douyin, Xiaohongshu, Bilibili, Reels, and Shorts. Use when the user wants to edit plein air painting footage/timelapses, turn a finished outdoor painting or sketch into a living short video (real-to-painting reveal, 2.5D parallax, living watercolor/oil animation, stroke-reveal process), color-grade paper and pigment footage, mix brush ASMR with nature ambience, or plan an outdoor sketching vlog script and shot list.
---

# Outdoor Painting & Sketch-to-Video Director (户外画画短视频导演)

A production playbook tailored for **outdoor painting / plein air (户外写生)** and **painting-to-video (画转视频)** vertical short-form content (`9:16`, `1080×1920`, `15–60s`).

This skill orchestrates the repository's specialized skills (`ffmpeg-skill`, `sketch-to-short-animation`, `banana3-25d-parallax`, `huashu-art-motion`, `claude-drawing-skill`, `seedance-2-5-video-director`, `visual-director-video`, `handdraw-story-video`, `capcut-edit`) into one cohesive outdoor-art workflow.

---

## Step 1: Identify Assets & Pick a Format

Inspect what the user has placed in `workspace/drawings/`, `workspace/footage/`, or uploaded in chat, and select one of the **4 proven formats**:

| Format | Best When User Has... | Target Length | Core Skills Chained |
| :--- | :--- | :--- | :--- |
| **A. 实景 × 画作一秒活过来 (Real-to-Living-Art)** | 户外实景照片/视频 + 成画照片 | 10–20s | `ffmpeg-skill` + (`banana3-25d-parallax` / `sketch-to-short-animation` / `seedance-2-5-video-director` / `gemini-omni-flash-api`) |
| **B. 户外写生延时 Vlog (Plein Air Timelapse)** | 多段户外画画实拍/延时素材 + 空镜 | 25–55s | `ffmpeg-skill` + `video-editing` + (`capcut-edit` optional) |
| **C. 单张画作动起来 (Single Painting to Film)** | 仅有一张（或多张）画作照片 | 8–20s | `sketch-to-short-animation` / `banana3-25d-parallax` / `huashu-art-motion` / `painted-animation` / `visual-director-video` |
| **D. 白纸到成画过程短片 (Line-Reveal & Coloring)** | 线稿/插画或文字故事 | 20–45s | `handdraw-story-video` / `story-to-handdrawn-video` / `claude-drawing-skill` |

---

## Step 2: Outdoor Painting Short-Video Structure (黄金节奏模板)

Short-form art viewers decide within **1.8 seconds** whether to stay. Never start with 5 seconds of setting up an easel.

### Template A — Real-to-Living-Art (12–18s)
1. **0.0–2.0s Hook (成画预告 / 举画对齐)**: Hold the finished painting up against the real scenery, or start with a crisp brushstroke sound + "把今天的晚霞装进画本".
2. **2.0–5.5s Quick Process Flash (快切写生瞬间)**: 3–4 micro-cuts (`0.6–1.0s` each) — dipping brush in water, mixing warm pigment on palette, laying down the sky wash, final highlight stroke.
3. **5.5–8.5s The Match-Cut Reveal (实景切画作)**: Wipe / match-cut from real landscape to aligned painting (`xfade=wipeleft` or `dissolve`, `0.5s`).
4. **8.5–15.0s The Painting Comes Alive (画转视频高潮)**: Animate ONLY natural elements inside the painting (drifting clouds, shimmering water, swaying grass/trees, warm sunlight dappled flicker, drifting petals/birds) while keeping paper grain and brushwork 100% authentic.
5. **15.0–18.0s Hold & Breathe (治愈定格)**: Pull back slightly to show the sketchbook border + signature, soft ambient wind/birdsong fade out.

### Template B — Plein Air Timelapse Vlog (30–50s)
1. **0.0–2.5s Result Hook**: Show a 1.5s glimpse of the completed painting next to the real outdoor view, or a striking first wash stroke.
2. **2.5–6.0s Scene Establishing (环境空镜)**: 2 shots (`1.5–2.0s`) — wide outdoor scenery + opening sketchbook / palette close-up (keep natural wind/bird/water audio).
3. **6.0–24.0s Dynamic Timelapse (分层变速写生)**:
   - Never run one static 20s timelapse at constant speed!
   - Alternate **speed ramps**: `10x–16x` for large washes/blocking → drop to `1x` (or `0.8x`) for `1.5s` on satisfying moments (wet-on-wet pigment bloom, crisp ink detail, white gouache highlight) → cut angle or gentle `1.0 → 1.08` digital zoom-in on each stage (Pencil Sketch → Base Wash → Midtones → Details).
4. **24.0–36.0s Painting vs Reality Comparison (实景对比 / 画作微动)**: Side-by-side / swipe reveal + optional 4s living-painting clip.
5. **36.0–45.0s Closing Mood**: Pack brush / close sketchbook / sunset light on paper, gentle title card.

---

## Step 3: FFmpeg Production Recipes (实拍与写生后期配方)

### 1. Vertical 9:16 Reframe + Warm Plein-Air Color Grade
Preserves crisp paper warmth and rich watercolor/oil pigment without blowing out white paper highlights:
```bash
ffmpeg -i input.mp4 \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.06:saturation=1.12:brightness=0.01,colorbalance=rs=0.02:gs=0.01:bs=-0.02,unsharp=5:5:0.5:5:5:0.0" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k output_9x16.mp4
```

### 2. Painting Timelapse Speedup (e.g., 12x) with Smooth 30fps Output
```bash
ffmpeg -i raw_painting.mp4 \
  -vf "setpts=PTS/12,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30" \
  -an -c:v libx264 -crf 18 -pix_fmt yuv420p timelapse_12x.mp4
```

### 3. Real Scene → Painting Wipe Reveal (`xfade`)
Match resolution & fps on both clips first (`1080×1920`, `30fps`), then wipe across at `t=3.0s`:
```bash
ffmpeg -i real_scene.mp4 -i painting_clip.mp4 \
  -filter_complex "[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];[v0][v1]xfade=transition=wipeleft:duration=0.6:offset=3.0[v]" \
  -map "[v]" -c:v libx264 -crf 18 -pix_fmt yuv420p reveal.mp4
```

### 4. Still Painting Photo → Gentle Breathing Ken Burns Push-In (Zero API, Instant)
```bash
ffmpeg -loop 1 -i workspace/drawings/painting.jpg -t 6 \
  -vf "scale=2160:-2,zoompan=z='min(zoom+0.0008,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=180:s=1080x1920:fps=30,format=yuv420p" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p painting_kenburns.mp4
```

### 5. Three-Layer Audio Mix (Brush ASMR + Nature Ambience + Lo-Fi BGM)
Keep brush scratches & outdoor wind tactile while keeping music warm and non-intrusive:
```bash
ffmpeg -i video_with_brush.mp4 -i nature_ambience.mp3 -i bgm.mp3 \
  -filter_complex "\
    [0:a]volume=1.0,highpass=f=80[a0];\
    [1:a]volume=0.22[a1];\
    [2:a]volume=0.18,afade=t=in:st=0:d=1.2,afade=t=out:st=16:d=2.0[a2];\
    [a0][a1][a2]amix=inputs=3:duration=first:dropout_transition=2,loudnorm=I=-16:TP=-1.5:LRA=11[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k final_mixed.mp4
```

---

## Step 4: Painting-to-Video Medium Preservation Rules (画转视频防翻车规范)

Whenever sending an outdoor painting to an AI video model (`Seedance 2.5`, `Kling 3.0`, `Gemini Omni 1.2 Flash`, `Wan 2.2`, `Veo`) or local animation engine:

1. **Lock the Physical Medium (严禁变塑料/变写实照片)**:
   - Always explicitly name the visible medium & paper substrate:
     - Watercolor: `cold-press 300gsm textured watercolor paper, visible pigment granulation, soft wet-on-wet blooms, hand-painted watercolor brushstrokes, no 3D render, no photorealism`
     - Oil / Gouache: `visible impasto brushstrokes, canvas weave texture, matte gouache / rich oil paint edges, painterly lighting, no smooth CGI`
     - Pen & Wash (钢笔淡彩): `hand-inked fountain pen linework with subtle ink wobble, translucent watercolor washes, sketchbook paper grain`
2. **Animate Subtle Environmental Motion, Not Structural Morphing**:
   - **Good motions**: slow drifting clouds, rippling water reflections, gentle wind swaying grass/leaves/clothes, warm sunlight patches breathing across foliage, distant birds gliding, steam/mist drifting.
   - **Avoid**: drastic 180° camera orbits, sudden subject morphing, rapid zooms that break painted perspective.
3. **Keep Clips 4–6 Seconds per Shot**:
   - Longer single generations cause style drift; chain multiple 4–5s shots anchored to the original clean painting image (or first/last frame transitions).
4. **Local Zero-Cost Alternative Always Ready**:
   - If the user has no paid video API key configured yet, immediately offer and execute:
     - **Option 1**: `sketch-to-short-animation` (layered Canvas 2D with 12fps on-twos line boil + parallax + WebAudio foley → instant playable HTML + MP4 export)
     - **Option 2**: `banana3-25d-parallax` (foreground/midground/background depth parallax at 60fps preserving original pixels)
     - **Option 3**: `huashu-art-motion` or `painted-animation` (code-driven watercolor/art motion)

---

## Step 5: Deliverable Checklist Before Exporting

- [ ] Aspect ratio matches target platform (`1080×1920` 9:16 for Douyin/XHS/Reels/Shorts, or `1920×1080` 16:9 for Bilibili/YouTube).
- [ ] First 2 seconds have an unmistakable visual hook (finished painting, bold brushstroke, or real-to-art contrast).
- [ ] Painting colors and paper texture look natural (not over-sharpened or neon-saturated).
- [ ] Safe margins respected: keep captions/titles inside middle 70% vertically so Douyin/Xiaohongshu UI buttons don't cover them.
- [ ] Audio loudness normalized around `-16 LUFS` with clean fade-in/out.
