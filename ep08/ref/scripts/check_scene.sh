#!/bin/bash
# skills/anime-scene/scripts/check_background.py needs a "scenes" list, which a single scene's subs file does not have (it stops with KeyError). This adds one.
# usage: check_scene.sh ep08/sceneN/sceneN.mp4 ep08/sceneN/sceneN.subs.json     exit code 1 = flagged
export PATH=/opt/homebrew/bin:$PATH; R=${LANTERN_ROOT:-$(cd "$(dirname "$0")/../../.." && pwd)}; T=$(mktemp -d)
"$R/venv/bin/python" -c "import json,sys; d=json.load(open(sys.argv[1])); d.setdefault('scenes',[{'start':0}]); json.dump(d,open(sys.argv[2],'w'))" "$2" "$T/s.json"
"$R/venv/bin/python" "$R/skills/anime-scene/scripts/check_background.py" "$1" "$T/s.json"; c=$?; rm -r "$T"; exit $c
