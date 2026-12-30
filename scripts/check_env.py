#!/usr/bin/env python3
"""Environment & Skill Readiness Checker for Short-Video Studio."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".agents" / "skills"


def check_cmd(name: str):
    path = shutil.which(name)
    if not path:
        return False, "MISSING"
    try:
        out = subprocess.check_output([name, "-version"], stderr=subprocess.STDOUT, text=True, timeout=5)
        ver = out.splitlines()[0][:60]
    except Exception:
        try:
            out = subprocess.check_output([name, "--version"], stderr=subprocess.STDOUT, text=True, timeout=5)
            ver = out.splitlines()[0][:60]
        except Exception:
            ver = path
    return True, ver


def check_py_mod(mod: str):
    try:
        __import__(mod)
        return True
    except Exception:
        return False


def main():
    print("=== Short-Video Studio Environment Check ===\n")
    print("[CLI Tools]")
    for cmd in ["ffmpeg", "ffprobe", "python3", "node", "npm", "npx", "git"]:
        ok, info = check_cmd(cmd)
        mark = "OK  " if ok else "MISS"
        print(f"  [{mark}] {cmd:10s} -> {info}")

    print("\n[Python Libraries]")
    for mod in ["PIL", "numpy", "cv2", "playwright"]:
        ok = check_py_mod(mod)
        mark = "OK  " if ok else "MISS"
        print(f"  [{mark}] {mod}")

    print("\n[Workspace Skills (.agents/skills/)]")
    if SKILLS_DIR.is_dir():
        skills = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
        for s in skills:
            print(f"  [OK  ] {s.name}")
        print(f"\nTotal workspace skills discovered: {len(skills)}")
    else:
        print("  [MISS] .agents/skills/ not found")

    manifest_path = ROOT / "SKILLS_MANIFEST.json"
    if manifest_path.is_file():
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        print(f"Tracked upstream skills in SKILLS_MANIFEST.json: {len(data)}")

    print("\n[Workspace Folders]")
    for sub in ["drawings", "footage", "audio", "outputs"]:
        d = ROOT / "workspace" / sub
        files = [f for f in d.iterdir() if f.name != ".gitkeep"] if d.is_dir() else []
        print(f"  workspace/{sub:10s}: {len(files)} file(s)")


if __name__ == "__main__":
    main()
