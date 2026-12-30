# Windows 一键初始化本地短视频剪辑环境（PowerShell）
Write-Host "=== Short-Video Studio 本地环境初始化 (Windows) ===" -ForegroundColor Cyan

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "[1/3] 未检测到 FFmpeg，正在尝试通过 winget 安装..." -ForegroundColor Yellow
    winget install --id Gyan.FFmpeg -e --source winget
} else {
    Write-Host "[1/3] FFmpeg 已安装: $(ffmpeg -version | Select-Object -First 1)" -ForegroundColor Green
}

if (Get-Command python -ErrorAction SilentlyContinue) {
    Write-Host "[2/3] 安装常用图像与视频处理 Python 依赖 (Pillow, numpy, opencv-python-headless)..." -ForegroundColor Yellow
    python -m pip install --upgrade pillow numpy opencv-python-headless
} else {
    Write-Host "[2/3] 未检测到 python，请先安装 Python 3.10+" -ForegroundColor Red
}

Write-Host "[3/3] 运行仓库环境与 Skill 自检..." -ForegroundColor Cyan
python scripts/check_env.py
