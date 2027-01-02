# source this: PATH for ffmpeg + node, project python, scratch folder
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
export PATH=/opt/homebrew/bin:$HOME/.nvm/versions/node/v24.12.0/bin:$PATH
PY=$ROOT/venv/bin/python
T=$TMPBASE/e9s7
S=$ROOT/ep09/scene7
