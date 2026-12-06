#!/bin/sh
# Runs every Arabic tool on the sample files and prints the output.
cd "$(dirname "$0")/../skills" || exit 1
echo "== hookscore"; python3 ig-reel/hookscore.py ../tests/hooks_ar.txt
echo "== beats";     python3 ig-reel/beats.py ../tests/script_ar.txt --target 30
echo "== caption";   python3 ig-caption/caption.py ../tests/caption_ar.txt --keywords "ذكاء اصطناعي,أدوات مجانية"
echo "== detect AI-style";   python3 ig-human/detect.py ../tests/ai_style_ar.txt
echo "== detect human-style"; python3 ig-human/detect.py ../tests/human_style_ar.txt
echo "== humanize";  python3 ig-human/humanize.py ../tests/ai_style_ar.txt --report
