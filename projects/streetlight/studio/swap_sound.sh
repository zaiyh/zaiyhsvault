#!/bin/sh
# Sound-only notes (stage 8): the approved picture copied bit for bit, the new mix under it.
# usage (studio folder, Git Bash; run mix.sh first): sh projects/streetlight/studio/swap_sound.sh "Streetlight V2" "Streetlight V3"
set -e
cd "$(dirname "$0")/../../.."
FF=$(.venv/Scripts/python.exe -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
W=public/audio/streetlight.wav; [ "$W" -nt projects/streetlight/sounds.json ] || { echo "the mix is older than sounds.json: run mix.sh"; exit 1; }
O=out/streetlight
"$FF" -v error -y -i "$O/$1 master.mp4" -i $W -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 320k -ac 2 -movflags +faststart "$O/$2 master.mp4"
"$FF" -v error -y -i "$O/$1.mp4" -i $W -map 0:v:0 -map 1:a:0 -c:v copy -tag:v hvc1 -c:a aac -b:a 224k -ac 2 -movflags +faststart "$O/$2.mp4"
for k in "" " master"; do
  a=$("$FF" -v error -i "$O/$1$k.mp4" -map 0:v -c copy -f md5 -); b=$("$FF" -v error -i "$O/$2$k.mp4" -map 0:v -c copy -f md5 -)
  [ "$a" = "$b" ] && echo "$2$k: picture identical to $1" || { echo "$2$k: PICTURE DIFFERS"; exit 1; }
done
"$FF" -hide_banner -i "$O/$2.mp4" -af volumedetect -vn -f null - 2>&1 | grep -E "Duration|Stream.*(Video|Audio).*(hevc|aac)|max_volume" | sed 's/.*\] //'
ls -l "$O/$2.mp4" | awk '{printf "%.1f MB\n", $5 / 1048576}'
