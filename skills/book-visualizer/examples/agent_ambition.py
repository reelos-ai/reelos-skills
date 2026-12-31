"""把 Agent 用大：9 条。构建：bash $K/scripts/make.sh 本文件.py（$K 是这个 skill 的文件夹）"""
from book import *

book(name="把 Agent 用大", label="9 PRINCIPLES", title=("Agent 不弱，", "是你派的活太小"), count=9,
     sub="Agent 是能自己拆活、自己动手的 AI。想让它干成大事，顺序是：先把目标放大，让检查跟上，拿不准就做实验，到期不行就砍。",
     note="9 条，每条一张图、一段话、一句好记的话。赶时间，就只读每条最后那一句。",
     callout=("先后不能换", "检查还没铺好就猛冲，只是更快地造出一堆次品。"),
     source="据 Addy Osmani《你的野心，才是 Agent 的瓶颈》提炼；金句不是作者原话", loop="01 → 04，做完再放大一级",
     ask=[("今天才开张，我还会这么定吗？", 1), ("它做完了，我怎么知道做对了？", 2), ("能做出来看的，我还在开会吵？", 3), ("这个功能哪天到期，谁来喊停？", 4)],
     avoid=("这两样别照搬", ["同时开二十场实验：小团队的用户和预算都撑不住。", "把除以三十当承诺：它用来找拦路的事，别拿去答应客户。"]))


@hero("检查打好一根桩，目标才往前走一步")
def _(g):
    Y = lambda x: 236 - 118 * sm(x / 640); R = lambda a, b, k: [(lerp(a, b, i / 16), Y(lerp(a, b, i / 16)) + 3.6 * k) for i in range(17)]
    for x in (64, 188, 312, 436):
        g.vase(x, Y(x) + 24, 344, lambda u: 10 + 17 * (1 - u) ** 3 + 24 * u ** 3, 14, 11)
    x = 560; ya = Y(x) + 24; g.lines([[(x + s * (10 + 17 * (1 - u) ** 3 + 24 * u ** 3), lerp(ya, 344, u)) for u in (i / 14 for i in range(15))] for s in (-1, 1)], "l2", 2, 1, "2 6"); g.ells([(x, 344, 34, 7), (x, ya, 27, 5)], "l2", 2, 1, "2 6")
    g.lines([R(8, 462, k) for k in range(7)], "ln", 2, .95); g.lines([R(470, 612, k) for k in (0, 6)], "l2", 2, 1, "2 6")
    g.line((8, 351), (712, 351), c="gy"); g.goal(654, 74, 52, 7); g.ball(452, Y(452) - 18, 17); g.arrow(quad((484, 118), (540, 72), (594, 72), 12), dash="1 7")
    g.text(250, 292, "检查"); g.text(654, 158, "目标")


# ============================================================ 01
section("01", "目标放大", "派活之前，先问这是不是你敢想的最大版本。")

@lead(1, "只派小活，|就只见小本事", "small-tasks",
      "有人让 Agent 干了半年杂活，最后评价它只适合跑腿。其实是没给过它大的。你派过的最难的活，就是你能看见的上限。挑一件你觉得它干不了的，交给它试。", "没派过的活，别说它干不了。")
def _(g):
    X, Y, r, px, py, pr = 236, 123, 104, 164, 123, 25; g.globe(X, Y, r, 12, 11, c="l2", op=.6, dash="2 5")
    ct, st = cos(.35), sin(.35); pj = lambda f, l: (X + r * cos(f) * sin(l), Y + r * (sin(f) * ct - cos(f) * cos(l) * st)); L = []
    def lit(P):
        cur = []
        for p in P:
            if math.hypot(p[0] - px, p[1] - py) < pr: cur.append(p)
            elif cur: L.append(cur); cur = []
        if cur: L.append(cur)
    for i in range(48): lit([pj(-pi / 2 + pi * k / 160, -pi / 2 + pi * i / 48) for k in range(161)])
    for i in range(1, 36): lit([pj(-pi / 2 + pi * i / 36, -pi / 2 + pi * k / 160) for k in range(161)])
    g.lines(L, "ln", 2, 1); g.ells([(px, py, pr, pr)], "org", 3, 1)
    g.lines([[(44, 123), (px - math.sqrt(max(0, pr * pr - (6 * k) ** 2)), py + 6 * k)] for k in range(-4, 5)], "org", 1, .9, None, True); g.ball(34, 123, 14)
    g.text(270, 128, "没试过", "mut", halo=True)

@card(2, "换了电机，|还得挪机器", "move-the-machines", "1900 年前后，美国工厂把蒸汽机换成电动机，厂房照旧，产出几乎没变。二十多年后按生产流程重排机器，才真正快起来。", "旧计划跑得再快，也还是旧计划。", pin=True)
def _(g):
    A = [(38, 88), (104, 28), (176, 110), (252, 30), (322, 84)]; B_ = [(50 + 58 * i, 192) for i in range(5)]
    for a, b, bend in ((0, 3, -34), (3, 2, 30), (2, 1, -30), (1, 4, 40), (4, 0, 46), (0, 1, -14), (3, 4, 12)):
        p, q = A[a], A[b]; L = math.hypot(q[0] - p[0], q[1] - p[1]); nx, ny = (p[1] - q[1]) / L, (q[0] - p[0]) / L; m = ((p[0] + q[0]) / 2 + nx * bend, (p[1] + q[1]) / 2 + ny * bend)
        g.lines([[(u + nx * d, v + ny * d) for u, v in quad(p, m, q)] for d in (-3, 0, 3)], "gy", 2, .9)
    g.dots([(*a, 12) for a in A], "bg"); g.ells([(*a, r, r) for a in A for r in (6, 12)], "gy", 3, 1)
    for a, b in zip(A, B_): g.line((a[0], a[1] + 18), (b[0], b[1] - 25), c="l2", t=3, dash="1 7")
    g.lines([[(10, 192 + d), (312, 192 + d)] for d in (-4, 0, 4)], "org", 2, 1, None, True)
    for x, y in B_: g.dots([(x, y, 19)], "bg"); g.rose(x, y, 9, 10, 14, t=2)
    g.ball(325, 192, 14)

@card(3, "工期除以三十，|看谁真拦你", "divide-by-thirty", "一个企业登录功能排了一个季度。除以三十再问，写代码一天就够，真拦路的是安全评审和客户协调，那就今天开始约。", "工期一压短，借口就现形。", pin=True)
def _(g):
    for x in (74, 94, 114, 182, 202, 222, 288): g.lines([[(x, 44), (x, 210)]], "gy", 3, 1, "3 7", True)
    for x in (148, 255): g.lines([[(x + d, 104), (x + d, 210)] for d in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)], "ln", 3, 1, None, True)
    P = [(40, 160), (80, 160), (112, 152), (128, 112), (148, 84), (168, 112), (186, 152), (204, 158), (220, 150), (235, 112), (255, 84), (275, 112), (288, 146), (304, 158)]
    g.lines([P], "org", 4, 1); g.goal(326, 160, 24, 4); g.ball(30, 160, 14); g.ground(216)


# ============================================================ 02
section("02", "检查跟上", "做得再多，查不过来就不能算数。")

@lead(4, "每放大一级，|都卡在新地方", "new-bottleneck",
      "快两倍，换工具就行；快五倍，得让几件事同时跑；到十倍，没有自动检查就审不过来；到一百倍，卡住的是谁来拍板。很多团队只快了两倍，还以为自己到了十倍。", "检查跟到哪，目标才能放到哪。", w=720, h=290)
def _(g):
    N = [(112, 5), (246, 7), (392, 9), (552, 11)]; A = [15, 28, 46, 66, 88]; Y = 148; xs = [22] + [n[0] for n in N] + [700]
    for i, a in enumerate(A):
        l = N[i - 1][1] if i else 0; r = N[i][1] if i < 4 else 0
        f = (lambda u, a=a, r=r: r + (a - r) * cos(pi / 2 * u) ** .9) if i == 0 else (lambda u, a=a, l=l: l + (a - l) * sin(pi / 2 * u) ** 1.1) if i == 4 else (lambda u, a=a, l=l, r=r: lerp(l, r, u) + (a - lerp(l, r, u)) * sin(pi * u) ** 1.1)
        g.horn(xs[i], xs[i + 1], Y, f, 12, 9, rim=i in (0, 4))
    for i, (x, r) in enumerate(N):
        g.ells([(x, Y, 5, r + 9)], "org", 3, 1); g.text(x, 276, ("工具", "流程", "验证", "拍板")[i], "org" if i == 2 else "ink")
        g.line((x, Y + r + 20), (x, 254), c="gy", dash="2 5")
    for x, y, s in ((179, 100, "2 倍"), (319, 82, "5 倍"), (472, 62, "10 倍"), (664, 40, "100 倍")): g.text(x, y, s, "mut")
    g.ball(N[2][0], Y, 13)

@card(5, "敢签名的，|才算产量", "sign-your-name", "Agent 一口气写了五十个功能，个个像模像样。问问自己，有几个敢这周五上线，并说出了事找我。动手前先写清什么叫好。", "五十个像样的，不如五个敢负责的。", pin=True)
def _(g):
    pick = {1: 1, 2: 3, 4: 0, 6: 2, 8: 3}; at = lambda i, j: (36 + 32 * i, 22 + 22 * j); Y = 160
    g.ells([(*at(i, j), 7, 7) for j in range(5) for i in range(10) if pick.get(i) != j], "gy", 2, .9)
    for i, j in pick.items():
        x, y = at(i, j); g.dots([(x, y, 7.5)], "ln"); g.lines([[(x, y), (x + 9, y + 3), (x + 15 + d, y + 14), (x + 16 + d, y + 24), (x + 16 + d, Y - 13)] for d in (-1.5, 1.5)], "ln", 2, 1); g.ells([(x + 16, Y, r, r) for r in (8, 12)], "ln", 2, 1); g.dots([(x + 16, Y, 4)], "ln")
    sig = [(24, 214), (46, 190), (62, 194), (50, 226), (62, 230), (88, 194), (102, 194), (92, 222), (110, 222), (130, 196), (140, 208), (138, 224), (160, 218), (180, 190), (194, 192), (178, 226), (196, 230), (230, 206), (264, 214), (302, 204)]
    g.lines([sig], "org", 4, 1); g.ball(322, 200, 14)

@card(6, "返工一变多，|就退回一级", "step-back", "盯住一个数：上线后又被撤回的改动占多少。目标放大一级，它也跟着涨，就说明检查没跟上。先退一级，补齐了再往上走。", "撤回率像体温，烧起来就别跑。", pin=True)
def _(g):
    for k in range(3): g.vlines([20 + 82 * k + 5 * i for i in range(16)], 186 - 38 * k, 218); g.line((18 + 82 * k, 186 - 38 * k), (97 + 82 * k, 186 - 38 * k), t=4)
    g.vlines([268 + 19 * i for i in range(5)], 76, 218, c="gy"); g.lines([[(264, 72), (284, 77), (304, 71), (324, 78), (346, 73)]], "gy", 3, 1, "8 6")
    g.ells([(306, 48, 13, 13)], "gy", 3, 1, "3 5"); g.arrow(quad((288, 38), (242, 14), (222, 66), 12), t=3, k=11); g.ball(212, 88, 14); g.ground(218)


# ============================================================ 03
section("03", "实验来定", "拿不准的事，少开会，多做几版。")

@lead(7, "十个原型，|胜过四次会", "ten-prototypes",
      "三个方案，三周开了四次会，最后只做一个，另外两个好不好永远没人知道。现在一个下午能做一版，那就做十个真的：自己先用一天，砍掉一半，剩下的各找五位用户试。", "做得比吵得快，就别吵了。", h=262)
def _(g):
    G = (122, 208, 284); y0 = lambda i: 24 + 21 * i; y3 = 118; off = (-3, -1, 1, 3); r1 = {1: 50, 3: 86, 4: 118, 6: 150, 8: 190}; r2 = {3: 98, 4: 118, 6: 138}
    for i in range(10):
        if i not in r1: g.lines([[(16, y0(i) + d), (G[0] - 14, y0(i) + d)] for d in off], "gy", 2, .95, None, True); g.holes([(G[0] - 11, y0(i))], "gy", 4, 3); continue
        P = [(16, y0(i)), (60, y0(i))] + S(y0(i), r1[i], G[0] - 10, G[1] - 10, 8)
        if i in r2: P += S(r1[i], r2[i], G[1] + 4, G[2] - 12, 8)
        if i == 4: P += [(G[2] + 10, y3), (318, y3)]
        g.lines([[(x, y + d) for x, y in P] for d in off], "org" if i == 4 else "ln", 2, .95)
        if i != 4: g.holes([P[-1]], "gy", 4, 3)
    for x in G: g.line((x, 12), (x, 226), c="ink", t=2, dash="2 6")
    g.ball(332, y3, 15)
    for x, s in zip(G, ("自己用", "五人试", "小范围")): g.text(x, 250, s)


# ============================================================ 04
section("04", "到期就砍", "做得出来，不等于养得起。", "panel")

@lead(8, "代码很便宜，|养活它很贵", "expiry-date",
      "如今做一个功能花不了几天，可上线以后，客服、文档、故障都得有人管，越长越多。所以上线前就写好两件事：看哪个数，哪天到期。到期不达标，默认下线。", "上线那天，就写好下线那天。", h=262,
      extra=("fork", ("为了弄明白才做", "定好指标和到期日，只放给一小部分用户。"), ("为了长期留着", "先想清楚谁来维护，再写进产品。")))
def _(g):
    Y = 134; X = [44, 90, 164, 222, 268, 306, 338]; cut = 128; near, far = [], []
    def grow(y, n, sp):
        for z in (y - sp, y + sp):
            P = S(y, z, X[n], X[n + 1], 16)
            if n == 1: near.append([p for p in P if p[0] <= cut]); P = [p for p in P if p[0] >= cut + 8]
            far.append(P)
            if n < 5: grow(z, n + 1, sp / 2)
    grow(Y, 1, 52)
    for d in (-4.5, -1.5, 1.5, 4.5): g.lines([[(a, b + d) for a, b in P] for P in [[(X[0], Y), (X[1], Y)]] + near], "ln", 2, 1)
    g.lines(far, "gy", 2, 1, "3 5"); g.line((cut, 36), (cut, 232), c="org", t=5); g.ball(32, Y, 15)
    g.text(cut, 22, "到期日", "org"); g.text(32, 182, "上线"); g.text(270, 256, "不用再养", "mut")


section("", "不建议照搬", "大公司玩得起，小团队要换个做法。", "navy")

@card(9, "人少钱少，|别同时开二十场", "one-deep-well", "提出二十场实验的人，在 AI 实验室上班。你的用户和预算都少，同时铺开，哪场都等不到结论。先挑一个拖了很久的大项目，试到底。", "二十个浅坑，不如一口深井。")
def _(g):
    def y(x, k):
        b = 40 + 9.5 * k; return b + (14 * exp(-.45 * k) * sin((x - 14) / 10 * pi) ** 2 if x < 214 else 0) + (174 - b) * exp(-((x - 286) / 21) ** 2)
    X = [14 + 5 * i for i in range(41)] + [214 + 3 * i for i in range(1, 45)]
    g.goal(286, 208, 24, 4); g.lines([[(x, y(x, k)) for x in X] for k in range(14)], "ln", 2, .85); g.ball(286, 166, 13)