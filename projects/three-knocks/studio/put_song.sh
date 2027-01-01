#!/usr/bin/env bash
# Puts a song and the sounds in the finished picture, no new render. usage (repo root, Git Bash): [NEWPIC=1] put_song.sh <song file> <name for the files>
# NEWPIC=1 after every new render: the phone picture is made again from picture.mp4 and kept as phone_picture.mp4. Without it the last phone picture is used
set -e; export PYTHONUTF8=1; P=.venv/Scripts/python.exe; SONG="$1"; N="$2"; T=out/three-knocks/full; D=renders/three-knocks
M="$D/Three Knocks DRAFT - master, $N.mp4"; PH="$D/Three Knocks DRAFT - phone, $N.mp4"
FF=node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe; IF=$($P -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())" | tr '\\' '/' | tr -d '\r')
$P projects/three-knocks/make_sounds.py | cut -c1-10
$P scripts/mix_audio.py audio/three-knocks/narration.wav projects/three-knocks/words_mix.json public/audio/three-knocks.wav --music "$SONG" --bed-db "${BED:-13.6}" --steady-bed --sounds projects/three-knocks/sounds.json --stems $T/mix/m | tail -1
$P scripts/phone_mix_check.py $T/mix/m 102.6 | head -2; $P projects/three-knocks/studio/knock_check.py "$SONG"
"$FF" -v error -y -i public/audio/three-knocks.wav -c:a libfdk_aac -b:a 256k $T/snd.mp4
"$IF" -v error -y -i $T/picture.mp4 -i $T/snd.mp4 -map 0:v -map 1:a -c copy -movflags +faststart "$M"
PP=$T/phone_picture.mp4
[ -n "$NEWPIC" ] && "$IF" -v error -y -i $T/picture.mp4 -an -vf scale=720:1280:flags=lanczos -c:v libx264 -preset medium -crf 20 -maxrate 1950k -bufsize 3900k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv $PP
"$IF" -v error -y -i $PP -i $T/snd.mp4 -map 0:v -map 1:a -c copy -movflags +faststart "$PH"
$P scripts/sound_match.py public/audio/three-knocks.wav "$M" "$PH" | tail -3
$P scripts/listen.py "$PH" projects/three-knocks/script.txt 0 51 2>&1 | grep -v unsure | tail -5 & $P scripts/listen.py "$PH" projects/three-knocks/script.txt 51 103 2>&1 | grep -v unsure | tail -5 & wait
ls -la "$M" "$PH"
