#!/usr/bin/env python3
"""build.py content.py [--out DIR]   ->  DIR/<slug>.html, DIR/<slug>-poster.svg, DIR/<slug>-svg/NN-name.svg"""
import argparse, runpy, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import book, page, poster
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("content"); ap.add_argument("--out"); a = ap.parse_args(); src = Path(a.content).resolve(); out = Path(a.out).resolve() if a.out else src.parent; out.mkdir(parents=True, exist_ok=True)
    runpy.run_path(str(src)); I, bad = book.check()
    if bad: print("内容要先改：\n  " + "\n  ".join(bad)); sys.exit(1)
    slug = book.B.meta.get("slug", src.stem.replace("_", "-")); d = out / f"{slug}-svg"; d.mkdir(exist_ok=True); made = set()
    for s in book.B.sections:
        for i in ([s.lead] if s.lead else []) + s.cards: f = f"{i.num:0>2}-{i.slug}.svg"; (d / f).write_text(book.draw(i).out(i.title, book.THEME[s.theme]) + "\n"); made.add(f)
    old = sorted({p.name for p in d.glob("*.svg")} - made)
    if old: print("  旧文件，没有动：", " ".join(old))
    page.build(out / f"{slug}.html")
    if any(s.lead for s in book.B.sections): poster.build(out / f"{slug}-poster.svg")
if __name__ == "__main__": main()
