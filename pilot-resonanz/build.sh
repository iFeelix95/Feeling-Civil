#!/bin/bash
# Stimme (5 % ruhiger) -> Zeitplan -> Bild + Ton -> fertiges Video
set -e; cd "$(dirname "$0")"; mkdir -p build/v; PY=${PY:-python3}
for f in voice/*.wav; do ffmpeg -y -loglevel error -i $f -af atempo=0.95 build/v/$(basename $f); done
$PY timeline.py; $PY make_audio.py & A=$!; node render.js; wait $A
ffmpeg -y -loglevel error -i build/video.mp4 -i build/mix.wav -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart warum-gebaeude-tanzen.mp4
