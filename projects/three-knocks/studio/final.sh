#!/usr/bin/env bash
# The final: the approved draft's sound, untouched, under the full-quality picture; then the phone copy from that master. usage (repo root, Git Bash): final.sh
set -e; export PYTHONUTF8=1; P=.venv/Scripts/python.exe; T=out/three-knocks/full; D=renders/three-knocks; N="Family Always Knocks Three Times"
M="$D/$N - FINAL.mp4"; PH="$D/$N - FINAL, phone copy (compressed).mp4"; IF=$($P -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())" | tr '\\' '/' | tr -d '\r')
"$IF" -v error -y -i $T/picture_final.mp4 -i $T/snd.mp4 -map 0:v -map 1:a -c copy -movflags +faststart "$M"
X="-c:v libx265 -preset medium -b:v 1980k -maxrate 5000k -bufsize 8000k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -tag:v hvc1"
"$IF" -v error -y -i "$M" -an $X -x265-params log-level=error:pass=1:stats=$T/x265.log -f null - ; "$IF" -v error -y -i "$M" -i $T/snd.mp4 -map 0:v -map 1:a -c:a copy $X -x265-params log-level=error:pass=2:stats=$T/x265.log -movflags +faststart "$PH"
ls -la "$M" "$PH"
