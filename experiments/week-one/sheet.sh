#!/bin/bash
# sheet.sh NAME beat... : contact sheet of 8 moments
n=$1; shift; node render.js $n stills "$@" && cd build/$n && ffmpeg -v error -y $(for i in 0 1 2 3 4 5 6 7; do echo -i s$i.jpg; done) -filter_complex "$(for i in 0 1 2 3 4 5 6 7; do echo -n "[$i]scale=300:-1[a$i];"; done)[a0][a1][a2][a3][a4][a5][a6][a7]hstack=8" sheet.jpg
