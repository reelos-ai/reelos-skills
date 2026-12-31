"""What a content file imports: `from book import *`. It declares the page in reading order; build.py turns it into a web page, a long poster and single SVGs."""
import math, random, re
from types import SimpleNamespace as NS
from mesh import Pic, S, sm, lerp, quad, PAPER, PANEL, NAVY
sin, cos, pi, exp = math.sin, math.cos, math.pi, math.exp
rnd = lambda k: random.Random(k)
THEME = dict(paper=PAPER, panel=PANEL, navy=NAVY)
B = NS(meta={}, hero=None, sections=[])
KEYS = {"name", "label", "title", "sub", "note", "source", "loop", "callout", "ask_title", "ask", "avoid", "legend", "quiz", "count", "slug"}
def book(**k):
    """name 左上角名称 · label 右上角英文小字 · title (黑字, 蓝字) · sub 一句话讲完主线 · note 读法 · source 页脚出处 · loop 页脚右侧 · callout (蓝字, 说明)
    ask_title / ask 收尾清单 [(问题, 第几组)] · avoid 长图页脚右栏 (标题, [几行])，不写就用最后一组小图的标题 · legend 图例文字，None 不放 · quiz 遮字回忆按钮 · count 条数，用来核对编号 1..n 不漏"""
    assert not set(k) - KEYS, f"book() 不认识：{set(k) - KEYS}"; B.meta.update(k)
def hero(title, down=None, up=None, w=720, h=372):
    """开篇大图 720×372。down / up：压在图左侧、右侧下半部的 (小标题, 一句话)，宽约 200、高约 110，那里得没有图形；不空就不给。"""
    def wrap(fn): B.hero = NS(title=title, down=down, up=up, w=w, h=h, fn=fn); return fn
    return wrap
def section(no, name, line="", theme="paper"): B.sections.append(NS(no=no, name=name, line=line, theme=theme, lead=None, cards=[]))
def _item(kind, num, title, slug, text, say, w, h, extra, pin):
    assert B.sections, "先写 section(...)"; assert re.fullmatch(r"[a-z0-9-]+", slug), f"slug 用英文小写和连字符：{slug}"
    def wrap(fn):
        it = NS(num=num, title=title.replace("|", ""), brk=title, slug=slug, text=text, say=say, w=w, h=h, extra=extra, pin=pin, fn=fn, lead=kind == "lead"); s = B.sections[-1]
        if kind == "lead": assert s.lead is None, f"{s.name} 已经有一张大图"; s.lead = it
        else: s.cards.append(it)
        return fn
    return wrap
def lead(num, title, slug, text, say, w=360, h=246, extra=None):
    """每组第一张大图，每组最多一张；长图只收有大图的组。w=360 图文并排；w=720 图占满一行。extra：("formula", 蓝字, 前半, 后半) 或 ("fork", (能, 说明), (不能, 说明))"""
    return _item("lead", num, title, slug, text, say, w, h, extra, False)
def card(num, title, slug, text, say, pin=False):
    """小图。标题里的 | 是手机上允许断行的位置；pin=True 会把标题和金句带进长图。"""
    return _item("card", num, title, slug, text, say, 360, 240, None, pin)
def draw(it): p = Pic(it.lead or it.w > 400, it.w, it.h); it.fn(p); return p
def check():
    """Mistakes that a glance at the page can miss: wrong numbers, repeated words, repeated pictures, texts that are too long."""
    I = [i for s in B.sections for i in ([s.lead] if s.lead else []) + s.cards]; bad = []; n = B.meta.get("count"); nums = [i.num for i in I]
    if n and sorted(nums) != list(range(1, n + 1)): bad.append(f"编号不是 1..{n}：缺 {sorted(set(range(1, n + 1)) - set(nums))} 多 {sorted(set(nums) - set(range(1, n + 1)))}")
    for what, f in (("编号", lambda i: i.num), ("标题", lambda i: i.title), ("文件名", lambda i: i.slug), ("段落", lambda i: i.text), ("金句", lambda i: i.say), ("画面", lambda i: "".join(draw(i).o))):
        seen = {}
        for i in I: seen.setdefault(f(i), []).append(i.num)
        bad += [f"{what}重复：{v}" for v in seen.values() if len(v) > 1]
    for i in I:
        if len(i.text) > (90 if i.lead else 66): bad.append(f"{i.num} 段落 {len(i.text)} 字，太长")
        if len(i.say) > 18: bad.append(f"{i.num} 金句 {len(i.say)} 字，太长")
        if len(i.title) > 20: bad.append(f"{i.num} 标题 {len(i.title)} 字，太长")
        if re.search("——|全文|前文|上文|整理者|笔者|点击", i.title + i.text + i.say): bad.append(f"{i.num} 有旁白用语或破折号")
    return I, bad
