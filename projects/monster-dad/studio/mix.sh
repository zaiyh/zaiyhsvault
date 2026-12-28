#!/bin/sh
# Monster Dad: the sound mix (recipe: projects/candles/studio/mix.sh), same song as Candles. usage: sh projects/monster-dad/studio/mix.sh [clip seconds]
set -e
cd "$(dirname "$0")/../../.."; export PYTHONUTF8=1; PY=.venv/Scripts/python.exe; O=out/monster-dad/mix; mkdir -p $O public/audio
$PY projects/monster-dad/make_sounds.py
$PY scripts/mix_audio.py audio/monster-dad/narration.wav projects/monster-dad/words.json $O/full.wav --music audio/one-more-second/music_upbeat_beginning.m4a --sounds projects/monster-dad/sounds.json --bed-db "${BED:-5}" --tail 0.3 --stems $O/stem
$PY scripts/phone_mix_check.py $O/stem "${1:-45.718}"
if [ -n "$1" ]; then ffmpeg -v error -y -i $O/full.wav -t "$1" -af "afade=t=out:st=$($PY -c "print($1-.06)"):d=0.06" public/audio/monster-dad.wav; else cp $O/full.wav public/audio/monster-dad.wav; fi
ffmpeg -hide_banner -i public/audio/monster-dad.wav -af volumedetect -f null - 2>&1 | grep -E "Duration|max_volume|mean_volume"
