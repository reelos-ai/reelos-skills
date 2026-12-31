"""Content -> one self-contained HTML page (desktop three or two in a row, phone one column)."""
import html as H, re
from pathlib import Path
from mesh import CSS, DEFS, PAPER, PANEL, NAVY
from book import B, draw
from fonts import faces
E = lambda s: H.escape(s, False)
JS = """const b=document.querySelector('button'),F=[...document.querySelectorAll('figure.p')];const set=on=>{document.body.classList.toggle('quiz',on);b.setAttribute('aria-pressed',on);b.textContent=on?'显示全部文字':'遮住文字，看图回忆';F.forEach(f=>{f.classList.remove('open');const a=f.querySelector('.art');if(on){a.tabIndex=0;a.setAttribute('role','button');a.setAttribute('aria-label','看图回忆，按下显示答案');f.querySelector('svg').setAttribute('aria-hidden','true')}else{a.removeAttribute('tabindex');a.removeAttribute('role');a.removeAttribute('aria-label');f.querySelector('svg').removeAttribute('aria-hidden')}})};
b.onclick=()=>set(!document.body.classList.contains('quiz'));F.forEach(f=>{const a=f.querySelector('.art'),go=()=>document.body.classList.contains('quiz')&&f.classList.toggle('open');a.onclick=go;a.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}}});"""
LEGEND = ("你，或最该盯住的一点", "目标", "周围的力量", "不管用的做法")
def rows(n): return [n] if n <= 2 else [3] * (n // 3) if n % 3 == 0 else [3] * (n // 3 - 1) + [2, 2] if n % 3 == 1 else [3] * (n // 3) + [2]
def legend(words):
    wav = lambda c: f'<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M1 8q14 -8 28 0M1 13q14 -5 28 0M1 18q14 -2 28 0M1 23q14 2 28 0" fill="none" stroke="{c}" stroke-width="1.3"/></svg>'
    pics = ('<svg viewBox="0 0 30 30" aria-hidden="true"><circle cx="15" cy="15" r="13" fill="none" stroke="#f4511e" stroke-width="1.2"/><circle cx="15" cy="15" r="8.5" fill="url(#ball)"/></svg>', '<svg viewBox="0 0 30 30" aria-hidden="true"><g fill="none" stroke="#1440d8" stroke-width="1.2"><circle cx="15" cy="15" r="13"/><circle cx="15" cy="15" r="8.7"/><circle cx="15" cy="15" r="4.4"/></g><circle cx="15" cy="15" r="1.7" fill="#1440d8"/></svg>', wav("#1440d8"), wav("#9aa3b6"))
    return '<div class="key">' + "".join(f"<span>{p}{E(w)}</span>" for p, w in zip(pics, words) if w) + "</div>"
def extra(it):
    if not it.extra: return ""
    k, *v = it.extra
    if k == "formula": return f'<p class="sum"><em>{E(v[0])}</em> {E(v[1])} <span>{E(v[2]) if len(v) > 2 else ""}</span></p>'
    (a, b), (c, d) = v; return f'<ul class="fork"><li><b>{E(a)}</b>{E(b)}</li><li class="no-way"><b>{E(c)}</b>{E(d)}</li></ul>'
hang = lambda s: " hang" if s[0] == "“" else ""
def words(it):
    say = "".join(f"<span>{E(x)}</span>" for x in re.findall(r"[^，：]+[，：]?", it.say)); f = it.extra and it.extra[0] == "formula"
    head = f'<h3>{E(it.brk).replace("|", "<wbr>")}</h3>{extra(it) if f else ""}'
    return head, f'<p class="txt{hang(it.text)}">{E(it.text)}</p>{"" if f else extra(it)}<p class="say{hang(it.say)}">{say}</p>'
def card(it, span): h, t = words(it); return f'<figure class="p cell s{span}" style="--sp:{span}"><span class="no">{it.num}</span><div class="art">{draw(it).out(it.title)}</div><figcaption>{h}{t}</figcaption></figure>'
def lead(it, flip):
    h, t = words(it); no = f'<span class="no">{it.num}</span>'; wide = it.w > 400
    return f'<figure class="p lead {"wide" if wide else "side flip" if flip else "side"}"><div class="art">{draw(it).out(it.title)}</div><figcaption>{f"<div>{no}{h}</div>" if wide else no + h}{t}</figcaption></figure>'
def build(out: Path):
    m = B.meta; secs = ""; ask = m.get("ask") or []; last = len(B.sections) - 1; navy = B.sections[last].theme == "navy"
    asks = lambda: f'<div class="ask"><h2>{E(m.get("ask_title", "下次动手前，问自己"))}</h2><ol>' + "".join(f'<li><a href="#g{g - 1}"><i>{E(B.sections[g - 1].no or str(g))}</i>{E(q)}</a></li>' for q, g in ask) + "</ol></div>" if ask else ""
    for k, s in enumerate(B.sections):
        body, i = "", 0
        for per in rows(len(s.cards)):
            for _ in range(per): body += card(s.cards[i], 12 // per); i += 1
        grid = f'<div class="clip"><div class="grid">{body}</div></div>' if body else ""
        secs += f'<section id="g{k}" class="{s.theme}"><div class="in"><header>{f"<i>{E(s.no)}</i>" if s.no else ""}<h2>{E(s.name)}</h2><p>{E(s.line)}</p></header>{lead(s.lead, k % 2) if s.lead else ""}{grid}{asks() if navy and k == last else ""}</div></section>\n'
    if ask and not navy: secs += f'<section class="navy alone"><div class="in">{asks()}</div></section>\n'
    nav = "".join(f'<a href="#g{k}">{f"<i>{E(s.no)}</i>" if s.no else ""}{E(s.name)}</a>' for k, s in enumerate(B.sections)); v = lambda t: ";".join(f"--{k}:{x}" for k, x in t.items())
    css = (Path(__file__).parent / "page.css").read_text().replace("@PAPER@", v(PAPER)).replace("@PANEL@", v(PANEL)).replace("@NAVY@", v(NAVY)) + ".navy.alone .ask{border:0;margin:0;padding:0}"
    logo = '<svg viewBox="0 0 42 36" aria-hidden="true">' + "".join(f'<path d="M{1 + u * 40:.1f} 2Q{21 + (u - .5) * 5:.1f} 12 {21 + (u - .5) * 3:.1f} 31" stroke="#1440d8" stroke-width="1.3" fill="none"/>' for u in (i / 8 for i in range(9))) + '<circle cx="21" cy="31" r="4" fill="#f4511e"/></svg>'
    h = B.hero; a, b = m["title"]; box = lambda c, t: f'<div class="{c}"><b>{E(t[0])}</b>{E(t[1])}</div>' if t else ""
    hero = f'<figure class="hero"><h2>{E(h.title)}</h2>{draw_hero(h)}{box("down", h.down)}{box("up", h.up)}</figure>' if h else ""; quiz = '<button type="button" aria-pressed="false">遮住文字，看图回忆</button>' if m.get("quiz", True) else ""
    call = f'<p class="call"><b>{E(m["callout"][0])}</b>{E(m["callout"][1])}</p>' if m.get("callout") else ""; lg = m.get("legend", LEGEND)
    body = f"""<div class="in"><div class="bar">{logo}{E(m["name"])}<em>{E(m.get("label", ""))}</em></div><h1><span>{E(a)}</span><span>{E(b)}</span></h1>
<p class="intro">{E(m["sub"])}</p>{f'<p class="intro">{E(m["note"])}</p>' if m.get("note") else ""}{hero}{call}{legend(lg) if lg else ""}<nav aria-label="分组">{nav}</nav>{quiz}</div>
{secs}<footer><div class="in"><span>{E(m.get("source", ""))}</span><span>{E(m.get("loop", ""))}</span></div></footer>"""
    plain = re.sub(r"<[^>]+>", "", re.sub(r"<svg.*?</svg>", lambda q: "".join(re.findall(r">([^<>]+)</text>", q.group(0))), body, flags=re.S)) + "？显示全部文字遮住文字，看图回忆"
    I = [i for s in B.sections for i in ([s.lead] if s.lead else []) + s.cards]; title = a + b
    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}｜{E(m["name"])}</title>
<meta name="description" content="{H.escape(m["sub"])}"><meta property="og:type" content="article"><meta property="og:title" content="{H.escape(title)}"><meta property="og:description" content="{H.escape(m["sub"])}">
<style>{faces(title + "".join(i.say for i in I), H.unescape(plain))}{css}{CSS}</style></head><body data-count="{len(I)}">
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{DEFS}</defs></svg>
<main>{body}</main>{f"<script>{JS}</script>" if quiz else ""}</body></html>"""
    out.write_text(page); print(out.name, len(page) // 1024, "KB,", len(I), "条")
def draw_hero(h):
    from mesh import Pic
    p = Pic(True, h.w, h.h); h.fn(p); return p.out(h.title)
