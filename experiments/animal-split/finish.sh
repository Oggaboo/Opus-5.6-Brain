#!/bin/bash
# finish.sh NAME : render the game half, add the photo half, level the audio to -14 LUFS, join
set -e; cd "$(dirname "$0")"; n=$1; PY=${PY:-python3}; node render.js $n video; $PY animals.py $n video; cd build/$n
I=$(ffmpeg -hide_banner -i audio_raw.wav -af loudnorm=print_format=json -f null - 2>&1 | grep input_i | grep -oE '\-[0-9.]+'); G=$(python3 -c "print(round(-14-($I),2))")
mkdir -p ../../out; ffmpeg -v error -y -i full.mp4 -i audio_raw.wav -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,alimiter=limit=0.84:level=false" -c:a aac -b:a 256k -ar 48000 -movflags +faststart ../../out/$n.mp4; rm -f part*.mp4 full.mp4; echo "$n done"
