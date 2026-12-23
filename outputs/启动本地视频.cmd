@echo off
setlocal
cd /d D:\ComfyUI-Wan\ComfyUI
if not exist ..\venv\Scripts\python.exe (
  echo Missing D:\ComfyUI-Wan\venv
  pause
  exit /b 1
)
set PYTHONNOUSERSITE=1
set HF_HUB_OFFLINE=1
set HF_HOME=D:\ComfyUI-Wan\setup\hf
set PATH=D:\ffmpeg;%PATH%
curl.exe -fs --max-time 3 http://127.0.0.1:8188/system_stats >nul
if not errorlevel 1 (
  start "" "http://127.0.0.1:8188"
  exit /b 0
)
..\venv\Scripts\python.exe -X utf8 -s main.py --listen 127.0.0.1 --port 8188 --offline --auto-launch --disable-all-custom-nodes --reserve-vram 1.1 --disable-dynamic-vram --disable-pinned-memory --preview-method none
if errorlevel 1 pause
