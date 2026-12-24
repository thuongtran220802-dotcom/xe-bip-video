#!/bin/bash
# Cài công cụ, tải giọng đọc và bộ nghe kiểm tra. Chạy một lần mỗi máy mới.
pip install --break-system-packages -q piper-tts playwright sherpa-onnx numpy scipy opencv-python-headless
mkdir -p /home/claude/tts && cd /home/claude/tts
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d vits-piper-vi_VN-vais1000-medium ] || curl -sL $B/tts-models/vits-piper-vi_VN-vais1000-medium.tar.bz2 | tar xj
[ -d sherpa-onnx-zipformer-vi-int8-2025-04-20 ] || curl -sL $B/asr-models/sherpa-onnx-zipformer-vi-int8-2025-04-20.tar.bz2 | tar xj
ls
python3 - <<'P'
from playwright.sync_api import sync_playwright as s
with s() as p:
    try: p.chromium.launch(args=['--ignore-gpu-blocklist']).close();print('chrome ok')
    except Exception as e: print('Playwright chưa có trình duyệt: chạy "playwright install chromium", hoặc thêm executable_path=/usr/bin/google-chrome vào shot.py.',str(e)[:200])
P
