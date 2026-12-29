#!/bin/bash
# bash stills.sh name id:frac ... -> build/name.jpg
cd "$(dirname "$0")"; n=$1; shift; rm -rf build/st_$n; node render.js --still build/st_$n "$@" || exit 1; cd build/st_$n; python3 /tmp/claude-0/s/375050635866/scratchpad/sheet.py ../$n.jpg $(for x in "$@"; do echo ${x/:/_}.jpg; done)
