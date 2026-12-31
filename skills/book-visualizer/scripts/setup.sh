#!/bin/bash
# Prints the Python to use; makes its small private environment on the first run (about 10 s, needs the network once).
# Versions are fixed on purpose: the newest fonttools that still runs on Python 3.9, and the first brotli without the known decoder bug.
V="$HOME/.cache/book-visualizer/venv"; P="fonttools==4.60.2 brotli==1.2.1"
ok() { "$V/bin/python" -c 'import sys; from importlib.metadata import version as v; import fontTools, brotli; sys.exit(any(v(n) != x for n, x in (a.split("==") for a in sys.argv[1:])))' $P 2>/dev/null; }
ok || { { [ -x "$V/bin/python" ] || python3 -m venv "$V" >&2; } && "$V/bin/pip" -q install $P >&2 && ok; } || { echo "环境没有装好" >&2; exit 1; }
echo "$V/bin/python"
