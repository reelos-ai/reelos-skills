"""Line-mesh kit. A small picture is 360 x 240, a lead 360 x ~245 or 720 x ~290. Orange sphere = you / the point to watch; concentric rings = the goal; blue lines = the forces around it; grey = what does not work."""
import html, math, random, re
W, H = 360, 240
PAPER = dict(ln="#1440d8", l2="#6f8bea", gy="#9aa3b6", ink="#101b30", mut="#5b667e", org="#f4511e", bg="#f8f8f3")
PANEL = dict(ln="#dfe7ff", l2="#a9bdff", gy="#7f98f0", ink="#ffffff", mut="#dbe4ff", org="#ff8a57", bg="#123cca")
NAVY = dict(ln="#a9bdff", l2="#6f86d6", gy="#6b7a99", ink="#ffffff", mut="#b9c3d6", org="#ff8a57", bg="#101d31")
FONT = "'MP Sans','Noto Sans SC','PingFang SC','Microsoft YaHei',sans-serif"; NUM = "'MP Num',Inter,'Helvetica Neue',Arial,sans-serif"
CSS = ".pic g,.pic path,.pic circle,.pic ellipse{fill:none;stroke-linecap:round;stroke-linejoin:round}" + "".join(f".pic .{k}{{stroke:var(--{k})}}.pic .f-{k}{{fill:var(--{k})}}" for k in PAPER) + \
      "".join(f".pic .t{i}{{stroke-width:calc({w}px*var(--k,1))}}" for i, w in ((1, .7), (2, .95), (3, 1.6), (4, 2.4), (5, 4))) + f".pic .ball{{fill:url(#ball)}}.pic text{{font:700 calc(21px*var(--tk,1)) {FONT};stroke:none}}.pic .sm{{font-size:calc(16px*var(--ts,1))}}.pic .num{{font:700 42px {NUM};letter-spacing:-1px}}.pic .halo{{stroke:var(--bg);stroke-width:8px;paint-order:stroke;stroke-linejoin:round}}"
DEFS = '<radialGradient id="ball" cx=".36" cy=".30" r=".78"><stop offset="0" stop-color="#ffa878"/><stop offset=".42" stop-color="#fb5a24"/><stop offset="1" stop-color="#d92803"/></radialGradient><linearGradient id="rod" x2="0" y2="1"><stop offset="0" stop-color="#e8481a"/><stop offset=".35" stop-color="#ff9468"/><stop offset="1" stop-color="#dc3a0c"/></linearGradient>'
lerp = lambda a, b, u: a + (b - a) * u
def sm(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def num(v): s = f"{v:.1f}"; s = s[:-2] if s.endswith(".0") else s; return "0" if s == "-0" else s
def rel(P):
    out = ""
    for v in P: s = num(v); out += s if not out or s[0] == "-" else " " + s
    return out
def smooth(P):
    """Catmull-Rom through the points, written with relative cubics to stay small."""
    X, Y = round(P[0][0], 1), round(P[0][1], 1); d = f"M{num(X)} {num(Y)}c"; seg = []
    for i in range(len(P) - 1):
        a, b, c, e = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]; nx, ny = round(c[0], 1), round(c[1], 1)
        seg.append(rel((b[0] + (c[0] - a[0]) / 6 - X, b[1] + (c[1] - a[1]) / 6 - Y, c[0] - (e[0] - b[0]) / 6 - X, c[1] - (e[1] - b[1]) / 6 - Y, nx - X, ny - Y))); X, Y = nx, ny
    return d + "".join(s if i == 0 or s[0] == "-" else " " + s for i, s in enumerate(seg))
def straight(P): return "M" + "L".join(f"{num(x)} {num(y)}" for x, y in P)
def S(a, b, x0, x1, n=10): return [(lerp(x0, x1, i / n), lerp(a, b, sm(i / n))) for i in range(n + 1)]
def quad(p, c, q, n=10): return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * c[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * c[1] + t * t * q[1]) for t in (i / n for i in range(n + 1))]

class Pic:
    def __init__(s, lead=False, w=W, h=H): s.o, s.lead, s.w, s.h = [], lead, w, h
    def add(s, x): s.o.append(x)
    def lines(s, L, c="ln", t=2, op=.8, dash=None, poly=False, close=False, fill=None):
        f = straight if poly else smooth; s.add(f'<g class="{c} t{t}"' + (f' stroke-opacity="{op}"' if op != 1 else "") + (f' stroke-dasharray="{dash}"' if dash else "") + ">" + "".join(f'<path d="{f(P)}{"z" if close else ""}"' + (f' class="f-{fill}"' if fill else "") + "/>" for P in L if len(P) > 1) + "</g>")
    def line(s, *P, c="ln", t=2, op=1, dash=None): s.lines([list(P)], c, t, op, dash, poly=True)
    def ells(s, E, c="ln", t=2, op=.8, dash=None): s.add(f'<g class="{c} t{t}" stroke-opacity="{op}"' + (f' stroke-dasharray="{dash}"' if dash else "") + ">" + "".join(f'<ellipse cx="{num(x)}" cy="{num(y)}" rx="{num(a)}" ry="{num(b)}"/>' if a != b else f'<circle cx="{num(x)}" cy="{num(y)}" r="{num(a)}"/>' for x, y, a, b in E) + "</g>")
    def dots(s, D, c="ln", op=1): s.add(f'<g fill-opacity="{op}">' + "".join(f'<circle class="f-{c}" cx="{num(x)}" cy="{num(y)}" r="{num(r)}"/>' for x, y, r in D) + "</g>")
    def holes(s, D, c="ln", r=2.8, t=2): s.add(f'<g class="{c} t{t}">' + "".join(f'<circle class="f-bg" cx="{num(x)}" cy="{num(y)}" r="{r}"/>' for x, y in D) + "</g>")
    def ball(s, x, y, r=13, halo=True):
        if halo: s.add(f'<circle class="org t2" cx="{num(x)}" cy="{num(y)}" r="{num(r + 6.5)}"/>')
        s.add(f'<circle class="f-bg" cx="{num(x)}" cy="{num(y)}" r="{num(r + 2.4)}"/><circle class="ball" cx="{num(x)}" cy="{num(y)}" r="{num(r)}"/>')
    def goal(s, x, y, r=34, n=5, c="ln", t=2): s.ells([(x, y, r * (i + 1) / n, r * (i + 1) / n) for i in range(n)], c, t, .9); s.dots([(x, y, 2.4)], c)
    def chev(s, x, y, a=0, n=3, k=5, c="org", t=3): s.add(f'<g class="{c} t{t}" transform="translate({num(x)} {num(y)}) rotate({num(a)})">' + "".join(f'<path d="M{i * 8 - k} {-k}L{i * 8} 0L{i * 8 - k} {k}"/>' for i in range(n)) + "</g>")
    def head(s, x, y, a, c="org", k=10): s.add(f'<path class="f-{c}" d="M0 0L{-k} {num(-k * .45)}L{-k} {num(k * .45)}z" transform="translate({num(x)} {num(y)}) rotate({num(a)})"/>')
    def arrow(s, P, c="org", t=3, dash=None, k=10):
        (a, b), (x, y) = P[-2], P[-1]; g = math.atan2(y - b, x - a); Q = P[:-1] + [(x - k * .7 * math.cos(g), y - k * .7 * math.sin(g))]; s.lines([Q], c, t, 1, dash, poly=len(P) < 3); s.head(x, y, math.degrees(g), c, k)
    def plus(s, *P, c="ln", k=4): s.add(f'<g class="{c} t2">' + "".join(f'<path d="M{num(x - k)} {num(y)}h{2 * k}M{num(x)} {num(y - k)}v{2 * k}"/>' for x, y in P) + "</g>")
    def text(s, x, y, v, c="ink", a="middle", cls="", halo=False): s.add(f'<text x="{num(x)}" y="{num(y)}" text-anchor="{a}" class="f-{c} {cls}{" sm" if s.lead and not cls else ""}{" halo" if halo else ""}">{html.escape(str(v), False)}</text>')
    # ---- forms
    def globe(s, x, y, r, n=9, m=7, tilt=.35, c="ln", t=1, op=.75, dash=None, rot=0):
        ct, st = math.cos(tilt), math.sin(tilt); pj = lambda f, l: (x + r * math.cos(f) * math.sin(l), y + r * (math.sin(f) * ct - math.cos(f) * math.cos(l) * st)); L = []
        for i in range(n): a = math.pi * i / n + rot; L.append([pj(b, a) for b in (2 * math.pi * k / 18 for k in range(19))])
        for i in range(1, m + 1): f = math.pi * i / (m + 1) - math.pi / 2; L.append([pj(f, 2 * math.pi * k / 18) for k in range(19)])
        s.lines(L, c, t, op, dash); s.ells([(x, y, r, r)], c, 2, 1, dash)
    def horn(s, xa, xb, y, rf, n=16, m=14, c="ln", t=1, op=.8, sq=.2, rim=True, N=14):
        s.lines([[(lerp(xa, xb, j / N), y + rf(j / N) * math.sin(a)) for j in range(N + 1)] for a in (math.pi * i / n - math.pi / 2 for i in range(n + 1))], c, t, op)
        s.ells([(lerp(xa, xb, i / m), y, rf(i / m) * sq, rf(i / m)) for i in range(m + 1)], c, t, .5)
        if rim: u = 0 if rf(0) > rf(1) else 1; s.ells([(lerp(xa, xb, u), y, rf(u) * sq, rf(u))], c, 3, 1)
    def vase(s, x, ya, yb, rf, n=16, m=12, c="ln", t=1, op=.8, sq=.2, N=14):
        s.lines([[(x + rf(j / N) * math.sin(a), lerp(ya, yb, j / N)) for j in range(N + 1)] for a in (math.pi * i / n - math.pi / 2 for i in range(n + 1))], c, t, op); s.ells([(x, lerp(ya, yb, i / m), rf(i / m), rf(i / m) * sq) for i in range(m + 1)], c, t, .5)
    def rose(s, x, y, off, r, n=24, c="ln", t=1, op=.85): s.ells([(x + off * math.cos(2 * math.pi * i / n), y + off * math.sin(2 * math.pi * i / n), r, r) for i in range(n)], c, t, op)
    def ribbon(s, xa, xb, y, amp, n=5, J=8, c="ln", t=1, op=.8, N=60): s.lines([[(lerp(xa, xb, i / N), y + amp(i / N) * abs(math.sin(math.pi * n * i / N)) ** .85 * j / J) for i in range(N + 1)] for j in range(-J, J + 1)], c, t, op)
    def grid(s, f, x, wb, wf, yb, yf, nx=20, ny=12, c="ln", t=1, op=.75):
        P = lambda u, v: (x + (u - .5) * lerp(wb, wf, v), lerp(yb, yf, v) - f(u, v)); s.lines([[P(i / 26, j / ny) for i in range(27)] for j in range(ny + 1)] + [[P(i / nx, j / 16) for j in range(17)] for i in range(nx + 1)], c, t, op); return P
    def well(s, x, y, RO, RI, tilt, dep, N=36, M=14, tw=1.1, rings=16, c="ln", op=.6, path=True):
        D = lambda r: dep * ((1 / r - 1 / RO) / (1 / RI - 1 / RO)) ** .8; rs = [RO * (RI / RO) ** (i / 200) for i in range(201)]; arc = [0]
        for a, b in zip(rs, rs[1:]): arc.append(arc[-1] + math.hypot(a - b, D(b) - D(a)))
        R = lambda u: rs[next((k for k, v in enumerate(arc) if v >= u * arc[-1] - 1e-9), 200)]; pt = lambda r, a: (x + r * math.cos(a), y + r * math.sin(a) * tilt + D(r))
        s.lines([[pt(R(i / M), 2 * math.pi * k / N + q * tw * (i / M) ** 1.25) for i in range(M + 1)] for q in (1, -1) for k in range(N)], c, 1, op); s.ells([(x, y + D(R(i / rings)), R(i / rings), R(i / rings) * tilt) for i in range(1, rings + 1)], c, 1, .5); s.ells([(x, y, RO, RO * tilt)], c, 3, 1)
        if path: s.lines([[pt(R(i / 14), a) for i in range(15)] for a in (math.pi, 0)], "org", 3, 1)
        return lambda u, a: pt(R(u), a)
    def slab(s, x, y, a, b, c="ln", t=1, op=.85, hatch=0, dash=None, fill="bg"):
        s.lines([[(x - a, y), (x, y - b), (x + a, y), (x, y + b)]], c, 2, op, dash, True, True, fill)
        if hatch: s.lines([[(x - a * (1 - k / hatch), y + b * k / hatch), (x + a * k / hatch, y - b * (1 - k / hatch))] for k in range(1, hatch)], c, t, op, None, True)
    def coins(s, x, y, n, a=22, b=7, step=7, c="ln", t=2): s.add(f'<g class="{c} t{t}">' + "".join(f'<ellipse class="f-bg" cx="{x}" cy="{num(y - i * step)}" rx="{a}" ry="{b}"/>' for i in range(n)) + "</g>")
    def vlines(s, xs, y0, y1, cut=None, c="ln", t=1, op=.85):
        L = []
        for x in xs:
            if cut and abs(x - cut[0]) < cut[2]: q = math.sqrt(cut[2] ** 2 - (x - cut[0]) ** 2); L += [[(x, y0), (x, max(y0, cut[1] - q))], [(x, min(y1, cut[1] + q)), (x, y1)]]
            else: L.append([(x, y0), (x, y1)])
        s.lines([P for P in L if abs(P[0][1] - P[1][1]) > .5], c, t, op, None, True)
    def ground(s, y, a=14, b=346, c="gy"): s.line((a, y), (b, y), c=c)
    def out(s, title, theme=None):
        """theme=None: markup for a web page, colours come from CSS variables. theme=PAPER...: a file that stands alone, plain colours, opens in Figma or Illustrator too."""
        inner = "".join(s.o); head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" class="pic" role="img" aria-label="{html.escape(title)}">'
        if theme is None: return head + inner + "</svg>"
        return head.replace(' class="pic"', "") + f'<defs>{DEFS}</defs><rect width="{s.w}" height="{s.h}" fill="{theme["bg"]}"/>' + s.raw(theme) + "</svg>"
    def raw(s, theme, k=1, ts=1, tk=1):
        """The drawing with classes turned into plain attributes. k scales strokes, ts lead labels, tk small-picture labels."""
        W_ = dict(t1=.7, t2=.95, t3=1.6, t4=2.4, t5=4)
        def tag(m):
            name, a, cls, b = m.groups(); at = []; C = cls.split()
            for c in C:
                if c in theme: at.append(f'stroke="{theme[c]}"')
                elif c[:2] == "f-": at.append(f'fill="{theme[c[2:]]}"')
                elif c in W_: at.append(f'stroke-width="{W_[c] * k:.2f}"')
                elif c == "ball": at.append('fill="url(#ball)"')
            if name == "text":
                size = 42 if "num" in C else 16 * ts if "sm" in C else 21 * tk; at.append(f'font-family="{NUM if "num" in C else FONT}" font-weight="700" font-size="{size:.1f}"' + (' letter-spacing="-1"' if "num" in C else ""))
                if "halo" in C: at.append(f'stroke="{theme["bg"]}" stroke-width="8" stroke-linejoin="round" paint-order="stroke" data-halo="1"')
            return f"<{name}{a} {' '.join(at)}{b}>"
        return '<g fill="none" stroke-linecap="round" stroke-linejoin="round">' + re.sub(r'<(\w+)([^>]*?) class="([^"]*)"([^>]*)>', tag, "".join(s.o)) + "</g>"
