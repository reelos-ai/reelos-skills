"""Contact sheet of single SVGs. sheet.py DIR out.png [8,10,41]   Use it to look at many small pictures at once, or to look up a shape."""
import os, subprocess, sys, tempfile
from pathlib import Path
d, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); F = sorted(d.glob("*.svg"))
if len(sys.argv) > 3: want = {x.lstrip("0") for x in sys.argv[3].split(",")}; F = [f for f in F if f.name.split("-")[0].lstrip("0") in want]
cols = min(len(F), 3 if len(F) <= 9 else 4 if len(F) <= 24 else 8); w = 380 if cols <= 4 else 236; h = round(w * 2 / 3); rows = -(-len(F) // cols); tmp = tempfile.mkdtemp(); page = Path(tmp) / "s.html"
page.write_text(f'<body style="margin:0;background:#c9d0db;display:grid;grid-template-columns:repeat({cols},{w}px);gap:6px;font:700 13px Arial">' + "".join(f'<div style="position:relative;height:{h}px;background:#f8f8f3"><img style="width:100%;height:100%;object-fit:contain" src="{f.as_uri()}"><b style="position:absolute;left:5px;top:4px;background:#ffde59;padding:0 5px">{f.name.split("-")[0].lstrip("0")}</b></div>' for f in F))
chrome = os.environ.get("CHROME") or next(p for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome", "/usr/bin/chromium") if os.path.exists(p))
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--window-size={cols * (w + 6) - 6},{rows * (h + 6) - 6}", f"--user-data-dir={tmp}", f"--screenshot={out}", page.as_uri()], stderr=subprocess.DEVNULL, timeout=90); print(len(F), "pictures ->", out)
