#!/bin/bash
# draw.sh key,key   makes the job file and calls the image service, from the project root
source "$(dirname "$0")/env.sh"; cd "$ROOT"; f=$($PY ep09/scene2/scripts/mkjobs2.py "$1") && $PY ep09/scene2/scripts/img.py "$f" $2
