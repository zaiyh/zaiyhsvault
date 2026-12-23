#!/bin/bash
# The 9 batch-3 cries, layered from two older monster sounds each (no credits). Usage: bash make_cries_batch3.sh <ffmpeg.exe>
FF="$1"; cd "$(dirname "$0")"
mk(){ # new  soundA pitchA  soundB pitchB
"$FF" -y -v error -i Cry_$2.mp3 -i Cry_$4.mp3 -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=mono,asetrate=44100*$3,aresample=44100[a];[1:a]aresample=44100,aformat=channel_layouts=mono,asetrate=44100*$5,aresample=44100,volume=0.7,adelay=60[b];[a][b]amix=inputs=2:duration=longest:normalize=0,silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:3.2,afade=t=out:st=2.8:d=0.4,loudnorm=I=-20:TP=-1.2:LRA=9,aresample=44100" -ar 44100 -ac 1 -b:a 128k Cry_$1.mp3
}
mk Chompvine Gogtoad 0.75 Fungo 0.85; mk Shockfin Voltjaw 0.7 Hexhound 0.8; mk Scalpede Brainstalker 1.15 Lampgrub 1.3
mk Vialwidow Brainstalker 0.9 Gloop 1.15; mk Shardhulk Stitchy 0.6 Kraklaw 0.7; mk Dreadlure Kraklaw 0.65 Gogtoad 0.6
mk Plaguebeak Mothrax 0.7 Grinbat 0.62; mk Rustreaper Wraplet 0.6 Voltjaw 0.55; mk Cryotitan Hexhound 0.55 Stitchy 0.5
mk Valerie Grinbat 1.25 Mothrax 1.4   # added 2026-12-22: a light bat squeak
mk Yetling Hexhound 1.3 Stitchy 1.2   # added 2026-12-23: a small, high growl
# the scary five, added 2026-12-23: wet gurgle, joint clicks, metal scrape, big cat, breath in a helmet
mk Gutterling Gloop 0.55 Kraklaw 0.6; mk Crickneck Boltmouse 0.55 Coilsnake 0.7; mk Lockergeist Magnetmaw 0.6 Bootcrab 0.55
mk Gravelynx Howlgrim 1.1 Hexhound 0.9; mk Hollowsuit Cogwraith 0.55 Wraplet 0.5; mk Blinkless Voltjaw 0.5 Magnetmaw 0.5   # Blinkless: a lamp buzzing, metal groaning
# same loudness as the others (about -25 dB)
lv(){ "$FF" -y -loglevel error -i Cry_$1.mp3 -af "$2" lv_$1.mp3 && mv lv_$1.mp3 Cry_$1.mp3; }
lv Hollowsuit volume=-5.6dB; lv Lockergeist volume=6dB,alimiter=limit=0.9:level=0
