#!/bin/bash
# review.sh NAME : 16 evenly spaced frames from the finished file
cd "$(dirname "$0")"; ffmpeg -v error -y -i out/$1.mp4 -vf "fps=16/$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$1.mp4),scale=150:-1,tile=16x1" -frames:v 1 build/$1/review.png
