#!/bin/bash
# Capture stdin from Claude Code, pass to python3
INPUT=$(cat)
python3 "$(dirname "$0")/statusline.py" <<< "$INPUT"
