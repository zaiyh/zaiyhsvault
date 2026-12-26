#!/bin/sh
# Memory Shop: the sound mix. Voice + song 1 + song 2 (from "I opened the shed door.", s36) + the cues of make_sounds.py, then the
# phone check. Song 2 is nearly all sub-bass: it starts 13.2 s in and its lows are cut, as in projects/streetlight/studio/mix.sh.
# usage (studio folder, Git Bash): sh projects/memory-shop/studio/mix.sh        writes public/audio/memory-shop.wav
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
SHELF=${SHELF:--20}; BED=${BED:-5}; AT=38.21; END=68.387
mkdir -p out/memory-shop/mix public/audio
$PY projects/memory-shop/make_sounds.py
"$FF" -v error -y -ss 13.2 -t 33 -i audio/one-more-second/music_sad_ending.m4a -af "highpass=f=70,lowshelf=g=$SHELF:f=300" -ar 48000 out/memory-shop/mix/music_sad_phone.wav
$PY scripts/mix_audio.py audio/memory-shop/narration.wav projects/memory-shop/words.json out/memory-shop/mix/memory-shop.wav \
  --music audio/one-more-second/music_upbeat_beginning.m4a --music2 out/memory-shop/mix/music_sad_phone.wav --music2-at "$AT" \
  --sounds projects/memory-shop/sounds.json --bed-db "$BED" --tail 1.513 --stems out/memory-shop/mix/stem
$PY scripts/phone_mix_check.py out/memory-shop/mix/stem "$END" "$AT"
cp out/memory-shop/mix/memory-shop.wav public/audio/memory-shop.wav
"$FF" -hide_banner -i public/audio/memory-shop.wav -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume" | sed 's/.*\] //'
