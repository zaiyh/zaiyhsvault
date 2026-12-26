#!/bin/sh
# Raffle: the sound mix, same recipe as Streetlight (song 2 starts 13.2 s in, its lows cut), then the phone check
# (music 8-14 dB under the voice through a 350 Hz high-pass, each song on its own). Writes public/audio/raffle.wav
# usage (studio folder, Git Bash): sh projects/raffle/studio/mix.sh
set -e
cd "$(dirname "$0")/../../.."
export PYTHONUTF8=1
PY=.venv/Scripts/python.exe
FF=$($PY -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
SHELF=${SHELF:--20}; BED=${BED:-5}
AT=$($PY -c "import sys;sys.path.insert(0,'projects/raffle/studio');import shots;print(shots.times()[18])")   # shot 19: 'That night,'
END=$($PY -c "import json;print(json.load(open('projects/raffle/words.json',encoding='utf-8-sig'))['speech_end'])")
TAIL=1.5   # 0.8 s of picture and 0.7 s of black after the last word
mkdir -p out/raffle/mix public/audio out/logs
$PY projects/raffle/make_sounds.py
"$FF" -v error -y -ss 13.2 -t 22 -i audio/one-more-second/music_sad_ending.m4a -af "highpass=f=70,lowshelf=g=$SHELF:f=300" -ar 48000 out/raffle/mix/music_sad_phone.wav
$PY scripts/mix_audio.py audio/raffle/narration.wav projects/raffle/words.json out/raffle/mix/raffle.wav \
  --music audio/one-more-second/music_upbeat_beginning.m4a --music2 out/raffle/mix/music_sad_phone.wav --music2-at "$AT" --music2-db -1.5 \
  --sounds projects/raffle/sounds.json --bed-db "$BED" --tail "$TAIL" --stems out/raffle/mix/stem
$PY scripts/phone_mix_check.py out/raffle/mix/stem "$END" "$AT" | tee out/logs/raffle_mix_phone.log
cp out/raffle/mix/raffle.wav public/audio/raffle.wav
"$FF" -hide_banner -i public/audio/raffle.wav -af volumedetect -f null - 2>&1 | grep -E "max_volume|mean_volume" | sed 's/.*\] //'
