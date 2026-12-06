"""Três conceitos de capa do Hub de Soluções (A 3D, B humanizado, C editorial). 1080x1350."""
import sys, math, asyncio, pathlib
sys.path.insert(0, '/home/claude/reels')
from playwright.async_api import async_playwright
from base import FONTS, bg, R
from simbolos import svg, KEYS, NOME, COR
from seuze import ze

LOGO = '<img src="logo.png">'
TIT = 'Venda mais. Reduza custos. <i>Recupere seu tempo.</i>'
SUB = 'Seis frentes. Uma nova forma de gerir sua empresa.'
CURTO = {'com': 'Comercial', 'rea': 'Reativa', 'ges': 'Gestão', 'int': 'Intelligence', 'tra': 'Transformação', 'edu': 'Educação'}
BASE = FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'DM Sans';font-variant-numeric:lining-nums}
canvas{position:absolute;inset:0}.glow{position:absolute;border-radius:50%;filter:blur(110px)}
.br{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:16px}.tile{width:54px;height:54px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center}.tile img{width:46px}
.brand{font:600 34px 'Cormorant Garamond'}.brand span{color:#38d9ec}
.k{font:500 22px 'JetBrains Mono';letter-spacing:4px;text-transform:uppercase}
.foot{position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;font:500 22px 'JetBrains Mono'}"""

def capa_a():
    cx, cy, rx, ry = 540, 905, 405, 160
    angs = [60, 120, 180, 240, 300, 0]
    orbs, beams = '', ''
    for k, a in zip(KEYS, angs):
        x = cx + rx*math.cos(math.radians(a)); y = cy + ry*math.sin(math.radians(a))
        depth = (math.sin(math.radians(a)) + 1)/2  # 0 fundo, 1 frente
        sc = .84 + .32*depth; op = .88 + .12*depth; c = COR[k]
        orbs += f'''<div class=orb style="left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%) scale({sc:.2f});opacity:{op:.2f};z-index:{int(depth*10)+1};--c:{c}">
<div class=gl>{svg(k, 'escuro', 74)}</div><small>DEDIKAR</small><b>{CURTO[k]}</b></div>'''
        beams += f'<path d="M{cx} {cy-40} Q {(cx+x)/2:.0f} {min(cy,y)-120:.0f} {x:.0f} {y:.0f}" stroke="{c}" stroke-opacity="{.25+.4*depth:.2f}" stroke-width="2.5" fill="none"/><circle cx="{(cx*.4+x*.6):.0f}" cy="{(min(cy,y)-60):.0f}" r="4" fill="{c}" opacity=".8"/>'
    css = BASE + """body{background:radial-gradient(120% 80% at 50% 70%,#0d2244 0%,#07080d 60%);color:#f6f4ee}
h1{position:absolute;left:80px;right:80px;top:180px;font:600 86px/1.02 'Cormorant Garamond';letter-spacing:-1px}
h1 i{font-style:italic;background:linear-gradient(100deg,#38d9ec,#7aa2ff 45%,#b48cff 75%);-webkit-background-clip:text;color:transparent;padding-right:.06em}
.sub{position:absolute;left:80px;top:470px;font:500 32px 'DM Sans';color:#c9cad2}
.stage{position:absolute;inset:0}
.ring{position:absolute;left:50%;border-radius:50%;transform:translateX(-50%)}
.core{position:absolute;left:540px;top:820px;transform:translate(-50%,-50%);width:200px;height:200px;border-radius:50px;background:linear-gradient(160deg,#ffffff,#dfe8f5);display:flex;align-items:center;justify-content:center;z-index:6;
box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 0 14px rgba(56,217,236,.14),0 0 140px rgba(56,217,236,.7),inset 0 -8px 18px rgba(10,57,121,.18)}
.core img{width:160px}
.refl{position:absolute;left:540px;top:985px;width:220px;height:40px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(56,217,236,.55),transparent);filter:blur(6px)}
.orb{position:absolute;text-align:center}
.gl{width:136px;height:136px;border-radius:50%;display:flex;align-items:center;justify-content:center;
background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.22),rgba(255,255,255,.04) 45%,rgba(10,20,40,.85) 75%);
border:1.5px solid color-mix(in srgb,var(--c) 70%,transparent);box-shadow:0 0 50px color-mix(in srgb,var(--c) 45%,transparent),inset 0 0 30px color-mix(in srgb,var(--c) 25%,transparent),0 25px 40px rgba(0,0,0,.5)}
.orb small{display:block;margin-top:12px;font:500 15px 'JetBrains Mono';letter-spacing:4px;color:var(--c);text-shadow:0 2px 10px rgba(0,0,0,.9)}.orb b{display:block;margin-top:2px;font:600 26px 'DM Sans';white-space:nowrap;text-shadow:0 2px 12px rgba(0,0,0,.8)}
"""
    rings = ''.join(f'<div class=ring style="top:{cy-ry*s:.0f}px;width:{2*rx*s:.0f}px;height:{2*ry*s:.0f}px;border:{1.5 if s<1 else 2}px solid rgba(56,217,236,{.10+.18*s:.2f});box-shadow:{"0 0 60px rgba(56,217,236,.25), inset 0 0 60px rgba(56,217,236,.15)" if s==1 else "none"}"></div>' for s in (.45, .72, 1, 1.22))
    body = f'''{bg(23)}<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div>
<div class=k style="position:absolute;left:80px;top:140px;color:#38d9ec">Hub de soluções</div>
<h1>{TIT}</h1><div class=sub>{SUB}</div>
<div class=stage>{rings}<svg style="position:absolute;inset:0" viewBox="0 0 1080 1350">{beams}</svg><div class=refl></div><div class=core>{LOGO}</div>{orbs}</div>
<div class=foot style="color:#c9cad2"><span>@dedikar.ia</span><span style="color:#38d9ec">Arraste →</span></div>'''
    return css, body

def capa_b():
    cards = [('com', 'Cliente novo atendido', 'agora'), ('rea', 'Cliente antigo voltou', '09:12'), ('ges', 'Caixa do dia fechado', '18:00'),
             ('int', 'Tarefas feitas pela equipe de IA', 'hoje'), ('tra', 'Plano de ação pronto', 'seg'), ('edu', 'Família atendida às 21h', '21:04')]
    cc = ''.join(f'''<div class=nt style="--c:{COR[k]};margin-left:{[0,40,10,50,20,44][i]}px"><div class=ic>{svg(k,'escuro',46)}</div><div><b>{t}</b><small>{NOME[k]}</small></div><em>{h}</em></div>''' for i, (k, t, h) in enumerate(cards))
    css = BASE + """body{background:linear-gradient(170deg,#0b1f3f 0%,#0a1428 45%,#07080d 100%);color:#f6f4ee}
h1{position:absolute;left:80px;right:80px;top:180px;font:600 80px/1.03 'Cormorant Garamond';letter-spacing:-1px}
h1 i{font-style:italic;color:#38d9ec}
.sub{position:absolute;left:80px;top:455px;font:500 30px 'DM Sans';color:#c9cad2}
.ze{position:absolute;left:-40px;bottom:120px;width:560px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))}
.lamp{position:absolute;left:40px;top:640px;width:520px;height:520px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,196,120,.20),transparent)}
.feed{position:absolute;right:56px;top:560px;width:570px;display:flex;flex-direction:column;gap:12px}
.nt{display:flex;align-items:center;gap:16px;padding:14px 20px;border-radius:22px;background:rgba(255,255,255,.07);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.14);box-shadow:0 18px 40px rgba(0,0,0,.35),inset 3px 0 0 var(--c)}
.nt .ic{width:60px;height:60px;border-radius:18px;display:flex;align-items:center;justify-content:center;background:rgba(7,8,13,.6);border:1px solid color-mix(in srgb,var(--c) 60%,transparent);flex-shrink:0}
.nt b{display:block;font:600 25px/1.2 'DM Sans'}.nt small{display:block;font:500 16px 'JetBrains Mono';letter-spacing:1px;color:var(--c);margin-top:4px}
.nt em{margin-left:auto;font:500 17px 'JetBrains Mono';font-style:normal;color:#9a9caa}
"""
    body = f'''<div class=glow style="width:700px;height:700px;right:-250px;top:500px;background:rgba(56,217,236,.12)"></div><div class=lamp></div>
<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div>
<div class=k style="position:absolute;left:80px;top:140px;color:#38d9ec">Hub de soluções</div>
<h1>{TIT}</h1><div class=sub>{SUB}</div>
<div class=ze>{ze('cz', olhos='abertos', boca='sorriso', celular=True, w=560)}</div>
<div class=feed>{cc}</div>
<div class=foot style="color:#c9cad2"><span>@dedikar.ia</span><span style="color:#38d9ec">Arraste →</span></div>'''
    return css, body

def capa_c():
    row = ''.join(f'<div class=sy><div class=st>{svg(k,"claro",60)}</div><div><small style="margin:0 0 2px">DEDIKAR</small><b>{CURTO[k]}</b></div></div>' for i, k in enumerate(KEYS))
    css = BASE + """body{background:#F2F5F9;color:#0a1b3a}
.lines{position:absolute;inset:0;opacity:.55}
.k2{position:absolute;left:80px;top:180px;font:500 22px 'JetBrains Mono';letter-spacing:5px;color:#0E6BB5}
h1{position:absolute;left:76px;right:70px;top:230px;font:600 128px/.98 'Cormorant Garamond';letter-spacing:-2px;color:#093779}
h1 i{font-style:italic;background:linear-gradient(100deg,#093779,#0E6BB5 50%,#1fb7cf);-webkit-background-clip:text;color:transparent;padding-right:.06em}
.rule{position:absolute;left:80px;right:80px;top:866px;height:1px;background:#c6d1e0}
.sub{position:absolute;left:80px;top:810px;font:500 30px 'DM Sans';color:#3a4a66}
.row{position:absolute;left:80px;right:80px;top:900px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.sy{background:#fff;border-radius:22px;padding:18px 10px 14px;display:flex;align-items:center;gap:14px;text-align:left;text-align:center;box-shadow:0 20px 40px rgba(9,55,121,.08),0 2px 6px rgba(9,55,121,.06)}
.st{display:flex;justify-content:center;flex-shrink:0}.sy b{display:block;font:600 21px/1.15 'DM Sans';color:#093779}.sy small{display:block;font:500 15px 'JetBrains Mono';color:#7a8aa6;margin-top:4px;letter-spacing:2px}
.brand span{color:#0E6BB5}.tile{box-shadow:0 6px 18px rgba(9,55,121,.15)}
"""
    lines = '<svg class=lines viewBox="0 0 1080 1350">' + ''.join(f'<path d="M{a} {b} L{c} {d}" stroke="#9fb4d1" stroke-width="1"/><circle cx="{c}" cy="{d}" r="3" fill="#9fb4d1"/>' for a, b, c, d in [(700, 90, 980, 260), (980, 260, 1040, 520), (860, 0, 980, 260), (600, 1250, 860, 1180), (860, 1180, 1080, 1260), (0, 1180, 200, 1260)]) + '</svg>'
    body = f'''{lines}<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div>
<div class=k2>HUB DE SOLUÇÕES · 2027</div><h1>{TIT}</h1><div class=sub>{SUB}</div><div class=rule></div>
<div class=row>{row}</div><div class=foot style="color:#3a4a66"><span>@dedikar.ia</span><span style="color:#0E6BB5">Arraste →</span></div>'''
    return css, body

async def run(out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for nome, fn in (('A_3d', capa_a), ('B_humanizado', capa_b), ('C_editorial', capa_c)):
            css, body = fn(); h = R/f'_capa_{nome}.html'
            h.write_text(f'<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>{body}</body></html>')
            await pg.goto(h.resolve().as_uri()); await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(out/f'capa_{nome}.jpg'), type='jpeg', quality=93)
        await b.close()

if __name__ == '__main__':
    asyncio.run(run(sys.argv[1]))
