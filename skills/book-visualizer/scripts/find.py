"""python3 -I find.py TXTDIR 词1 词2 ...  ->  where each word appears, with context. For checking facts and finding examples."""
import re, sys
from pathlib import Path
for k in sys.argv[2:]:
    n = 0; print("==", k)
    for f in sorted(Path(sys.argv[1]).glob("*.txt")):
        t = f.read_text("utf-8", "replace")
        for m in re.finditer(k, t):
            n += 1
            if n <= 6: print(f"  {f.stem}", t[max(0, m.start() - 80):m.end() + 120].replace("\n", " "))
    if n > 6: print("  … 共", n, "处")
    if not n: print("  没有")
