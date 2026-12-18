#!/bin/bash
# Link every skill into ~/.claude/skills (Claude Code) so it loads in every session. Existing names are left alone.
set -e
SRC="$(cd "$(dirname "$0")" && pwd)/skills"; DST="$HOME/.claude/skills"; mkdir -p "$DST"
for d in "$SRC"/*/; do n=$(basename "$d")
  if [ -e "$DST/$n" ] && [ ! -L "$DST/$n" ]; then echo "skip $n (a real folder already exists)"; continue; fi
  ln -sfn "$d" "$DST/$n" && echo "linked $n"
done
