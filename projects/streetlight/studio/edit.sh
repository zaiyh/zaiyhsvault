#!/bin/sh
# Streetlight: from graded frames to the master and the phone copy (every cut that leaves the PC goes through here:
# captions, effects, stereo mix). usage (studio folder, Git Bash):
#   sh projects/streetlight/studio/edit.sh <graded frames dir> "<name>"      e.g. out/streetlight/v2g "Streetlight V2"
# writes out/streetlight/<name> master.mp4 and out/streetlight/<name>.mp4 (HEVC, two-pass, hvc1, under 30 MB)
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
G=${1:-out/streetlight/v2g}; NAME=${2:-Streetlight V2}
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
N=$(cat out/streetlight/v2_end.txt)                                   # frames of picture (2,116)
have=$(ls "$G" | grep -c '^[0-9][0-9][0-9][0-9]\.jpg$'); [ "$have" -eq "$N" ] || { echo "edit: $G holds $have frames, the video has $N"; exit 1; }
# 1. frames for the render: post with no blur and no smoothing, then the plan's 1.5 s of black after the pull
rm -rf public/blender/streetlight
$PY scripts/roblox/post_frames.py projects/streetlight/studio/V2Shots.lua "$G" public/blender/streetlight --k 0 --shutter 0
$PY projects/streetlight/make_captions.py
$PY -c "
import json, sys
from PIL import Image
n = int(sys.argv[1]); count = json.load(open('projects/streetlight/blender_final.json', encoding='utf8'))['count']
w, h = Image.open('public/blender/streetlight/0000.jpg').size
for i in range(n, count): Image.new('RGB', (w, h)).save(f'public/blender/streetlight/{i:04d}.jpg', quality=92)
print('black frames', n, 'to', count - 1, 'at', w, 'x', h)" "$N"
# 2. sound
sh projects/streetlight/studio/mix.sh
# 3. the master (captions drawn by Remotion)
npx remotion render src/index.ts BlenderFinal "out/streetlight/$NAME master.mp4" --props=projects/streetlight/blender_final.json --image-format=png --crf=10 --audio-bitrate=320k --pixel-format=yuv420p --color-space=bt709 --x264-preset=slow --log=error > out/logs/sl_render.log 2>&1 || { tail -5 out/logs/sl_render.log; exit 1; }
# 4. the phone copy: two-pass libx265, hvc1, about 29 MB (30 MB is the chat's limit)
D=$($PY -c "import json;print(json.load(open('projects/streetlight/blender_final.json', encoding='utf8'))['count'] / 30)")
VB=$($PY -c "print(int(min(6000, 29 * 8 * 1024 * 1024 / float('$D') / 1000 - 270)))")
"$FF" -v error -y -i "out/streetlight/$NAME master.mp4" -c:v libx265 -b:v "${VB}k" -x265-params "pass=1:stats=out/streetlight/x265.log:log-level=error" -preset medium -pix_fmt yuv420p -an -f null -
RF=node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe   # has libfdk_aac; ffmpeg's own aac adds short glitches
"$RF" -v error -y -i public/audio/streetlight.wav -c:a libfdk_aac -b:a 256k out/streetlight/snd.mp4
"$FF" -v error -y -i "out/streetlight/$NAME master.mp4" -i out/streetlight/snd.mp4 -map 0:v:0 -map 1:a:0 -c:v libx265 -b:v "${VB}k" -x265-params "pass=2:stats=out/streetlight/x265.log:log-level=error" -preset medium -pix_fmt yuv420p -tag:v hvc1 -c:a copy -movflags +faststart "out/streetlight/$NAME.mp4"
$PY scripts/sound_match.py public/audio/streetlight.wav "out/streetlight/$NAME master.mp4" "out/streetlight/$NAME.mp4"
rm -f out/streetlight/snd.mp4 out/streetlight/x265.log out/streetlight/x265.log.cutree
ls -l "out/streetlight/$NAME.mp4" "out/streetlight/$NAME master.mp4" | awk '{printf "%s  %.1f MB\n", $NF, $5 / 1048576}'
