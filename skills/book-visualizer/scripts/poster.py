"""Content -> one long SVG (1080 wide): header, hero, one block per section that has a lead drawing, footer. Plain colours and embedded fonts, so it opens anywhere."""
import re
from pathlib import Path
from mesh import DEFS, Pic, PAPER, PANEL, NAVY
from book import B, THEME, draw
from fonts import balance, faces, phrases, width, wrap
W, L, RR = 1080, 62, 1018; HAIR = dict(paper="#cfd3dc", panel="#5f7fe6", navy="#33435f"); BODY = dict(paper="#46516a", panel="#dbe4ff", navy="#c3ccdc"); SAY = dict(paper="#1440d8", panel="#ffffff", navy="#ffffff")
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
def build(out: Path):
    o, T, Y, seen = [], [], 0, dict(serif="", sans=""); m = B.meta
    def t(x, y, s, size=22, fill=PAPER["ink"], wt=400, a="start", fam="s", ls=0):
        seen["serif" if fam == "t" else "sans"] += s; T.append(f'<text x="{x:.1f}" y="{y:.1f}" class="{fam}" font-size="{size}" font-weight="{wt}" fill="{fill}"' + (f' text-anchor="{a}"' if a != "start" else "") + (f' letter-spacing="{ls}"' if ls else "") + f">{esc(s)}</text>")
    def block(x, y, rows, size, lh, **k):
        for i, r in enumerate(rows): t(x, y + i * lh, r, size, **k)
        return y + len(rows) * lh
    line = lambda x, y, x2, y2, c, w=1.3: o.append(f'<path d="M{x:.1f} {y:.1f}L{x2:.1f} {y2:.1f}" stroke="{c}" stroke-width="{w}"/>')
    rect = lambda y, h, c: o.append(f'<rect width="{W}" y="{y:.1f}" height="{h:.1f}" fill="{c}"/>')
    def pic(p, x, y, w, th):
        k = w / p.w; wide = p.w > 400; seen["sans"] += "".join(re.findall(r">([^<>]+)</text>", "".join(p.o)))
        o.append(f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{p.h * k:.1f}" viewBox="0 0 {p.w} {p.h}" overflow="hidden">{p.raw(THEME[th], 1.4 / k if wide else 1.45 / k, 21.5 / 16 / k)}</svg>'); return p.h * k
    def saying(x, y, s, w, th, size=29):
        line(x, y, x + 28, y, THEME[th]["org"], 3); r = phrases(s, size, w); return block(x, y + size + 14, r, size, size * 1.45, fill=SAY[th], wt=700, fam="t") - size * .45
    def extra(it, x, y, w, th):
        c = THEME[th]
        if not it.extra: return y
        k, *v = it.extra
        if k == "formula":
            t(x, y + 26, v[0], 31, c["ln"], 700); x2 = x + width(v[0], 31) + 8
            if width(v[1] + " " + v[2], 24) + x2 - x < w: t(x2, y + 26, v[1] + " " + v[2], 24, c["ink"], 700); return y + 60
            t(x2, y + 26, v[1], 24, c["ink"], 700); t(x, y + 62, v[2], 24, c["ink"], 700); return y + 98
        for i, (a, b) in enumerate(v):
            y += 12; o.append(f'<circle cx="{x + 8}" cy="{y + 15}" r="7" stroke="{c["ink"]}" stroke-width="2.4"/>' if i == 0 else f'<rect x="{x + 1}" y="{y + 8}" width="14" height="14" fill="{c["org"]}"/>'); t(x + 28, y + 22, a, 22, c["ink"] if i == 0 else c["org"], 700); y = block(x + 28, y + 52, wrap(b, 19.5, w - 28), 19.5, 30, fill=BODY[th]) - 8
        return y + 6
    # ---- header
    for i in range(9): u = i / 8; o.append(f'<path d="M{L + u * 40:.1f} 30Q{L + 20 + (u - .5) * 5:.1f} 40 {L + 20 + (u - .5) * 3:.1f} 60" stroke="{PAPER["ln"]}" stroke-width="1.3"/>')
    o.append(f'<circle cx="{L + 20}" cy="60" r="4" fill="{PAPER["org"]}"/>'); t(L + 56, 55, m["name"], 24, wt=700); t(RR, 54, m.get("label", ""), 16, BODY["paper"], 500, "end", "n", 1.9); line(L, 76, RR, 76, PAPER["ink"], 1.7)
    a, b = m["title"]; one = min(86, 86 * 956 / width(a + b, 86, "MP Serif"))
    if one >= 60: seen["serif"] += a + b; T.append(f'<text x="{L - 5}" y="{94 + one:.1f}" class="t" font-size="{one:.1f}" font-weight="700" fill="{PAPER["ink"]}">{esc(a)}<tspan fill="{PAPER["ln"]}">{esc(b)}</tspan></text>'); Y = 94 + one + 53
    else: size = min(86, *(86 * 956 / width(q, 86, "MP Serif") for q in (a, b))); t(L - 5, 94 + size, a, size, wt=700, fam="t"); t(L - 5, 94 + size * 2.2, b, size, PAPER["ln"], 700, fam="t"); Y = 94 + size * 2.2 + 53
    Y = block(L, Y, phrases(m["sub"], 22.5, 956, "MP Sans"), 22.5, 36, fill=BODY["paper"])
    if B.hero:
        h = B.hero; line(L, Y, RR, Y, HAIR["paper"]); t(W / 2, Y + 58, h.title, 33, wt=700, a="middle"); p = Pic(True, h.w, h.h); h.fn(p); top = Y + 74; hh = pic(p, L, top, 956, "paper")
        for q, x in ((h.down, L), (h.up, RR - 268)):
            if q: r = balance(wrap, q[1], 21.5, 268, "MP Sans"); y = top + hh - 118 - 33 * len(r); t(x, y, q[0], 30, wt=700); block(x, y + 38, r, 21.5, 33, fill=BODY["paper"])
        Y = top + hh + 26
    if m.get("callout"): line(L, Y, RR, Y, HAIR["paper"]); c, d = m["callout"]; t(L, Y + 50, c, 23, PAPER["ln"], 700); x = L + width(c, 23) + 26; Y = block(x, Y + 50, wrap(d, 22, RR - x), 22, 34, fill=BODY["paper"]) - 4
    # ---- one block per lead
    n = 0
    for s in B.sections:
        if not s.lead: continue
        it, th = s.lead, s.theme; c = THEME[th]; top = Y; hold = len(o); prev_paper = n == 0 or last == "paper"
        if th == "paper" and prev_paper: line(L, Y, RR, Y, PAPER["ink"], 1.7)
        y = Y + 64; x = L
        if s.no: t(L, y, s.no, 36, c["ln"], 700, fam="n"); x = L + width(s.no, 36, "MP Num") + 14; line(x, y - 29, x, y + 3, c["ln"], 1.5); x += 15
        t(x, y - 1, s.name, 33, c["ink"], 700); y = block(L, y + 42, wrap(s.line, 21.5, 956), 21.5, 33, fill=c["mut"]) + 6; p = draw(it)
        if it.w > 400:
            y += pic(p, L, y, 956, th) + 14; line(L, y, RR, y, HAIR[th]); y0 = y + 48; t(L, y0 - 2, str(it.num), 17, c["ln"], 500, fam="n"); r = phrases(it.brk, 28, 520); yl = block(L, y0 + 34, r, 28, 40, fill=c["ink"], wt=700); f = it.extra and it.extra[0] == "formula"; yl = extra(it, L, yl - 14, 540, th) if f else yl; yl = block(L, yl + 6, wrap(it.text, 21.5, 560), 21.5, 34, fill=BODY[th]); yl = extra(it, L, yl - 16, 540, th) if it.extra and not f else yl; yr = saying(L + 620, y0 + 10, it.say, 336, th, 30); Y = max(yl, yr) + 18
        else:
            aw, tw = 530, 380; ax, tx = (L + 426, L) if n % 2 else (L - 6, L + 576); mark = len(T), len(o); ah = it.h * aw / it.w
            def text(y): t(tx, y + 14, str(it.num), 17, c["ln"], 500, fam="n"); y = block(tx, y + 56, phrases(it.brk, 30, tw), 30, 42, fill=c["ink"], wt=700); f = it.extra and it.extra[0] == "formula"; y = extra(it, tx, y - 14, tw, th) if f else y - 6; y = block(tx, y + 8, wrap(it.text, 21, tw), 21, 34, fill=BODY[th]); y = extra(it, tx, y - 16, tw, th) + 12 if it.extra and not f else y; return saying(tx, y + 6, it.say, tw, th)
            hgt = text(0); del T[mark[0]:], o[mark[1]:]; box = max(hgt, ah); pic(p, ax, y + (box - ah) / 2, aw, th); text(y + (box - hgt) / 2); Y = y + box + 34
        pins = [q for q in s.cards if q.pin][:3]
        if pins:
            line(L, Y, RR, Y, HAIR[th]); w = 956 / len(pins); end = 0
            for i, q in enumerate(pins):
                x = L + w * i + (24 if i else 0)
                e = block(x, Y + 50, phrases(q.brk, 23, w - 44), 23, 33, fill=c["ink"], wt=700); end = max(end, block(x, e + 2, phrases(q.say, 21, w - 44), 21, 32, fill=SAY[th], wt=700, fam="t"))
            [line(L + w * i, Y + 28, L + w * i, end - 14, HAIR[th]) for i in range(1, len(pins))]; Y = end + 14
        if th != "paper": o.insert(hold, f'<rect width="{W}" y="{top:.1f}" height="{Y - top + 10:.1f}" fill="{c["bg"]}"/>'); Y += 10
        last = th; n += 1
    # ---- footer
    asks, avoid = m.get("ask") or [], m.get("avoid"); z = B.sections[-1]; out_of = [s.name for s in B.sections if not s.lead]
    if not avoid and z.cards and not z.lead: avoid = (z.name, [q.title for q in z.cards][:4]); out_of.remove(z.name)
    if out_of and not m.get("avoid"): print("  长图没有收这几组（没有大图）：", "、".join(out_of))
    Z = Y + (24 if last == "paper" else 0); hold = len(o); c = NAVY; y = Z + 62; cols = ([(L, m.get("ask_title", "下次动手前，问自己"), [q for q, _ in asks])] if asks else []) + ([(572 if asks else L, *avoid)] if avoid else []); end = Z + 20
    for x, h, rs in cols:
        t(x, y, h, 28, "#fff", 700); yy = y + 46
        for r in rs: o.append(f'<path d="M{x + 1} {yy - 14:.1f}l7 7l-7 7" stroke="{c["org"]}" stroke-width="2.2"/>'); yy = block(x + 26, yy, wrap(r, 21.5, 420 if avoid else 900), 21.5, 32, fill="#e3e8f2") + 10
        end = max(end, yy)
    if len(cols) > 1: line(540, Z + 44, 540, end - 24, "#3a4a66", 1.2)
    line(L, end, RR, end, "#3a4a66", 1.2); r = wrap(m.get("source", ""), 18, 640); t(RR, end + 34, m.get("loop", ""), 18, "#a3aec2", a="end"); H = round(block(L, end + 34, r, 18, 27, fill="#a3aec2") + 14); o.insert(hold, f'<rect width="{W}" y="{Z:.1f}" height="{H - Z:.1f}" fill="{NAVY["bg"]}"/>')
    css = faces(seen["serif"], seen["sans"]) + ".t{font-family:'MP Serif','Noto Serif SC','Songti SC',serif}.s{font-family:'MP Sans','Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif}.n{font-family:'MP Num',Inter,'Helvetica Neue',Arial,sans-serif}"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ti de">
<title id="ti">{esc(a + b)}</title><desc id="de">{esc(m["sub"])}</desc><style>{css}</style><defs>{DEFS}</defs><rect width="{W}" height="{H}" fill="{PAPER["bg"]}"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
""" + "\n".join(o) + "\n</g>\n" + "\n".join(T) + "\n</svg>\n"
    out.write_text(svg); print(out.name, W, "x", H, len(svg) // 1024, "KB,", n, "张大图")
