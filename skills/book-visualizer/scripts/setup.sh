#!/bin/bash
# Prints the Python to use; makes its small private environment on the first run (fonttools + brotli, about 10 s, needs the network once).
V="$HOME/.cache/book-visualizer/venv"
[ -x "$V/bin/python" ] && "$V/bin/python" -c "import fontTools, brotli" 2>/dev/null || { python3 -m venv "$V" && "$V/bin/pip" -q install fonttools brotli >&2; } || { echo "环境没有装好" >&2; exit 1; }
echo "$V/bin/python"
