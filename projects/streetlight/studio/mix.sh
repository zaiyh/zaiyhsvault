#!/bin/sh
# Streetlight: the sound mix. Voice + song 1 + song 2 (from "Click.") + the cues of make_sounds.py, stereo, then the
# phone check (music 8-14 dB under the voice through a 350 Hz high-pass, each song on its own).
# usage (studio folder, Git Bash): sh projects/streetlight/studio/mix.sh        writes public/audio/streetlight.wav
# Song 2 ("Snowfall", the same two songs as One More Second) is 99% sub-bass: it starts 13.2 s into the track (its first
# 13 s are near silence, as in One More Second) and its lows are cut (high-pass 70 Hz, low shelf SHELF dB at 300 Hz),
# or a phone plays nothing of it (lessons 2026-12-24).
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
SHELF=${SHELF:--20}; BED=${BED:-5}
AT=$($PY -c "import re;print(re.search(r'local CUTS = \{([^}]*)\}', open('projects/streetlight/studio/V2Shots.lua',encoding='utf8').read()).group(1).split(',')[43].strip())")   # shot 44: 'Click.'
END=$($PY -c "import json;print(json.load(open('projects/streetlight/words.json',encoding='utf-8-sig'))['speech_end'])")
mkdir -p out/streetlight/mix public/audio
$PY projects/streetlight/make_sounds.py
"$FF" -v error -y -ss 13.2 -t 30 -i audio/one-more-second/music_sad_ending.m4a -af "highpass=f=70,lowshelf=g=$SHELF:f=300" -ar 48000 audio/streetlight/music_sad_phone.wav
$PY scripts/mix_audio.py audio/streetlight/narration.wav projects/streetlight/words.json out/streetlight/mix/streetlight.wav \
  --music audio/one-more-second/music_upbeat_beginning.m4a --music2 audio/streetlight/music_sad_phone.wav --music2-at "$AT" \
  --sounds projects/streetlight/sounds.json --bed-db "$BED" --tail 1.5 --stems out/streetlight/mix/stem
$PY scripts/phone_mix_check.py out/streetlight/mix/stem "$END" "$AT" | tee out/logs/sl_mix_phone.log
cp out/streetlight/mix/streetlight.wav public/audio/streetlight.wav
"$FF" -hide_banner -i public/audio/streetlight.wav -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume" | sed 's/.*\] //'
