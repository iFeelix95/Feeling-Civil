#!/bin/bash
# Stimme (8 % zügiger) -> Zeitplan -> Bild + Ton -> fertiges Video
set -e; cd "$(dirname "$0")"; mkdir -p build/v; PY=${PY:-python3}
for f in voice/*.wav; do ffmpeg -y -loglevel error -i $f -af atempo=1.08 build/v/$(basename $f); done
$PY timeline.py; $PY make_audio.py & A=$!; node render.js; wait $A
ffmpeg -y -loglevel error -i build/video.mp4 -i build/mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart vorlesung-1.mp4
