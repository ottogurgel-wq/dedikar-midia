"""Hub de Soluções com 7 pilares (entra o Dedikar Food) · 9 slides 1080x1350, capa do destaque Food, capa do Hub e stories dos destaques.
Regras de 24/12: sem preço, sem "diagnóstico", CTA de reunião. Uso: python3 hub9.py <pasta de saída>"""
import sys, math, asyncio, pathlib
sys.path[:0] = ['/home/claude/dedikar-midia/gerador/reels', '/home/claude/dedikar-midia/gerador/premium']
import types
try: import seuze
except ImportError: sys.modules['seuze'] = types.SimpleNamespace(ze=None)
import hub8 as H, destaques as Q
from destaques_pilares import PCSS
from simbolos import svg, COR, KEYS, KEYS7
from base import R
from playwright.async_api import async_playwright
TEL = '/home/claude/dedikar-midia/marca/telas/food/'
for d, v in ((H.NOME, 'Food'), (H.PRE, 'DEDIKAR'), (H.VERBO, 'servir'), (Q.NOME, 'Food'), (Q.NOMEC, 'Food'), (Q.PRE, 'DEDIKAR'), (Q.VERBO, 'servir'), (Q.FRASE, 'Pedido, cozinha, caixa, estoque e contas')): d['foo'] = v
H.T = 9
_f = H.frame
MAPA = {1: 1, 2: 3, 3: 4, 4: 5, 5: 6, 6: 7, 7: 8, 8: 9, 20: 2}
H.frame = lambda i, k, body, tema='d', seed=7: _f(MAPA[i], k, body, tema, seed).replace('Converse com nossa equipe</span>', 'Agende uma reunião</span>')
def s1():
    H.KEYS = ['foo'] + KEYS
    cx, cy, rx, ry, ccy = 540, 868, 390, 285, 850
    orbs = lines = ''
    for j, k in enumerate(['foo', 'rea', 'ges', 'int', 'tra', 'edu', 'com']):
        a = 90 + j*360/7; x = cx + rx*math.cos(math.radians(a)); y = cy + ry*math.sin(math.radians(a))
        dep = (math.sin(math.radians(a)) + 1)/2; sc = 1.12 if k == 'foo' else .96; c = COR[k]
        d = math.hypot(x-cx, y-ccy); ux, uy = (x-cx)/d, (y-ccy)/d
        if k not in ('foo', 'int', 'tra'):
            x1, y1, x2, y2 = cx+ux*128, ccy+uy*128, x-ux*(70*sc+14), y-uy*(70*sc+14)
            lines += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="2 12"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="5" fill="{c}"/>'
        novo = '<u style="position:absolute;top:-4px;right:-38px;text-decoration:none;font:700 15px JetBrains Mono;letter-spacing:2px;background:#FF8A4C;color:#07080d;padding:6px 11px;border-radius:20px">NOVO</u>' if k == 'foo' else ''
        orbs += f'<div class="o" style="left:{x:.0f}px;top:{y :.0f}px;transform:translate(-50%,-50%) scale({sc:.2f});z-index:{int(dep*10)+2};--c:{c}"><div class=g style="position:relative">{svg(k, "escuro", 72)}{novo}</div><small>{H.PRE[k]}</small><b>{H.NOME[k]}</b><i>{H.VERBO[k]}</i></div>'
    H.KEYS = KEYS
    base = H.s1()
    ini, fim = base.index('<svg style="position:absolute;inset:0;z-index:1"'), base.index('<div class=foot>')
    novo = f'<svg style="position:absolute;inset:0;z-index:1" viewBox="0 0 1080 1350">{lines}</svg><div class=core style="top:830px;width:172px;height:172px">{H.LOGO.replace(">", " style=width:138px>")}</div>{orbs}'
    base = base[:ini] + novo + base[fim:]
    return base.replace('left:80px;top:470px', 'left:80px;top:384px').replace('Seis soluções. Uma nova forma', 'Sete soluções. Uma nova forma').replace('</style>\n<div class=k>', '.g{position:relative}.g u{position:absolute;top:-6px;right:-34px;text-decoration:none;font:700 15px "JetBrains Mono";letter-spacing:2px;background:#FF8A4C;color:#07080d;padding:6px 11px;border-radius:20px}</style>\n<div class=k>', 1)
def food():
    css = f"""<style>.jan{{position:absolute;left:0;right:0;top:6px;border-radius:26px;overflow:hidden;border:1.5px solid rgba(255,138,76,.55);background:#0c0f18;box-shadow:0 50px 90px rgba(0,0,0,.6),0 0 90px rgba(255,138,76,.28)}}
.jan .tb{{display:flex;gap:9px;align-items:center;padding:16px 22px;font:500 16px 'JetBrains Mono';color:#8b90a0;letter-spacing:1px;background:#141722}}.jan .tb i{{width:11px;height:11px;border-radius:50%;background:#2c3040}}.jan .im{{height:336px;overflow:hidden}}.jan img{{width:100%;display:block;margin-top:-205px}}
.ch{{position:absolute;left:0;right:0;top:424px;display:flex;flex-wrap:wrap;gap:12px}}.ch span{{font:600 25px 'DM Sans';padding:14px 22px;border-radius:40px;border:1px solid rgba(255,138,76,.5);background:rgba(255,138,76,.10)}}</style>"""
    chips = ''.join(f'<span>{x}</span>' for x in ['Pedidos', 'Cozinha', 'Mesas', 'Entrega', 'Caixa', 'Estoque', 'Contas', 'Contador'])
    return H.frame(20, 'foo', f'''{css}<div class=main>{H.cab('foo', selo='NOVO')}<h2 style="font-size:78px">Sua loja inteira. <i>Um só lugar.</i></h2>
<p class=sub>O sistema para hamburgueria, pizzaria, lanchonete e restaurante.</p>
<div class=vis><div class=jan><div class=tb><i></i><i></i><i></i>&nbsp;dedikar food · o dia da loja</div><div class=im><img src="{TEL}inicio.jpg"></div></div><div class=ch>{chips}</div></div>
<div class=nota>Loja de demonstração, com números fictícios.</div></div>''')
def rea(): return H.s3().replace('<div class=selo>EM LANÇAMENTO · 17/12</div>', '')
def cta():
    H.KEYS = ['com', 'rea', 'ges', 'int', 'tra', 'edu', 'foo']; h = H.s8(); H.KEYS = KEYS
    a, b = h.index('<div class=op>'), h.index('<div class=rw>')
    h = h[:a] + '<div class=op><div style="text-align:center"><small>45 MINUTOS · SEM CUSTO</small><b style="font-size:29px">Você conta onde trava. A gente mostra por onde começar.</b></div></div>' + h[b:]
    return h.replace('<div class=pill>Converse com nossa equipe</div>', '<div class=pill>Agende uma reunião</div>').replace('dedikaria.com.br · @dedikar.ia', 'dedikaria.com.br/reuniao')
SL = [s1, food, H.s2, rea, lambda: H.s4().replace('dezembro', 'janeiro'), lambda: H.s5().replace(' Núcleo de IA terceirizado em preparação.', ''), H.s6, H.s7, cta]
# ---- destaques
def capa_hub():
    o = Q.KEYS; h = Q.capa('hub'); a = h.index('<div class=ring></div>') + len('<div class=ring></div>'); b = h.index('<div class=core>')
    pts = ''.join(f'<i style="left:{540+300*math.cos(math.radians(g)):.0f}px;top:{540+300*math.sin(math.radians(g)):.0f}px;background:{COR[k]};box-shadow:0 0 26px {COR[k]}"></i>' for k, g in zip(KEYS7, [270 + i*360/7 for i in range(7)]))
    return h[:a] + pts + h[b:]
def st_hub():
    h = Q.hub1(); cx, cy, rad = 460, 470, 345; orbs = lines = ''
    for k, a in zip(['foo'] + KEYS, [270 + i*360/7 for i in range(7)]):
        x, y = cx+rad*math.cos(math.radians(a)), cy+rad*math.sin(math.radians(a)); c = COR[k]; ux, uy = (x-cx)/rad, (y-cy)/rad
        lines += f'<line x1="{cx+ux*128:.0f}" y1="{cy+uy*128:.0f}" x2="{x-ux*84:.0f}" y2="{y-uy*84:.0f}" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="2 12"></line>'
        orbs += f'<div class=n style="left:{x:.0f}px;top:{y:.0f}px;--c:{c}"><div class=g>{svg(k, "escuro", 70)}</div><b>{Q.NOME[k]}</b></div>'
    a = h.index('<div class=orbita>'); b = h.index('<div class=foot>')
    return (h[:a] + f'<div class=orbita><svg style="position:absolute;inset:0;overflow:visible" width="920" height="960">{lines}</svg><div class=core>{Q.LOGO}</div>{orbs}</div></div>' + h[b:]).replace('Seis soluções.', 'Sete soluções.')
C = COR['foo']
def cab(): return f'<div class=hdp><div class=o>{svg("foo", "escuro", 88)}</div><div><small>DEDIKAR</small><b>Food</b></div></div>'
def st1():
    return Q.story(601, C, 'DEDIKAR FOOD', f'''{PCSS}<style>.tl{{border-radius:28px;overflow:hidden;border:1.5px solid rgba(255,138,76,.55);box-shadow:0 0 90px rgba(255,138,76,.25);height:620px}}.tl img{{width:100%;display:block;margin-top:-205px}}</style>{cab()}<h2>Sua loja inteira. <i>Um só lugar.</i></h2>
<p class=sub>Pedido, cozinha, mesas, entrega, caixa, estoque e contas na mesma tela.</p><div class=tl><img src="{TEL}inicio.jpg"></div><div class=nota>Loja de demonstração, com números fictícios.</div>''', 'Toque para avançar →')
def st2():
    it = [('Vender', 'WhatsApp com agente de IA, salão, QR na mesa e entrega'), ('Produzir', 'Cozinha com o tempo contando em cada pedido'), ('Controlar', 'Caixa, estoque, compras e contas a pagar'), ('Decidir', 'Lucro por produto, relatórios e pacote do contador')]
    return Q.story(607, C, 'DEDIKAR FOOD', f'{PCSS}<style>.st{{padding:26px 34px!important}}.main{{gap:26px!important}}</style>{cab()}<h2>Do pedido <i>ao resultado.</i></h2>' + ''.join(f'<div class="gc st"><div class=nn>{i+1}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(it)), 'Toque para avançar →')
def st3():
    return Q.story(613, C, 'DEDIKAR FOOD', f'{PCSS}<div style="flex:1"></div>{cab()}<div class=k>Demonstrações abertas</div><h1>Veja a sua loja <i>funcionando assim.</i></h1><p class=sub>Na sua loja ou online. Você traz o problema, <b>a gente mostra na tela.</b></p><div class=cta>Agende a sua · link na bio</div><div style="flex:1"></div>', 'dedikaria.com.br/food')
async def run(out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    P = [(f'hub7_{i}', f, 1350) for i, f in enumerate(SL, 1)] + [('capa_destaque_food', lambda: Q.capa('foo'), 1080), ('capa_destaque_hub', capa_hub, 1080), ('story_hub_7', st_hub, 1920), ('story_food_1', st1, 1920), ('story_food_2', st2, 1920), ('story_food_3', st3, 1920)]
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page()
        for n, f, h in P:
            await pg.set_viewport_size({'width': 1080, 'height': h}); q = R/f'_h9_{n}.html'; q.write_text(f()); await pg.goto(q.resolve().as_uri()); await pg.wait_for_timeout(450)
            await pg.screenshot(path=str(out/f'{n}.jpg'), type='jpeg', quality=93)
        await b.close()
if __name__ == '__main__': asyncio.run(run(sys.argv[1]))
