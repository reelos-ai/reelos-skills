"""Embed only the characters used (cached), and measure text for the poster's line breaks. Fonts: assets/fonts, SIL OFL."""
import base64, hashlib, io, re
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
F = Path(__file__).resolve().parent.parent / "assets/fonts"; C = Path.home() / ".cache/book-visualizer/fonts"
FAM = {"MP Serif": ("serif-700.ttf", "700"), "MP Sans": ("sans-400-700.ttf", "400 700"), "MP Num": ("num-400-700.ttf", "400 700")}
def _one(job):
    fam, chars = job; file, wght = FAM[fam]; C.mkdir(parents=True, exist_ok=True); key = C / (hashlib.sha1(("2" + file + chars).encode()).hexdigest()[:16] + ".woff2")
    if not key.exists():
        opt = subset.Options(); opt.layout_features = ["kern", "halt", "chws"]; opt.notdef_outline = True; opt.name_IDs = [0, 1, 2, 13, 14]; opt.flavor = "woff2"
        f = subset.load_font(str(F / file), opt); s = subset.Subsetter(opt); s.populate(text=chars); s.subset(f); b = io.BytesIO(); f.flavor = "woff2"; f.save(b); key.write_bytes(b.getvalue())
    data = base64.b64encode(key.read_bytes()).decode()
    return f"@font-face{{font-family:'{fam}';font-weight:{wght};src:url(data:font/woff2;base64,{data}) format('woff2')}}", len(data) // 1024
def faces(serif, sans):
    """serif / sans: every string shown in that family. Latin and digits of the sans text also go into the number font."""
    u = lambda t: "".join(sorted(set(t) - set("\n\t"))); sans = u(sans); jobs = [("MP Serif", u(serif)), ("MP Sans", sans), ("MP Num", u("".join(c for c in sans if ord(c) < 0x250) + "0123456789→"))]
    lost = sorted({c for fam, t in jobs[:2] for c in t if ord(c) not in _metrics(fam)[1]})
    if lost: print("  不在内嵌字体里，会用系统字体显示：", "".join(lost))
    with ProcessPoolExecutor(3) as ex: got = list(ex.map(_one, jobs))
    print("  fonts", sum(g[1] for g in got), "KB"); return "".join(g[0] for g in got)
@lru_cache(None)
def _metrics(fam): f = TTFont(F / FAM[fam][0], lazy=True); return f["head"].unitsPerEm, f.getBestCmap(), f["hmtx"].metrics
def width(t, size, fam="MP Sans"): em, cm, hm = _metrics(fam); return sum(hm[cm[ord(c)]][0] / em if ord(c) in cm else 1 for c in t) * size * (1.03 if fam == "MP Sans" else 1)
NO_START, NO_END = "，。、；：？！）》」』”’…%％·", "（《「『“‘"
def wrap(t, size, w, fam="MP Sans"):
    """Greedy line breaks: Latin words and numbers stay whole, no punctuation at the start of a line, no single character left over."""
    out, cur = [], ""
    for k in re.findall(r"[A-Za-z0-9.$%\-/]+ ?|\s|.", t):
        if cur and width((cur + k).rstrip(), size, fam) > w and k not in NO_START:
            keep = ""
            while cur and cur[-1] in NO_END: keep, cur = cur[-1] + keep, cur[:-1]
            out.append(cur.rstrip()); cur = keep + k.lstrip()
        else: cur += k
    if cur.strip(): out.append(cur.rstrip())
    if len(out) > 1 and len(out[-1]) <= 2 and len(out[-2]) > 4: out[-1], out[-2] = out[-2][-2:] + out[-1], out[-2][:-2]
    return out
def balance(f, t, size, w, fam):
    """Same number of lines, but as even as possible."""
    best = f(t, size, w, fam); n = len(best)
    while n > 1 and w > size * 4 and len(r := f(t, size, w := w - size / 2, fam)) == n:
        if max(width(x, size, fam) for x in r) < max(width(x, size, fam) for x in best): best = r
    return best
def phrases(t, size, w, fam="MP Serif"): return balance(_phrases, t, size, w, fam)
def _phrases(t, size, w, fam):
    """Titles and one-liners: break only after punctuation while they fit, else wrap normally."""
    t = t.replace("|", "\u200b"); parts = [p for p in re.findall(r"[^，。；：、\u200b]+[，。；：、\u200b]?", t)]; out, cur = [], ""
    for p in parts:
        q = p.replace("\u200b", "")
        if cur and width(cur + q, size, fam) > w: out.append(cur); cur = q
        else: cur += q
    out.append(cur); return [x for l in out for x in (wrap(l, size, w, fam) if width(l, size, fam) > w else [l])]
