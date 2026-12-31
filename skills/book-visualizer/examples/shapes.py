"""画法词典：70 种形状的代码。先看 gallery.png 挑形状，再按编号来这里抄画法：grep -n -A 12 '^@shape(34' examples/shapes.py
这里只有画图代码，不是一页的内容；内容文件怎么写，看 agent_ambition.py。导出全部单图：python3 examples/shapes.py 输出文件夹"""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from book import *; from mesh import W, H

SHAPES = {}
def shape(n, w=W, h=H, lead=False, theme="paper"):
    """编号 n 对应 gallery.png；0 是开篇大图的势能井，总览里没有。lead=True 是大图，图里的字号小一档；theme 是配色：paper 纸底、panel 蓝底、navy 深底。"""
    def wrap(fn): p = Pic(lead or w > 400, w, h); fn(p); SHAPES[n] = (p, THEME[theme]); return fn
    return wrap


@shape(0, 720, 372)
def _(g):
    x, y, dep = 360, 82, 238
    g.ells([(x, y, 330, 330 * .225)], "ln", 1, .45, "2 5"); P = g.well(x, y, 318, 18, .225, dep, 52, 22, 1.15, 26, op=.58)
    def at(u, side): a = pi if side < 0 else 0; (p, q), (r, s) = P(u, a), P(u + .02, a); return p, q, math.degrees(math.atan2(s - q, r - p))
    for u in (.24, .74): g.chev(*at(u, -1), 3, 5.5)
    for u in (.30, .80): p, q, a = at(u, 1); g.chev(p, q, a + 180, 3, 5.5)
    g.line((x - 104, y + dep), (x - 34, y + dep), c="ln", t=1, dash="3 5"); g.line((x + 34, y + dep), (x + 104, y + dep), c="ln", t=1, dash="3 5")
    g.ball(x, y + dep, 19); g.text(x - 112, y + dep + 6, "物理定律", "ln", "end"); g.text(x + 112, y + dep + 6, "只有它改不了", "ink", "start")

@shape(1)
def _(g):
    X = 132; g.vase(X, 20, 72, lambda u: 38 * u ** .8, 12, 6, op=.95); g.vase(X, 72, 228, lambda u: (38 + 82 * sin(pi * min(1, u * 1.6) * .5) ** 1.1) * (1 - max(0, u - .28) / .72) ** .85 + .1, 26, 18); g.line((12, 72), (348, 72), c="org", t=3); g.ball(X, 128, 14); g.text(262, 58, "以为的", "mut", "start"); g.text(262, 136, "真正的", "ink", "start")

@shape(2)
def _(g): g.lines([S(112 + 4 * i, 146 + 5.4 * i, 14, 346, 16) for i in range(16)], "l2", 2, .85); g.lines([S(140, 60, 96, 288, 16)], "org", 4, 1); g.goal(306, 58, 40, 6); g.ball(180, S(140, 60, 96, 288, 16)[7][1], 13)

@shape(3)
def _(g):
    L, E = [[] for _ in range(7)], []
    def grow(x, y, a, l, k):
        p, r = x + l * cos(a) * 1.18, y + l * sin(a); L[k].append(quad((x, y), (x + l * .5 * cos(a - .16), y + l * .5 * sin(a - .16)), (p, r), 4))
        if k == 6: E.append((p, r, 1.8)); return
        for s in (-1, 1): grow(p, r, a + s * (.50 - .035 * k), l * .765, k + 1)
    grow(180, 214, -pi / 2, 52, 0)
    for k, q in enumerate(L): g.lines(q, "ln", (4, 3, 3, 2, 2, 1, 1)[k], .95)
    g.dots(E); g.ball(180, 214, 14)

@shape(4, 720, 228, lead=True)
def _(g):
    xa, xb = 176, 676; wave = lambda y, f, J, c, op: g.lines([[(lerp(xa, xb, i / 126), y + f(i / 126) * abs(sin(pi * 7 * i / 126)) ** .8 * (1 if 7 * i // 126 % 2 == 0 else -1) * j / J) for i in range(127)] for j in range(-J, J + 1)], c, 1, op)
    wave(66, lambda u: 50 * math.exp(-3.1 * u), 11, "ln", .85); wave(174, lambda u: 42, 9, "gy", .85); g.ball(xb + 14, 66, 10, False); g.holes([(xb + 14, 174)], "gy", 7)
    g.text(6, 72, "听得进反馈", "ln", "start"); g.text(6, 180, "听不进去", "ink", "start")

@shape(5)
def _(g):
    L = []
    for i in range(34): a = 2 * pi * i / 34; L.append([(180 + (24 + 140 * u) * cos(a + .55 * u ** 1.4) * 1.08, 120 + (24 + 84 * u) * sin(a + .55 * u ** 1.4)) for u in (1 - j / 10 for j in range(11))])
    g.lines(L, "ln", 2, .75)
    for P in L[::2]: (x, y), (p, q) = P[-3], P[-1]; g.head(p, q, math.degrees(math.atan2(q - y, p - x)), "ln", 7)
    g.ball(180, 120, 17, False)

@shape(6)
def _(g):
    Y = [186 - 11 * i for i in range(9)]; g.lines([S(150, y, 58, 176, 10) for y in Y for _ in (0,)] + [S(150, y + 5, 58, 186, 10) for y in Y], "ln", 1, .75)
    for i, y in enumerate(Y): g.slab(250, y, 74, 26, hatch=12 if i == 8 else 0)
    g.slab(250, 68, 74, 26, "gy", dash="3 5", fill=None); g.slab(250, 42, 74, 26, "gy", dash="3 5", fill=None); g.ball(46, 150, 15)

@shape(7)
def _(g):
    f = lambda u, v: -(82 * exp(-((u - .30) ** 2 / .010 + (v - .5) ** 2 / .07)) + 9 * exp(-((u - .76) ** 2 / .006 + (v - .5) ** 2 / .05)))
    P = g.grid(f, 180, 270, 344, 82, 160, 34, 14); x, y = P(.30, .5); g.ball(x, y - 13, 15); x2, y2 = P(.76, .5); g.coins(round(x2), y2 - 3, 4, 17, 5, 6, "gy"); g.text(x, 58, "产品"); g.text(x2, 58, "钱", "mut")

@shape(8, 360, 246, lead=True)
def _(g):
    X, Y, W, H, K = 30, 214, 306, 186, .085; at = lambda a, b: (X + W * a, Y - H * b); L = []
    for i in range(28):
        c = .0075 * 1.19 ** i
        if c < .97: L.append([at(a, c / a) for a in (c * (1 / c) ** (j / 24) for j in range(25))])
    g.lines(L[:10], "ln", 1, .55); g.lines(L[10:20], "ln", 1, .8); g.lines(L[20:], "ln", 2, .9); g.lines([[at(a, K / a) for a in (K * (1 / K) ** (j / 30) for j in range(31))]], "org", 3, 1)
    g.line((X, Y - H - 4), (X, Y), c="ink", t=2); g.line((X, Y), (X + W + 2, Y), c="ink", t=2); g.head(X, Y - H - 10, -90, "ink", 8); g.head(X + W + 8, Y, 0, "ink", 8)
    for a, r in ((.125, 7), (.74, 7)): g.ball(*at(a, K / a), r, False)
    g.ball(*at(.70, .66), 14); g.text(X + W * .125 + 14, Y - H * .68 - 4, "人少，改变大", a="start", halo=True); g.text(X + W * .74, Y - H * .115 - 17, "人多，改善小", halo=True); g.text(X + W * .70, Y - H * .66 - 28, "人多，改变又大", "ln", halo=True)
    g.text(X + 12, 21, "每人得到的改善", "mut", "start"); g.text(X + W + 6, Y + 24, "帮到的人数", "mut", "end")

@shape(9)
def _(g): g.globe(116, 104, 82, 4, 3, c="gy", t=2, op=.8, dash="2 6"); g.globe(284, 142, 44, 14, 12, op=.9); g.ball(284, 142, 14); g.text(116, 222, "虚名", "mut"); g.text(284, 222, "实事")

@shape(10)
def _(g):
    L = [[(24 + 268 * i / 14, 196 - (24 + 6.6 * k) * (i / 14) ** 2.3) for i in range(15)] for k in range(18)]; g.lines(L, "ln", 2, .75); g.line((24, 204), (336, 204), c="gy", dash="4 6"); g.dots([(*P[-1], 2) for P in L[:-1]]); g.ells([(*L[-1][-1], r, r) for r in (27, 36, 46)], "org", 1, .5); g.ball(*L[-1][-1], 13)

@shape(11, theme="panel")
def _(g): f = lambda u: 66 * exp(-6.2 * u) if u < .55 else 66 * exp(-6.2 * .55) + 74 * ((u - .55) / .45) ** 1.5; g.ribbon(14, 346, 124, f, 9, 9, N=110); g.ball(14 + 332 * .555, 124, 12); g.arrow([(198, 32), (198, 90)], t=4)

@shape(12)
def _(g): X, Y = 180, 244; g.ells([(X, Y, r, r) for r in range(12, 108, 5)], "ln", 2, .85); g.ells([(X, Y, 158, 158), (X, Y, 180, 180), (X, Y, 204, 204)], "gy", 2, .9, "2 7"); g.ells([(X, Y, 132, 132)], "org", 3, 1); g.ball(X + 132 * cos(pi / 4), Y - 132 * sin(pi / 4), 12); g.text(X, 118, "刚刚能做", "org", halo=True)

@shape(13)
def _(g): g.vlines([20 + 6.4 * i for i in range(51)], 86, 226, (180, 156, 36)); g.ells([(180, 156, 36, 36)], "org", 2, 1, "3 5"); g.line((180, 66), (180, 112), c="org", t=3, dash="1 7"); g.ball(180, 38, 17); g.chev(180, 80, 90, 2)

@shape(14)
def _(g):
    D = [(94 + 5.6 * math.sqrt(k) * cos(k * 2.39996), 130 + 5.6 * math.sqrt(k) * sin(k * 2.39996), 2.5 - .0045 * k) for k in range(260)]; g.dots([p for p in D if p[0] > 6], "ln", .85)
    g.arrow(quad((172, 72), (214, 52), (262, 78), 12), dash="1 7"); g.ells([(292, 90, r, r) for r in (28, 38, 49, 61)], "ln", 1, .6); g.ball(292, 90, 14)

@shape(15)
def _(g):
    L = []
    for k in range(16): x = 44 + 14 * k; s = 1 if k % 2 else -1; y1 = 120 + s * (3 + 1.7 * (k // 2 + 1)); L.append(S(120 + s * 104, y1, x - 34, x + 62, 10) + [(x + 62 + (306 - x - 62) * j / 6, y1) for j in range(1, 7)] if x + 62 < 300 else S(120 + s * 104, y1, x - 34, 306, 10))
    g.lines(L, "ln", 2, .85); g.dots([(*P[0], 3.2) for P in L]); g.line((14, 120), (300, 120), c="org", t=4); g.ball(318, 120, 17)

@shape(16, theme="panel")
def _(g):
    for i in range(10): g.slab(88, 192 - 9 * i, 66, 21, "gy", hatch=10 if i == 9 else 0, op=.9)
    g.lines([[(262 + k * 6.4 * (i / 12) ** 2.4, 60 + 160 * i / 12) for i in range(13)] for k in range(-10, 11)], "ln", 2, .75); g.ball(262, 46, 16); g.chev(262, 18, -90, 2)

@shape(17)
def _(g):
    N = [(28, 200), (104, 152), (176, 164), (244, 104)]; T = (314, 66); g.line((28, 200), (196, 30), c="gy", t=3, dash="3 7"); g.holes([(196, 30)], "gy", 5, 3)
    for (x, y), a in zip(N, (-.55, -.1, -.55, -.5)): g.lines([[(x, y), (x + 58 * cos(a + b), y + 58 * sin(a + b))] for b in (lerp(-.62, .62, k / 8) for k in range(9))], "l2", 1, .9, None, True)
    g.goal(*T, 32, 5); g.lines([N], "org", 4, 1, None, True); g.arrow([N[3], (290, 80)], t=4, dash="1 7"); g.dots([(x, y, 5) for x, y in N[:3]], "org"); g.ball(*N[3], 12)

@shape(18, 360, 244, lead=True)
def _(g):
    k = 82 / 600; xa, xb, y = 34, 326, 92; half = lambda u: lerp(600, 108, 1 - (1 - u) ** 2.6) * k
    g.horn(xa, xb, y, half, 26, 24, op=.85); h = 80 * k
    g.add(f'<path d="M{xa} {y - h:.1f}H{xb}V{y + h:.1f}H{xa}z" style="fill:url(#rod)"/><ellipse cx="{xb}" cy="{y}" rx="3" ry="{h:.1f}" style="fill:url(#rod)"/><ellipse cx="{xa}" cy="{y}" rx="3" ry="{h:.1f}" style="fill:#ffb893"/>')
    g.line((196, y - h), (196, 42), c="org", t=2); g.holes([(196, y - h)], "org", 3); g.text(204, 40, "材料只要约 80", "org", "start")
    g.text(12, 212, "600", "ink", "start", "num"); g.text(348, 212, "108", "ln", "end", "num"); g.text(12, 235, "2012 年前后", "mut", "start"); g.text(348, 235, "2025 年均价", "mut", "end"); g.text(180, 235, "美元 / 千瓦时", "mut")

@shape(19)
def _(g):
    g.lines([[(22 + 306 * i / 16, 186 - (12 + 9.2 * k) * exp(-3.4 * i / 16)) for i in range(17)] for k in range(17)], "ln", 2, .75); g.line((22, 188), (338, 188), c="org", t=4); g.line((22, 22), (22, 188), c="ln", t=3); g.ball(322, 188, 12); g.text(22, 222, "下限", "org", "start"); g.text(40, 36, "现在", "ink", "start")

@shape(20)
def _(g): g.globe(226, 120, 102, 16, 13); g.ball(226, 120, 15); g.text(14, 62, "成品", "ink", "start"); g.line((62, 55), (146, 55), c="ln", t=2); g.dots([(149, 55, 3)]); g.text(14, 192, "材料", "org", "start"); g.lines([[(62, 185), (150, 185), (212, 134)]], "org", 2, 1, None, True)

@shape(21, 720, 288, lead=True)
def _(g):
    G, M, q, N = (116, 240, 364, 488, 626), 104, random.Random(11), 30; keep = [3, 8, 13, 17, 22, 26]; rest = [i for i in range(N) if i not in keep]; q.shuffle(rest); c1 = set(rest[:11]); E1, E2, B, R = [], [], [], []
    for x in G[:4]: g.line((x, 30), (x, 178), t=1, dash="2 5")
    g.plus(*[(x, y) for x in G[:4] for y in (24, 184)], k=5)
    for i in range(N):
        y0 = lerp(-58, 58, i / (N - 1)); w = [(q.uniform(5, 12), q.uniform(.018, .045), q.uniform(0, 6.3)) for _ in (0, 1)]; k = keep.index(i) if i in keep else None; x1 = G[0] if i in c1 else G[1] if k is None else G[4] - 48; P = []; x = 6
        while True:
            u, v = sm((x - G[1] + 26) / 106), sm((x - G[2] - 20) / 86); y = y0 + sum(a * sin(f * x + p) for a, f, p in w) * (1 - sm((x - G[0]) / 240))
            if k is not None: y = lerp(lerp(y, (k - 2.5) * 16, u), (k - 2.5) * 4, v)
            P.append((x, M + max(-72, min(72, y))))
            if x >= x1: break
            x = min(x1, x + 11)
        (B if k is not None else R).append(P); k is None and (E1 if i in c1 else E2).append(P[-1])
    g.lines(R, "l2", 2, .9); g.lines(B, "ln", 3, 1); g.holes(E1, r=3); g.dots([(x, y, 3.2) for x, y in E2], "org"); g.chev(G[3] + 18, M, 0, 3, 8, t=4); g.rose(G[4], M, 17, 29, 30); g.ball(G[4], M, 8.5, False); g.line((G[4] + 48, M), (706, M), t=3); g.head(714, M, 0, "ln", 11)
    for i, (x, s) in enumerate(zip(G, ("质疑", "删掉", "简化", "加速", "自动化"))): g.text(x, 222, s, "ln" if i < 2 else "org" if i == 3 else "ink")
    g.lines([[(G[0] - 34, 234), (G[0] - 34, 241), (G[1] + 34, 241), (G[1] + 34, 234)]], "ln", 2, 1, poly=True); g.text((G[0] + G[1]) / 2, 272, "先做完这两步", "ln"); g.text(G[3], 272, "第四步才轮到快", "org")

@shape(22)
def _(g):
    P = lambda t, b: (34 + 9.1 * t - b * sin(t), 158 - 2.5 * t - b * cos(t)); g.lines([[P(2 * pi * 5 * i / 110, 21 + 2.2 * k) for i in range(111)] for k in range(9)], "ln", 1, .85); g.ball(320, 52, 13)

@shape(23)
def _(g):
    wave = lambda i: [(10 + 340 * j / 34, 156 + 10.5 * i + 5 * sin(j * .72 + i * .9)) for j in range(35)]; g.lines([wave(i) for i in range(7)], "l2", 2, .9)
    H = [[(180 + (112 - 1.6 * i) * (2 * j / 22 - 1), 118 + 6.1 * i * (1 - abs(2 * j / 22 - 1) ** 2.6)) for j in range(23)] for i in range(11)]; g.lines([H[-1]], "ln", 3, 1, close=True, fill="bg"); g.lines(H, "ln", 2, .85); g.lines([[H[i][j] for i in range(11)] for j in range(2, 21, 2)], "ln", 1, .7); g.lines([wave(i) for i in (2, 3)], "ln", 2, 1)
    g.dots([(x, 104, 10) for x in (110, 142, 218, 250)]); g.ball(180, 98, 15)

@shape(24)
def _(g): g.lines([[(14 + 332 * j / 28, 92 + 10.5 * i + 62 * exp(-((14 + 332 * j / 28 - 180) / 44) ** 2) * exp(-i / 4.6)) for j in range(29)] for i in range(13)], "ln", 2, .85); g.ball(180, 133, 19); g.chev(180, 54, 90, 3, 7)

@shape(25)
def _(g):
    q = rnd(4)
    for i in range(12): a = 17 * (1 - i / 12) ** 1.3; p1, p2, k1, k2 = q.random() * 6, q.random() * 6, .02 + .02 * q.random(), .045 + .02 * q.random(); g.lines([[(14 + 332 * j / 30, 30 + 12 * i + a * (sin(k1 * 332 * j / 30 + p1) + .5 * sin(k2 * 332 * j / 30 + p2))) for j in range(31)]], "gy" if i < 7 else "l2", 2, .9)
    g.lines([[(14, 180 + 7 * i), (346, 180 + 7 * i)] for i in range(7)], "ln", 3, 1, None, True); g.ball(262, 163, 14)

@shape(26)
def _(g): g.rose(114, 148, 28, 38, 30); g.rose(246, 148, 28, 38, 30); g.ball(114, 148, 7, False); g.ball(246, 148, 7, False); g.ells([(180, 40, 24, 24), (180, 40, 10, 10)], "gy", 2, 1, "3 5"); g.arrow([(180, 112), (180, 76)], "gy", 3)

@shape(27)
def _(g):
    g.ells([(40 + 28 * i, 72, 19, 19) for i in range(11)], "gy", 2, 1); g.ells([(40 + 28 * i, 72, 14, 14) for i in range(11)], "gy", 1, .8)
    for i in (3, 7): x = 54 + 28 * i; g.dots([(x, 72, 11)], "bg"); g.lines([[(x - 6, 66), (x + 6, 78)], [(x + 6, 66), (x - 6, 78)]], "org", 4, 1, None, True)
    g.lines([[(22, 170 + 3.2 * i), (322, 170 + 3.2 * i)] for i in range(5)], "ln", 3, 1, None, True); g.dots([(22, 176.4, 8)]); g.ball(328, 176.4, 14)

@shape(28)
def _(g):
    X, Y, R = 176, 108, 70
    def w(x, y): r = math.hypot(x - X, y - Y); return (x, y) if r >= R or r < 1e-6 else (X + (x - X) / r * R * (r / R) ** .52, Y + (y - Y) / r * R * (r / R) ** .52)
    g.lines([[w(14 + 332 * j / 44, y) for j in range(45)] for y in range(18, 226, 15)] + [[w(x, 14 + 212 * j / 32) for j in range(33)] for x in range(20, 350, 15)], "ln", 1, .75); g.lines([[(X + R * .72, Y + R * .72), (296, 226)]], "org", 5, 1, None, True); g.ells([(X, Y, R, R)], "org", 4, 1); g.ball(X, Y, 11, False)

@shape(29)
def _(g):
    q = rnd(8); N = 27; keep = (5, 11, 16, 21); L, E = [], []
    for i in range(N):
        y = 24 + 7.4 * i
        if i not in keep: x = 96 + q.random() * 52; L.append([(14, y), (x, y)]); E.append((x, y))
    g.lines(L, "l2", 2, .9, None, True); g.holes(E, r=2.5); g.lines([S(24 + 7.4 * i, 100 + 11 * k, 110, 236, 10) + [(338, 100 + 11 * k)] for k, i in enumerate(keep)] + [[(14, 24 + 7.4 * i), (110, 24 + 7.4 * i)] for i in keep], "ln", 3, 1); g.arrow(S(212, 146, 172, 268, 12) + [(338, 146)], t=4); g.ball(172, 212, 11)

@shape(30)
def _(g):
    f = lambda x, c, w: 1 / (1 + exp(-(x - c) / w)); g.lines([[(16 + 214 * i / 16, 206 - (48 + 2.4 * k) * f(16 + 214 * i / 16, 78, 19)) for i in range(17)] for k in range(9)], "gy", 2, .9)
    L = [[(116 + 212 * i / 18, 212 - (128 + 3.4 * k) * f(116 + 212 * i / 18, 224, 22)) for i in range(19)] for k in range(15)]; g.lines(L, "ln", 2, .8); g.ball(328, L[-1][-1][1] + 24, 14)

@shape(31)
def _(g):
    X, Y = 236, 120; A = lambda r, q: [(X + r * cos(t), Y + r * sin(t)) for t in (lerp(-pi + q, pi - q, i / 30) for i in range(31))]; g.lines([A(r, min(1.2, 11 / r)) for r in range(22, 112, 9)], "ln", 2, .9); g.arrow([(50, 120), (226, 120)], t=5, k=17); g.dots([(X, Y, 5)], "ink"); g.ball(44, 120, 16)

@shape(32, theme="panel")
def _(g): A = [(236 + 66 * cos(a), 120 + 104 * sin(a)) for a in (lerp(-pi / 2, pi / 2, i / 26) for i in range(27))]; g.lines([[(74, 120), p] for p in A], "ln", 1, .85, None, True); g.lines([A], "ln", 4, 1); g.arrow([(96, 120), (346, 120)], t=4, k=13); g.ball(70, 120, 16); g.chev(36, 120, 180, 2, 6)

@shape(33, theme="panel")
def _(g): g.rose(88, 120, 34, 38, 44); g.ball(88, 120, 10, False); g.chev(76, 32, 0, 3, 8); g.lines([[(176, 113), (194, 113)], [(176, 127), (194, 127)]], "ink", 4, 1, None, True); g.rose(240, 120, 14, 18, 16, "gy", 2, 1); g.rose(312, 120, 14, 18, 16, "gy", 2, 1)

@shape(34)
def _(g): g.horn(24, 336, 120, lambda u: 14 + 84 * abs(2 * u - 1) ** 2.1, 20, 26, rim=False); g.ells([(24, 120, 19.6, 98), (336, 120, 19.6, 98)], "ln", 3, 1); g.ells([(180, 120, 6, 27)], "org", 4, 1); g.ball(180, 120, 9, False); g.arrow([(180, 38), (180, 82)], t=4)

@shape(35)
def _(g):
    E = (318, 286, 330, 300, 148, 322, 292, 312); 
    for i, x in enumerate(E):
        y = 32 + 25 * i; bad = i == 4; g.lines([[(14, y + 3 * k), (min(x, 148), y + 3 * k)] for k in range(5)], "org" if bad else "ln", 2, 1, None, True)
        if not bad: g.lines([[(154, y + 6), (x, y + 6)]], "gy", 2, 1, "2 6", True); g.holes([(x, y + 6)], "gy")
    g.line((148, 18), (148, 226), c="org", t=3, dash="1 6"); g.ball(148, 138, 12)

@shape(36, theme="panel")
def _(g):
    g.ribbon(16, 336, 40, lambda u: 14, 5, 5, "gy", 1, 1); g.dots([(336, 40, 4)], "gy")
    for i in range(5): g.ribbon(16, 80, 96 + 29 * i, lambda u: 13, 1, 6, N=16)
    g.line((86, 78), (86, 228), c="org", t=3); g.dots([(86, 96 + 29 * i, 4) for i in range(5)], "org"); g.lines([[(102, 154), (326, 154)]], "org", 2, 1, "2 6", True); g.head(100, 154, 180); g.head(336, 154, 0); g.line((336, 58), (336, 172), c="gy", dash="2 6"); g.text(219, 140, "省下的时间")

@shape(37)
def _(g):
    X, Y = 180, 134; A = lambda i: math.radians(150 + 240 * i / 60); T = lambda i, a, b: [(X + a * cos(A(i)), Y + a * sin(A(i))), (X + b * cos(A(i)), Y + b * sin(A(i)))]; g.lines([T(i, 78, 108) for i in range(43)], "ln", 4, 1, None, True); g.lines([T(i, 86, 108) for i in range(43, 61)], "gy", 2, 1, None, True); g.ball(X + 93 * cos(A(42)), Y + 93 * sin(A(42)), 12); g.text(X, Y + 16, "7/10", cls="num")

@shape(38)
def _(g):
    Y0 = (50, 122, 194); L = []
    for b in range(3):
        for j in range(-3, 4):
            P = []
            for i in range(41): x = 74 + 244 * i / 40; m = sm((x - 84) / 88); e = 1 - sm((x - 262) / 56); P.append((x, lerp(Y0[b], 120 + 33 * e * sin((x - 74) * .062 + b * 2 * pi / 3), m) + j * 2.8 * lerp(1, .35, 1 - e)))
            L.append(P)
    g.lines(L, "ln", 2, .85); g.ball(326, 120, 14)
    for y, s in zip(Y0, ("设计", "工程", "制造")): g.text(36, y + 8, s)

@shape(39, theme="panel")
def _(g):
    T = lambda x, y, r, l, n: [[(x - l * i / 14, y + r * k / n * (1 - i / 14) ** .8) for i in range(15)] for k in range(-n, n + 1)]
    g.lines(T(272, 74, 12, 74, 4), "gy", 2, 1); g.dots([(272, 74, 12)], "gy"); g.lines(T(244, 160, 19, 226, 10), "ln", 1, .9); g.ball(244, 160, 17); g.chev(284, 160, 0, 3, 8); g.line((336, 30), (336, 212), t=2, dash="2 6")

@shape(40)
def _(g):
    V = [(180, 50), (274, 198), (86, 198)]; q = V; L = []
    for i in range(17): L.append(q); q = [(lerp(q[k][0], q[(k + 1) % 3][0], .085), lerp(q[k][1], q[(k + 1) % 3][1], .085)) for k in range(3)]
    g.lines(L, "ln", 2, .9, None, True, True); g.dots([(*p, 5) for p in V]); g.ball(180, 148.6, 13); g.text(180, 34, "速度"); g.text(40, 206, "质量"); g.text(320, 206, "成本")

@shape(41)
def _(g): g.ground(208); g.lines([[(38 + (30 + 15 * k) * i / 12, 206 - (18 + 10 * k) * 4 * (i / 12) * (1 - i / 12)) for i in range(13)] for k in range(13)], "ln", 2, .7); g.dots([(68 + 15 * k, 207, 2.2) for k in range(13)]); g.arrow(quad((38, 206), (120, 40), (262, 54), 14), t=4, k=12); g.goal(302, 58, 38, 6); g.ball(38, 200, 13)

@shape(42)
def _(g): [g.coins(x, 208, n, 25, 8, 8) for x, n in ((44, 13), (102, 19), (160, 9))]; g.ells([(282, 120, 44, 44)], "org", 4, 1, "2 9"); g.ells([(282, 120, 30, 30), (282, 120, 58, 58)], "org", 1, .7, "2 5"); g.plus((282, 120), c="org", k=8); g.ground(216)

@shape(43)
def _(g):
    for i in range(5): x = 44 + 68 * i; g.lines([[(x, 210), (180 + 66 * cos(a), 80 + 66 * sin(a))] for a in (lerp(0, 2 * pi, k / 14) for k in range(14))], "org" if i == 2 else "l2", 1, .9 if i == 2 else .6, None, True)
    g.dots([(180, 80, 67)], "bg"); g.globe(180, 80, 66, 12, 9); g.dots([(44 + 68 * i, 212, 8) for i in (0, 1, 3, 4)]); g.ball(180, 210, 12)

@shape(44)
def _(g):
    R = 214; A = [lerp(-.46, .46, i / 18) for i in range(19)]; W_ = [(66 + R * cos(a), 120 + R * sin(a)) for a in A]; g.lines([[(66 + 26 * cos(a), 120 + 26 * sin(a)), p] for a, p in zip(A, W_)], "ln", 1, .9, None, True); g.lines([[(66 + r * cos(a), 120 + r * sin(a)) for a in A] for r in range(64, 200, 26)], "l2", 1, .8)
    g.lines([W_], "ink", 5, 1); g.lines([[p, (p[0] + 15, p[1] - 9)] for p in W_], "ink", 1, .7, None, True); g.head(98, 120, 180); g.head(150, 86, 158); g.head(150, 154, 202); g.ball(62, 120, 16)

@shape(45)
def _(g): W_ = [(298 + 32 * cos(a), 116 + 102 * sin(a)) for a in (2 * pi * i / 40 for i in range(40))]; g.lines([[(20, 150), p] for p in W_], "l2", 1, .75, None, True); g.ells([(298, 116, 32 * k / 7, 102 * k / 7) for k in range(1, 8)], "gy", 2, 1); g.dots([(20, 150, 4)], "org"); g.ball(66, 144, 13)

@shape(46)
def _(g): g.lines([S(22 + 8 * i, 78, 14, 288, 14) for i in range(14)], "ln", 2, .8); g.lines([[(14, 150 + 7 * i), (192, 150 + 7 * i)] for i in range(11)], "gy", 2, 1, None, True); g.lines([[(202, 142), (202, 228)], [(214, 142), (214, 228)]], "org", 5, 1, None, True); g.ball(298, 78, 19)

@shape(47)
def _(g):
    q = rnd(9)
    for n, (x, a) in enumerate(((48, .34), (136, .18), (224, .07), (312, 0))):
        w = [(k, q.uniform(.4, 1), q.uniform(0, 6.3)) for k in (2, 3, 4, 5, 7)]; g.lines([[(x + r * (1 + a * sum(h * sin(k * t + p + r * .02) for k, h, p in w) / 2) * cos(t), 112 + r * (1 + a * sum(h * sin(k * t + p + r * .02) for k, h, p in w) / 2) * sin(t)) for t in (2 * pi * i / 30 for i in range(31))] for r in range(9, 39, 5)], ("gy", "gy", "l2", "ln")[n], 2, 1)
    g.ball(312, 112, 7, False); g.arrow([(26, 196), (336, 196)], "org", 3)

@shape(48)
def _(g):
    X, Y, R, r0 = 168, 122, 42, 58; falls, orb = [], []
    for k in range(17):
        s = .34 + .058 * k; x, y, vx, vy, P = 0, -r0, s, 0, [(X, Y - r0)]; dt = 1.2; vx *= 1
        for i in range(1400):
            r = math.hypot(x, y); a = -r0 / r ** 3; vx += a * x * dt / 1; vy += a * y * dt; x += vx * dt; y += vy * dt
            if i % 14 == 13: P.append((X + x, Y + y))
            if math.hypot(x, y) < R: P.append((X + x, Y + y)); break
            if i > 60 and P and vx > 0 and y < 0 and abs(x) < 1.2 * vx: P.append((X, Y - r0)); break
        hit = math.hypot(x, y) < R; (falls if hit else orb).append(P)
    orb = [P for P in orb if max(q[1] for q in P) < 232 and max(abs(q[0] - X) for q in P) < 165]; g.lines(falls, "gy", 2, 1); g.lines(orb[:-1], "ln", 2, .8); g.lines(orb[-1:], "org", 4, 1); g.globe(X, Y, R, 9, 7, op=.85); g.ball(*orb[-1][len(orb[-1]) // 6], 12); g.dots([(X, Y - r0, 3.5)], "ink")

@shape(49, theme="navy")
def _(g): g.horn(58, 190, 120, lambda u: 9 + 93 * u ** 1.9, 24, 16); g.ball(44, 120, 15); Y = [34 + 43 * i for i in range(5)]; g.dots([(330, y, 7) for y in Y]); g.lines([[(318, y), (262, y)] for y in Y], "gy", 3, 1, "2 6", True); g.lines([[(254, y - 9), (254, y + 9)] for y in Y], "org", 4, 1, None, True)

@shape(50)
def _(g): P = [(100 + 74 * sin(2.31 * t + .4) * (.55 + .45 * sin(.37 * t)), 120 + 84 * cos(3.17 * t) * (.6 + .4 * cos(.53 * t))) for t in (i * .16 for i in range(230))]; g.lines([P], "gy", 2, 1); g.arrow([(190, 120), (340, 120)], t=5, k=17); g.ball(190, 120, 14)

@shape(51)
def _(g):
    q = rnd(2); X = (112, 176, 240); P = []
    for i in range(121): x = 70 + 226 * i / 120; k = sum(x > a for a in X); P.append((x, 178 + 15 * (1 - .22 * k) * sin((x - 70) * .22) + q.gauss(0, 3.4 * k)))
    g.lines([P], "gy", 2, 1, None, True); g.dots([(x, 178, 6) for x in X], "gy"); g.goal(40, 170, 30, 5); g.arrow(quad((314, 150), (190, -30), (56, 128), 16), t=4, k=12); g.ball(322, 172, 14)

@shape(52)
def _(g):
    q = rnd(6)
    for i in range(15): n = [(q.uniform(.1, .9), q.uniform(3, 9), q.uniform(.002, .006)) for _ in range(6)]; f = lambda u: sum(h * exp(-(u - c) ** 2 / w) for c, h, w in n) + 118 * exp(-(u - .62) ** 2 / .0022) * exp(-((i - 8) / 1.1) ** 2); P = [(16 + 328 * j / 50, 104 + 8.6 * i - f(j / 50)) for j in range(51)]; g.lines([P], "org" if i == 8 else "ln", 3 if i == 8 else 2, 1, fill="bg")
    g.ball(16 + 328 * .62, 38, 12)

@shape(53)
def _(g):
    R = 84; c = lambda q: math.sqrt(max(0, R * R - q * q)); g.lines([[(130 - c(k), 104 + k), (130 + c(k), 104 + k)] for k in range(-80, 81, 8)], "ln", 2, .75, None, True); g.lines([[(230 + k, 104 - c(k)), (230 + k, 104 + c(k))] for k in range(-80, 81, 8)], "ln", 2, .75, None, True); g.ells([(130, 104, R, R), (230, 104, R, R)], "ln", 3, 1); g.ball(180, 104, 16); g.text(90, 222, "工程"); g.text(270, 222, "财务")

@shape(54)
def _(g):
    X, Y = 180, 120; g.rose(X, Y, 88, 15, 64, op=.8)
    for a in (-.35, pi + .35, pi / 2): g.lines([[(X + 18 * cos(a + k * .16), Y + 18 * sin(a + k * .16)), (X + 72 * cos(a + k * .05), Y + 72 * sin(a + k * .05))] for k in range(-4, 5)], "ln", 2, 1, None, True)
    g.ells([(X, Y, 30, 30), (X, Y, 36, 36)], "ln", 2, 1); g.ball(X, Y, 18, False)

@shape(55)
def _(g):
    L = []
    for i in range(19): y = 18 + 11.4 * i; s = 1 if y >= 120 else -1; dd = abs(y - 120); L.append([(x, y + s * 46 * exp(-dd / 46) * sm((286 - x) / 60)) for x in (350 - 340 * j / 26 for j in range(27))])
    g.lines(L, "ln", 2, .8); g.dots([(x, y, 6) for x, y in ((196, 106), (196, 134), (156, 94), (156, 120), (156, 146), (116, 106), (116, 134))], "l2"); g.ball(248, 120, 18); g.chev(312, 120, 180, 3, 6)

@shape(56)
def _(g):
    f = lambda u, v: 88 * exp(-((u - .70) ** 2 / .004 + (v - .40) ** 2 / .022)); P = g.grid(f, 180, 250, 340, 96, 214, 28, 14); x, y = P(.70, .40); g.lines([[P(.70 + a * cos(t), .40 + a * 1.9 * sin(t)) for t in (2 * pi * i / 24 for i in range(25))] for a in (.012, .026, .04, .056)], "org", 3, 1); a = P(.2, .82); b = P(.60, .52); g.arrow(quad(a, (lerp(a[0], b[0], .5), a[1] - 4), b, 10), t=4, dash="1 7", k=12); g.ball(a[0], a[1] - 6, 14)

@shape(57)
def _(g): g.horn(46, 226, 98, lambda u: 9 + 79 * u ** 2.1, 24, 18); g.ball(38, 98, 13); g.text(296, 106, "坏消息"); g.horn(46, 92, 212, lambda u: 3 + 11 * u ** 2, 7, 7, "gy", 1, 1); g.text(112, 219, "好消息", "mut", "start")

@shape(58, 360, 246, lead=True, theme="panel")
def _(g):
    X, Y, W, H = 24, 214, 316, 168; F = lambda p, n: (1 - p) ** n * (1 - .93 ** n); L, top = [], []
    for i in range(20): p = .0009 * 170 ** (i / 19); n = max(range(1, 121), key=lambda k: F(p, k)); top.append((X + W * n / 120, Y - H * F(p, n))); L.append([(X + W * k / 120, Y - H * F(p, k)) for k in range(0, 121, 8)])
    g.lines(L[1:], "l2", 1, .95); g.lines(L[:1], "ink", 3, 1); g.lines([top], "org", 2, 1, "1 5"); g.dots([(x, y, 2.3) for x, y in top[1:]], "org"); g.ball(*top[0], 9, False)
    g.line((X, Y - H - 14), (X, Y), c="mut", t=2); g.line((X, Y), (X + W + 2, Y), c="mut", t=2); g.head(X, Y - H - 20, -90, "mut", 8); g.head(X + W + 8, Y, 0, "mut", 8)
    g.text(X + 10, 34, "离目标多近", "mut", "start"); g.text(X + W + 6, Y + 25, "试的次数", "mut", "end"); g.text(X + W + 6, 34, "风险小，走得最远", "ink", "end"); g.text(X + W * .20, Y - 12, "风险大，早早到头", "org", "start", halo=True)

@shape(59)
def _(g):
    g.ground(204); g.dots([(74, 158, 45)], "ink"); g.ells([(74, 158, 45 + 6 * k, 45 + 6 * k) for k in range(1, 5)], "gy", 1, .7); g.text(74, 166, "怕", "bg"); g.lines([[(118, 170), (138, 186), (158, 190)]], "ink", 4, 1); g.ball(172, 188, 14); g.lines([[(200, 188), (262, 188)]], "org", 3, 1, "1 8", True); g.goal(304, 170, 33, 5)

@shape(60)
def _(g):
    xs, x, s = [], 18, 17.0
    while x < 348: xs.append(x); x += s; s = max(2.1, s * .955)
    g.vlines(xs, 14, 226, (208, 120, 46), "ink", 2, .95); g.ells([(208, 120, 46, 46), (208, 120, 34, 34)], "org", 1, .8); g.ball(208, 120, 17); g.arrow([(36, 120), (150, 120)], t=4, dash="1 8", k=13)

@shape(61, theme="navy")
def _(g): [g.coins(x, 206, n, 23, 7, 9, "ln") for x, n in ((40, 1), (96, 2), (152, 4), (208, 8), (264, 16))]; g.ground(216); g.lines([[(300, 206), (300, 62)], [(346, 206), (346, 62)]], "gy", 2, 1, "2 6", True); g.ells([(323, 62, 23, 7), (323, 206, 23, 7)], "gy", 2, 1, "2 5"); g.lines([[(311, 128), (335, 152)], [(335, 128), (311, 152)]], "org", 5, 1, None, True)

@shape(62, theme="navy")
def _(g):
    g.horn(118, 242, 126, lambda u: 27, 14, 12, op=.95, rim=False); [g.lines([[(a, 126 + s * 27), (b, 126 + s * 27)] for s in (-1, 1)], "gy", 2, 1, "2 6", True) for a, b in ((20, 100), (260, 340))]; g.ells([(20, 126, 5, 27), (340, 126, 5, 27)], "gy", 2, 1, "2 6")
    for x in (108, 252): g.lines([[(x + 23 * k / 6 * sin(pi * (j / 14) ** .62) * (1 - .25 * j / 14), 130 - (92 - 1.1 * k * k) * j / 14) for j in range(15)] for k in range(-6, 7)], "org", 2, .9); g.ball(x, 126, 14, False)
    g.chev(52, 126, 0, 3, 6); g.chev(308, 126, 180, 3, 6)

@shape(63)
def _(g):
    X, Y = 180, 78; g.lines([[(X, Y), (X + 3, 130), (X - 4, 180), (X + 2, 232)]], "ln", 4, 1); g.lines([[(X + a, b), (X + a + c, b - 6), (X + a, b - 11)] for a, b, c in ((2, 156, 12), (-3, 176, -12), (-3, 198, 13), (0, 216, -12))], "ink", 3, 1, None, True); g.lines([quad((X - 1, 190), (X + 34, 150 + 5 * k), (X + 78, 156), 8) for k in range(8)] + [quad((X + 1, 168), (X - 34, 126 + 5 * k), (X - 78, 134), 8) for k in range(8)], "ln", 1, .9)
    g.dots([(X, Y, 60)], "bg"); g.lines([[(X + r * abs(cos(2.5 * t)) ** .7 * cos(t + r * .011), Y + r * abs(cos(2.5 * t)) ** .7 * sin(t + r * .011)) for t in (2 * pi * i / 90 for i in range(91))] for r in range(18, 72, 5)], "org", 2, .85); g.ball(X, Y, 8, False)

@shape(64)
def _(g):
    g.vlines([14 + 5 * i for i in range(20)], 140, 228); g.vlines([252 + 5 * i for i in range(20)], 140, 228); g.lines([[(109 + 143 * i / 12, 140 + 4 * s * 4 * (i / 12) * (1 - i / 12)) for i in range(13)] for s in range(1, 8)], "l2", 1, .8); g.lines([[(109 + 143 * i / 12, 140 + 6 * (i / 12) * (1 - i / 12)) for i in range(13)]], "org", 3, 1); g.goal(300, 78, 50, 7); g.ball(100, 122, 14)

@shape(65)
def _(g):
    E = [(236, 20 + 12.5 * i) for i in range(17)]; w = 5; g.lines([S(120, y, 44, x, 10) for i, (x, y) in enumerate(E) if i != w], "ln", 2, .6); g.holes([e for i, e in enumerate(E) if i != w]); g.lines([S(120, E[w][1], 44, 300, 12)], "org", 4, 1); g.goal(306, E[w][1], 36, 5); g.ball(44, 120, 15)

@shape(66, theme="navy")
def _(g):
    g.vlines([204 + 3.4 * i for i in range(12)], 78, 226, None, "ln", 3, 1); g.lines([[(170 - r * cos(t), 156 + r * sin(t)) for t in (lerp(-.9, .9, i / 10) for i in range(11))] for r in (30, 42, 54, 66, 78)], "org", 2, .75); g.arrow(quad((52, 150), (150, -56), (296, 104), 16), "l2", 3, "2 7", 12); g.goal(310, 140, 32, 5); g.ball(180, 156, 15); g.dots([(52, 152, 4)], "l2")

@shape(67)
def _(g):
    B = ((48, 200), (126, 172), (208, 138), (300, 100)); [g.slab(x, y, 34, 12, hatch=8) for x, y in B]; J = lambda a, b, h: quad((a[0], a[1] - 6), ((a[0] + b[0]) / 2, min(a[1], b[1]) - h), (b[0], b[1] - 8), 12); g.lines([J(B[0], B[1], 70), J(B[1], B[2], 78)], "org", 3, 1, "1 7"); g.arrow(J(B[2], (290, 82), 74), c="gy", t=3, dash="1 7"); g.goal(300, 48, 30, 5); g.ball(208, 118, 13)

@shape(68)
def _(g):
    q = [(180 + 112 * cos(a), 120 + 112 * sin(a)) for a in (pi / 4 + pi / 2 * k for k in range(4))]; L = []
    for i in range(26): L.append(q); q = [(lerp(q[k][0], q[(k + 1) % 4][0], .115), lerp(q[k][1], q[(k + 1) % 4][1], .115)) for k in range(4)]
    g.lines([[(180 + (x - 180) * 1.32, y) for x, y in P] for P in L], "ln", 2, .9, None, True, True); g.ball(180, 120, 9, False)

@shape(69)
def _(g):
    X, Y = 180, 74; g.globe(X, Y, 60, 11, 8); g.dots([(X, Y, 34)], "bg"); g.dots([(X - 12, Y - 8, 4), (X + 12, Y - 8, 4)], "org"); g.lines([quad((X - 18, Y + 5), (X, Y + 27), (X + 18, Y + 5), 8)], "org", 4, 1); g.lines([quad((X + 5 * k, Y + 60), (X + 5 * k, 160), (X + 12 * k, 176), 6) for k in range(-4, 5)], "ln", 1, 1)
    g.lines([[(132, 176 + 3 * i), (228, 176 + 3 * i)] for i in range(11)], "ink", 3, 1, None, True); g.ground(230); g.chev(104, 206, -90, 2, 6); g.chev(256, 206, -90, 2, 6)


if __name__ == "__main__":
    d = sys.argv[1]; os.makedirs(d, exist_ok=True)
    for n, (p, t) in SHAPES.items(): open(f"{d}/{n:02d}.svg", "w", encoding="utf-8").write(p.out(f"形状 {n}", t))
    print(len(SHAPES), "张 ->", d)
