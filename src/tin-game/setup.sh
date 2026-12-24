#!/bin/bash
# cài công cụ và tải giọng đọc (chạy trong thư mục này)
pip install --break-system-packages -q sherpa-onnx soundfile cairocffi opencv-python-headless scipy numpy
mkdir -p dl w; B=https://github.com/k2-fsa/sherpa-onnx/releases/download
curl -sL -o dl/s.tar.bz2 $B/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 &
curl -sL -o dl/w.tar.bz2 $B/asr-models/sherpa-onnx-whisper-small.tar.bz2 & wait
cd dl; for f in *.bz2; do tar xjf $f; done; ls
fc-list | grep -c "Fira Sans Black"; fc-list | grep -c Anton
