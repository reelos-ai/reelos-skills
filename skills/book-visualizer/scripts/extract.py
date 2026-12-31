"""python3 -I extract.py book.epub|book.pdf|article.html|notes.md OUTDIR  ->  OUTDIR/001.txt ... in reading order, plus a table of sizes and headings.
Reads the archive in memory: nothing from the file is unpacked or run."""
import html, posixpath, re, subprocess, sys, zipfile
from pathlib import Path
from urllib.parse import unquote
src, out = Path(sys.argv[1]), Path(sys.argv[2])
if out.exists() and any(out.iterdir()): sys.exit(f"{out} 不是空文件夹，换一个新的")
out.mkdir(parents=True, exist_ok=True)
def text(s):
    s = re.sub(r"(?is)<(head|script|style|svg|nav)\b.*?</\1>", "", s); s = re.sub(r"(?i)<h([1-6])[^>]*>", lambda m: "\n" + "#" * int(m[1]) + " ", s); s = re.sub(r'(?i)<img[^>]*?src="([^"]*)"[^>]*>', r"[IMG \1]", s)
    s = re.sub(r"(?i)<br\s*/?>|</(p|h[1-6]|li|blockquote|div|tr)>", "\n", s); return re.sub(r"\n\s*\n+", "\n", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
def epub(p):
    z = zipfile.ZipFile(p); rd = lambda n: z.read(n).decode("utf-8", "replace"); opf = re.search(r'full-path="([^"]+)"', rd("META-INF/container.xml"))[1]; o = rd(opf); base = posixpath.dirname(opf)
    items = {re.search(r'\bid="([^"]+)"', t)[1]: unquote(re.search(r'\bhref="([^"]+)"', t)[1]) for t in re.findall(r"<(?:opf:)?item\s[^>]*>", o)}
    for i in re.findall(r'<(?:opf:)?itemref[^>]*?idref="([^"]+)"', o): yield text(rd(posixpath.normpath(posixpath.join(base, items[i]))))
def pdf(p):
    pages = subprocess.run(["pdftotext", "-enc", "UTF-8", str(p), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace").split("\f"); keep = [f"[第 {i + 1} 页]\n{t.strip()}" for i, t in enumerate(pages) if t.strip()]
    if sum(map(len, keep)) < 40 * len(pages): print("提醒：几乎没有文字，可能是扫描版，要先做文字识别")
    for i in range(0, len(keep), 20): yield "\n\n".join(keep[i:i + 20])
kind = src.suffix.lower(); parts = epub(src) if kind == ".epub" else pdf(src) if kind == ".pdf" else [text(src.read_text("utf-8", "replace")) if kind in (".html", ".htm", ".xhtml") else src.read_text("utf-8", "replace")]
n = total = 0
for t in parts:
    if not t: continue
    n += 1; total += len(t); (out / f"{n:03d}.txt").write_text(t, "utf-8"); heads = re.findall(r"(?m)^#{1,3} (.+)$", t); print(f"{n:03d} {len(t):>7} 字  " + (" / ".join(heads[:6]) or t[:50].replace("\n", " ")))
print("共", n, "份", total, "字")
