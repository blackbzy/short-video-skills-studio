#!/usr/bin/env bash
set -e
echo "=== Short-Video Studio 本地环境初始化 (macOS / Linux) ==="

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "[1/3] 未检测到 FFmpeg，正在尝试安装..."
  if command -v brew >/dev/null 2>&1; then
    brew install ffmpeg
  elif command -v apt-get >/dev/null 2>&1; then
    sudo apt-get update && sudo apt-get install -y ffmpeg
  else
    echo "请手动安装 ffmpeg 后重试。"
  fi
else
  echo "[1/3] FFmpeg 已安装: $(ffmpeg -version | head -n 1)"
fi

echo "[2/3] 安装常用 Python 依赖 (pillow, numpy, opencv-python-headless)..."
python3 -m pip install --upgrade pillow numpy opencv-python-headless

echo "[3/3] 运行仓库自检..."
python3 scripts/check_env.py
