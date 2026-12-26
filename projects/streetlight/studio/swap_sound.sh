#!/bin/sh
# Sound-only notes (stage 8): the approved picture copied bit for bit, the new mix under it.
# usage (studio folder, Git Bash; run mix.sh first): sh projects/streetlight/studio/swap_sound.sh "Streetlight V2" "Streetlight V3"
set -e
cd "$(dirname "$0")/../../.."
FF=$(.venv/Scripts/python.exe -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
W=public/audio/streetlight.wav; [ "$W" -nt projects/streetlight/sounds.json ] || { echo "the mix is older than sounds.json: run mix.sh"; exit 1; }
O=out/streetlight
RF=node_modules/@remotion/compositor-win32-x64-msvc/ffmpeg.exe   # has libfdk_aac; ffmpeg's own aac adds short glitches
"$RF" -v error -y -i $W -c:a libfdk_aac -b:a 320k $O/snd_m.mp4; "$RF" -v error -y -i $W -c:a libfdk_aac -b:a 256k $O/snd_p.mp4
"$FF" -v error -y -i "$O/$1 master.mp4" -i $O/snd_m.mp4 -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$O/$2 master.mp4"
"$FF" -v error -y -i "$O/$1.mp4" -i $O/snd_p.mp4 -map 0:v:0 -map 1:a:0 -c copy -tag:v hvc1 -movflags +faststart "$O/$2.mp4"
rm -f $O/snd_m.mp4 $O/snd_p.mp4
.venv/Scripts/python.exe scripts/sound_match.py $W "$O/$2 master.mp4" "$O/$2.mp4"
for k in "" " master"; do
  a=$("$FF" -v error -i "$O/$1$k.mp4" -map 0:v -c copy -f md5 -); b=$("$FF" -v error -i "$O/$2$k.mp4" -map 0:v -c copy -f md5 -)
  [ "$a" = "$b" ] && echo "$2$k: picture identical to $1" || { echo "$2$k: PICTURE DIFFERS"; exit 1; }
done
"$FF" -hide_banner -i "$O/$2.mp4" -af volumedetect -vn -f null - 2>&1 | grep -E "Duration|Stream.*(Video|Audio).*(hevc|aac)|max_volume" | sed 's/.*\] //'
ls -l "$O/$2.mp4" | awk '{printf "%.1f MB\n", $5 / 1048576}'
