#!/bin/sh
# Raffle: the sound mix, one song from start to end (zaiyh 2026-12-26: "don't put two tracks"), then the phone
# check (music 8-14 dB under the voice through a 350 Hz high-pass). Writes public/audio/raffle.wav
# usage (studio folder, Git Bash): sh projects/raffle/studio/mix.sh
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
BED=${BED:-5}
END=$($PY -c "import json;print(json.load(open('projects/raffle/words.json',encoding='utf-8-sig'))['speech_end'])")
TAIL=1.5   # 0.8 s of picture and 0.7 s of black after the last word
mkdir -p out/raffle/mix public/audio out/logs
$PY projects/raffle/make_sounds.py
$PY scripts/mix_audio.py audio/raffle/narration.wav projects/raffle/words.json out/raffle/mix/raffle.wav \
  --music audio/one-more-second/music_upbeat_beginning.m4a \
  --sounds projects/raffle/sounds.json --bed-db "$BED" --tail "$TAIL" --stems out/raffle/mix/stem
$PY scripts/phone_mix_check.py out/raffle/mix/stem "$END" | tee out/logs/raffle_mix_phone.log
cp out/raffle/mix/raffle.wav public/audio/raffle.wav
"$FF" -hide_banner -i public/audio/raffle.wav -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume" | sed 's/.*\] //'
