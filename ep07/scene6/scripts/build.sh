#!/bin/bash
cd "$(dirname "$0")"; cat render_head.py > render.py; echo >> render.py; cat shots_part.py >> render.py
