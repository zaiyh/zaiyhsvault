#!/bin/sh
# Candles: the sound mix, one song from start to end (zaiyh 2026-12-26: "don't put two tracks"), then the phone
# check (music 8-14 dB under the voice through a 350 Hz high-pass). Writes public/audio/candles.wav
# usage (studio folder, Git Bash): sh projects/candles/studio/mix.sh
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
BED=${BED:-5}
END=$($PY -c "import json;print(json.load(open('projects/candles/words.json',encoding='utf-8-sig'))['speech_end'])")
TAIL=1.5   # 0.8 s of picture and 0.7 s of black after the last word
mkdir -p out/candles/mix public/audio out/logs
$PY projects/candles/make_sounds.py
$PY scripts/mix_audio.py audio/candles/narration.wav projects/candles/words.json out/candles/mix/candles.wav \
  --music audio/one-more-second/music_upbeat_beginning.m4a \
  --sounds projects/candles/sounds.json --bed-db "$BED" --tail "$TAIL" --stems out/candles/mix/stem
$PY scripts/phone_mix_check.py out/candles/mix/stem "$END" | tee out/logs/candles_mix_phone.log
$PY projects/candles/studio/mix_parts.py out/candles/mix/stem
cp out/candles/mix/candles.wav public/audio/candles.wav
"$FF" -hide_banner -i public/audio/candles.wav -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume" | sed 's/.*\] //'
