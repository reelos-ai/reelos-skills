#!/bin/bash
# make.sh content.py [outdir] : build the page, the long poster and the single SVGs, then check everything on three screen sizes. About 15 s for 70 pictures.
set -e; export PYTHONDONTWRITEBYTECODE=1; D="$(cd "$(dirname "$0")" && pwd)"; C="$1"; [ -f "$C" ] || { echo "用法：make.sh 内容文件.py [输出目录]"; exit 2; }
O="${2:-$(dirname "$C")}"; mkdir -p "$O"; PY="$(bash "$D/setup.sh")"
"$PY" "$D/build.py" "$C" --out "$O" | tee "$O/.build.log"; [ "${PIPESTATUS[0]}" = 0 ] || exit 1
F=(); while read -r f _; do case "$f" in *.html|*-poster.svg) F+=("$O/$f");; esac; done < "$O/.build.log"; rm -f "$O/.build.log"
node "$D/check.mjs" "${F[@]}" --shots "$O/shots"
