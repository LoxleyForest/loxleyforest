#!/bin/sh
# A private preview copy of this worktree, built with a preview flag, outside the repo (never committed, never served).
#   sh scripts/site/preview_copy.sh <dir> LF_PREVIEW_LADDER=1
# Everything is copied but .git, the pictures and node_modules, which are linked. Prints the copy's path.
set -e
HERE=$(cd "$(dirname "$0")/../.." && pwd)
OUT=$1; shift
rm -rf "$OUT"; mkdir -p "$OUT"
(cd "$HERE" && tar cf - --exclude=./.git --exclude=./images --exclude=node_modules --exclude=./tmp --exclude=./_site .) | (cd "$OUT" && tar xf -)
ln -s "$HERE/images" "$OUT/images"
# The builder reads the review list from ../loxley-rescue: the copy needs that link beside it.
[ -e "$(dirname "$OUT")/loxley-rescue" ] || ln -s "$(dirname "$HERE")/loxley-rescue" "$(dirname "$OUT")/loxley-rescue"
[ -d "$HERE/scripts/logo/node_modules" ] && ln -s "$HERE/scripts/logo/node_modules" "$OUT/scripts/logo/node_modules"
[ -d "$HOME/work/loxleyforest/scripts/logo/node_modules" ] && [ ! -e "$OUT/scripts/logo/node_modules" ] && ln -s "$HOME/work/loxleyforest/scripts/logo/node_modules" "$OUT/scripts/logo/node_modules"
(cd "$OUT" && env "$@" python3 scripts/site/build_v2.py >"$OUT/build.log" 2>&1) || { tail -5 "$OUT/build.log"; exit 1; }
echo "$OUT"
