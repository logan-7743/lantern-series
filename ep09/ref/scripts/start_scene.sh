#!/bin/bash
# Copy a finished Episode 8 scene's scripts into ep09/sceneN and point every path at it.   usage: start_scene.sh N FROM CAP     e.g. start_scene.sh 4 6 2.15
# No script holds an absolute path: Python files find the project from their own place (_R), shell files too ($ROOT). Refuses to run if ep09/sceneN/scripts exists.
# Settings, all optional: LANTERN_ROOT (project), LANTERN_ENV (keys file), LANTERN_TMP (scratch folder; default is the system temp folder + /lantern).
set -e
HERE=$(cd "$(dirname "$0")" && pwd); R=${LANTERN_ROOT:-$(cd "$HERE/../../.." && pwd)}; N=$1; F=$2; CAP=$3
[ -n "$CAP" ] || { echo "usage: start_scene.sh N FROM CAP"; exit 2; }
D=$R/ep09/scene$N; [ -e "$D/scripts" ] && { echo "$D/scripts exists, stopping"; exit 1; }
[ -d "$R/ep08/scene$F/scripts" ] || { echo "no ep08/scene$F"; exit 1; }
mkdir -p "$D"/{scripts,gen/layers,gen/raw,gen/crops,gen/rejected,audio/bili,prompts,qc}
cp "$R"/ep08/scene$F/scripts/*.{py,sh} "$D/scripts/"
cp "$R/ep08/scene$F/scripts/lines.src.json" "$D/scripts/lines.src.example.json"      # format example only: write your own lines.src.json
cp "$HERE"/{tts.mjs,stt.mjs,f0.py} "$D/scripts/"                                       # this episode's voices, tested
mkdir -p "${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}/e9s$N"
"$R/venv/bin/python" "$HERE/repoint.py" "$D/scripts" "$N" "$F" "$CAP"
