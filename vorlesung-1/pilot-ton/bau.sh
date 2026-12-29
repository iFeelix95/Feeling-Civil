#!/bin/bash
# bash bau.sh A 1.0  (Variante, Sprechtempo)
set -e; cd "$(dirname "$0")"; k=$1; tp=$2; PY=${PY:-python3}; mkdir -p $k/build/v
# E1 wird 1,5 Halbtöne tiefer gelegt, das Tempo bleibt
tief(){ [ $k = E1 ] && echo "asetrate=22008,aresample=24000,atempo=$(python3 -c "print($1/.917)")" || echo atempo=$1; }
for f in $k/voice/*.wav; do ffmpeg -y -loglevel error -i $f -af "$(tief $tp)" $k/build/v/$(basename $f); done
$PY plan.py $k $tp; $PY musik.py $k $tp; [ "$3" = ton ] && exit 0
(cd $k; node ../../render.js >/dev/null); ffmpeg -y -loglevel error -i $k/build/video.mp4 -i $k/build/mix.wav -vf scale=1280:-2 -c:v libx264 -crf 23 -preset medium -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart pilot-$k.mp4
