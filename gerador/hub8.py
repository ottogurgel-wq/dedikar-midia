"""Hub de Soluções · Premium 2027 · 8 slides (1080x1350) + 2 peças extras para a prévia do feed."""
import sys, math, asyncio, pathlib
sys.path.insert(0, '/home/claude/reels')
from playwright.async_api import async_playwright
from base import FONTS, bg, R
from simbolos import svg, KEYS, COR
from seuze import ze

T = 8
LOGO = '<img src="logo.png">'
NOME = {'com': 'Comercial', 'rea': 'Reativa', 'ges': 'Gestão', 'int': 'Intelligence', 'tra': 'Inteligente', 'edu': 'Educação'}
PRE = {k: 'DEDIKAR' for k in KEYS}; PRE['tra'] = 'TRANSFORMAÇÃO'
VERBO = {'com': 'vender', 'rea': 'recuperar', 'ges': 'controlar', 'int': 'automatizar', 'tra': 'evoluir', 'edu': 'desenvolver'}
CSS = FONTS + """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:'DM Sans';font-variant-numeric:lining-nums}
body.d{background:radial-gradient(110% 70% at 85% 8%,color-mix(in srgb,var(--c) 20%,#07080d) 0%,#07080d 58%);color:#f6f4ee}
body.l{background:linear-gradient(170deg,#ffffff 0%,#EEF2F8 60%,#E6ECF5 100%);color:#0a1b3a}
body.m{background:radial-gradient(95% 60% at 88% 0%,color-mix(in srgb,var(--c) 34%,#1b4b90) 0%,transparent 70%),linear-gradient(165deg,#1d4f97 0%,#113270 42%,#0a1a3d 100%);color:#f6f4ee}
body.m canvas{opacity:.4}
canvas{position:absolute;inset:0;opacity:.55}.glow{display:none}
.br{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:16px;z-index:5}
.tile{width:54px;height:54px;background:#fff;border-radius:14px;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(9,55,121,.18)}.tile img{width:46px}
.brand{font:600 34px 'Cormorant Garamond'}.brand span{color:#38d9ec}body.l .brand span{color:#0E6BB5}
.cnt{position:absolute;right:80px;top:86px;font:500 22px 'JetBrains Mono';letter-spacing:2px;opacity:.7;z-index:5}
.foot{position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;font:500 22px 'JetBrains Mono';z-index:5}
.foot span:last-child{color:var(--c)}body.l .foot span:last-child{color:#0E6BB5}
.main{position:absolute;left:80px;right:80px;top:176px;bottom:130px;display:flex;flex-direction:column;gap:24px;z-index:4}
.pil{display:flex;align-items:center;gap:22px}
.orb{width:108px;height:108px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;
background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.22),rgba(255,255,255,.04) 45%,rgba(10,20,40,.85) 75%);
border:1.5px solid color-mix(in srgb,var(--c) 70%,transparent);box-shadow:0 0 50px color-mix(in srgb,var(--c) 45%,transparent),inset 0 0 26px color-mix(in srgb,var(--c) 25%,transparent)}
body.l .orb{background:#fff;border:0;box-shadow:0 18px 40px rgba(9,55,121,.16),0 0 0 6px color-mix(in srgb,var(--c) 22%,transparent)}
.pn small{display:block;font:500 17px 'JetBrains Mono';letter-spacing:5px;color:var(--c)}body.l .pn small{color:#0E6BB5}
.pn b{display:block;font:600 46px/1.05 'DM Sans'}
.vb{margin-left:auto;font:500 18px 'JetBrains Mono';letter-spacing:3px;text-transform:uppercase;padding:10px 18px;border-radius:40px;border:1px solid color-mix(in srgb,var(--c) 60%,transparent);color:var(--c);white-space:nowrap}
body.l .vb{color:#093779;border-color:#b9c7dc;background:#fff}
.selo{align-self:flex-start;font:700 17px 'JetBrains Mono';letter-spacing:3px;padding:9px 16px;border-radius:8px;background:var(--c);color:#07080d}
h2{font:600 72px/1.04 'Cormorant Garamond';letter-spacing:-.8px}
h2 i{font-style:italic;background:linear-gradient(100deg,var(--c),#7aa2ff 70%);-webkit-background-clip:text;color:transparent;padding-right:.06em}
body.l h2{color:#093779}body.l h2 i{background:linear-gradient(100deg,#0E6BB5,var(--c2,#1fb7cf));-webkit-background-clip:text}
p.sub{font:400 31px/1.38 'DM Sans';color:#c9cad2}body.l p.sub{color:#3a4a66}
.vis{flex:1;position:relative;min-height:0}
.nota{font:500 16px 'JetBrains Mono';letter-spacing:1px;opacity:.55}
.gc{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:22px;box-shadow:0 24px 50px rgba(0,0,0,.4),inset 3px 0 0 var(--c)}
.gc small{display:block;font:500 16px 'JetBrains Mono';letter-spacing:2px;color:var(--c);text-transform:uppercase}
.gc b{display:block;font:600 28px/1.2 'DM Sans';margin-top:4px}
.gc em{font:500 17px 'JetBrains Mono';font-style:normal;margin-left:auto;padding:7px 14px;border-radius:30px;background:color-mix(in srgb,var(--c) 16%,transparent);color:var(--c);white-space:nowrap}
"""

def frame(i, k, body, tema='d', seed=7):
    c = COR[k] if k else '#38D9EC'
    fundo = bg(seed + i*31) if tema != 'l' else '<svg style="position:absolute;inset:0;opacity:.5" viewBox="0 0 1080 1350">' + ''.join(f'<path d="M{a} {b}L{c2} {d}" stroke="#9fb4d1" stroke-width="1"/><circle cx="{c2}" cy="{d}" r="3" fill="#9fb4d1"/>' for a, b, c2, d in [(720, 60, 990, 230), (990, 230, 1050, 470), (880, 0, 990, 230), (0, 1150, 210, 1250), (210, 1250, 420, 1350), (820, 1260, 1080, 1190)]) + '</svg>'
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body class={tema} style="--c:{c}">{fundo}
<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div><div class=cnt>{i}/{T}</div>
{body}<div class=foot><span>@dedikar.ia</span><span>{"Converse com nossa equipe" if i == T else "Arraste →"}</span></div></body></html>'''

def cab(k, tema='d', selo=''):
    return f'''<div class=pil><div class=orb>{svg(k, 'claro' if tema == 'l' else 'escuro', 62)}</div><div class=pn><small>{PRE[k]}</small><b>{NOME[k]}</b></div><div class=vb>{VERBO[k]}</div></div>{f"<div class=selo>{selo}</div>" if selo else ""}'''

# ---------- 1 · capa
def s1():
    cx, cy, rx, ry, ccy = 540, 960, 405, 185, 860
    angs = [60, 120, 180, 240, 300, 0]
    orbs = lines = ''
    for k, a in zip(KEYS, angs):
        x = cx + rx*math.cos(math.radians(a)); y = cy + ry*math.sin(math.radians(a))
        dep = (math.sin(math.radians(a)) + 1)/2; sc = .84 + .30*dep; c = COR[k]
        d = math.hypot(x-cx, y-ccy); ux, uy = (x-cx)/d, (y-ccy)/d
        x1, y1 = cx + ux*128, ccy + uy*128; x2, y2 = x - ux*(70*sc + 14), y - uy*(70*sc + 14)
        lines += f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="2 12" opacity=".95"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="5" fill="{c}"/>'
        orbs += f'''<div class=o style="left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%) scale({sc:.2f});z-index:{int(dep*10)+2};--c:{c}"><div class=g>{svg(k, 'escuro', 72)}</div><small>{PRE[k]}</small><b>{NOME[k]}</b><i>{VERBO[k]}</i></div>'''
    rings = ''.join(f'<div class=ring style="top:{cy-ry*s:.0f}px;width:{2*rx*s:.0f}px;height:{2*ry*s:.0f}px;border:1.5px solid rgba(56,217,236,{.08+.14*s:.2f})"></div>' for s in (.5, .78, 1.06, 1.3))
    css = """<style>
h1{position:absolute;left:80px;right:70px;top:172px;font:600 88px/1.02 'Cormorant Garamond';letter-spacing:-1px;z-index:4}
h1 i{font-style:italic;background:linear-gradient(100deg,#38d9ec,#7aa2ff 45%,#b48cff 75%);-webkit-background-clip:text;color:transparent;padding-right:.06em}
.k{position:absolute;left:80px;top:140px;font:500 21px 'JetBrains Mono';letter-spacing:5px;color:#38d9ec;z-index:4}
.s{position:absolute;left:80px;top:470px;font:500 31px 'DM Sans';color:#c9cad2;z-index:4}
.ring{position:absolute;left:50%;border-radius:50%;transform:translateX(-50%)}
.core{position:absolute;left:540px;top:860px;transform:translate(-50%,-50%);width:196px;height:196px;border-radius:50px;background:linear-gradient(160deg,#fff,#dfe8f5);display:flex;align-items:center;justify-content:center;z-index:8;
box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 0 14px rgba(56,217,236,.14),0 0 140px rgba(56,217,236,.7),inset 0 -8px 18px rgba(10,57,121,.18)}.core img{width:158px}
.refl{position:absolute;left:540px;top:1020px;width:230px;height:40px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(56,217,236,.5),transparent);filter:blur(6px)}
.o{position:absolute;text-align:center;width:260px}
.g{width:136px;height:136px;margin:0 auto;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.24),rgba(255,255,255,.05) 45%,#0a1428 78%);
border:1.5px solid color-mix(in srgb,var(--c) 75%,transparent);box-shadow:0 0 50px color-mix(in srgb,var(--c) 45%,transparent),inset 0 0 30px color-mix(in srgb,var(--c) 25%,transparent),0 25px 40px rgba(0,0,0,.5)}
.o small{display:block;margin-top:10px;font:500 14px 'JetBrains Mono';letter-spacing:4px;color:var(--c)}
.o b{display:block;font:600 27px 'DM Sans';margin-top:1px;text-shadow:0 2px 12px rgba(0,0,0,.9)}
.o i{display:block;font:500 15px 'JetBrains Mono';font-style:normal;letter-spacing:2px;text-transform:uppercase;color:#aeb2c0;margin-top:2px}
</style>"""
    body = f'''{css}<div class=k>HUB DE SOLUÇÕES</div><h1>Venda mais. Reduza custos. <i>Recupere seu tempo.</i></h1>
<div class=s>Seis soluções. Uma nova forma de gerir sua empresa.</div>
{rings}<svg style="position:absolute;inset:0;z-index:1" viewBox="0 0 1080 1350">{lines}</svg><div class=refl></div><div class=core>{LOGO}</div>{orbs}'''
    return frame(1, None, body)

# ---------- 2 · Comercial
def s2():
    st = [('Prospecção · Orion', '38 empresas do seu segmento encontradas', 'hoje'),
          ('Atendimento · agente no WhatsApp', '"Olá! Posso ajudar com o seu orçamento?"', 'respondido'),
          ('Acompanhamento · CRM', 'Proposta enviada · retorno marcado', 'em andamento'),
          ('Agendamento', 'Reunião confirmada · terça, 9h', 'convite enviado')]
    rows = ''.join(f'<div class="gc stp"><div class=nb>{i+1}</div><div><small>{a}</small><b>{b}</b></div><em>{c}</em></div>' for i, (a, b, c) in enumerate(st))
    css = """<style>.fl{position:relative;display:flex;flex-direction:column;gap:26px;padding-left:78px;transform:perspective(1500px) rotateY(-9deg) rotateX(2deg);transform-origin:left center;margin-top:6px}
.fl:before{content:'';position:absolute;left:27px;top:30px;bottom:30px;border-left:3px dashed var(--c);opacity:.7}
.stp{position:relative;display:flex;align-items:center;gap:18px;padding:32px 28px}.stp b{font-size:32px}.stp small{font-size:17px}.stp em{font-size:18px}
.nb{position:absolute;left:-78px;width:56px;height:56px;border-radius:50%;border:2px solid var(--c);background:#07101c;display:flex;align-items:center;justify-content:center;font:700 22px 'JetBrains Mono';color:var(--c);box-shadow:0 0 24px color-mix(in srgb,var(--c) 50%,transparent)}</style>"""
    return frame(2, 'com', f'''{css}<div class=main>{cab('com')}<h2>Mais oportunidades. <i>Mais vendas.</i></h2>
<p class=sub>Encontre, atenda e acompanhe seus potenciais clientes com ferramentas inteligentes.</p>
<div class=vis><div class=fl>{rows}</div></div><div class=nota>Demonstração com dados fictícios.</div></div>''')

# ---------- 3 · Reativa
def s3():
    it = [('Manutenção vencida há 7 meses', 'mensagem pronta'), ('Orçamento parado desde agosto', 'aguardando sua aprovação'), ('Contrato terminando em janeiro', 'na fila de contato')]
    rows = ''.join(f'<div class="gc r" style="margin-left:{i*36}px"><div><small>Clima Horizonte · carteira</small><b>{a}</b></div><em>{b}</em></div>' for i, (a, b) in enumerate(it))
    css = """<style>.ghost{position:absolute;right:-190px;top:40px;opacity:.07}.r{display:flex;align-items:center;gap:16px;padding:22px 26px;margin-bottom:14px;width:800px;position:relative}.r b{font-size:31px}
.win{margin-left:108px;width:812px;display:flex;align-items:center;gap:18px;padding:26px 28px;position:relative;border-radius:22px;background:linear-gradient(90deg,color-mix(in srgb,var(--c) 26%,#07080d),color-mix(in srgb,var(--c) 8%,#07080d));border:2px solid var(--c);box-shadow:0 0 60px color-mix(in srgb,var(--c) 35%,transparent)}
.win b{font:600 31px 'DM Sans'}.win span{margin-left:auto;font:700 20px 'JetBrains Mono';color:var(--c);letter-spacing:1px}</style>"""
    return frame(3, 'rea', f'''{css}<div class=main>{cab('rea', selo='EM LANÇAMENTO · 17/12')}<h2 style="font-size:66px">Sua próxima venda pode estar na sua <i>carteira de clientes.</i></h2>
<p class=sub>Identifique clientes inativos, orçamentos esquecidos e oportunidades de recuperação de receita.</p>
<div class=vis><div class=ghost>{svg('rea', 'escuro', 560)}</div>{rows}<div class=win>{svg('rea', 'escuro', 46)}<b>Cliente voltou · serviço agendado</b><span>+ RECEITA</span></div></div>
<div class=nota>Simulação com empresa fictícia. Sem garantia de resultado.</div></div>''')

# ---------- 4 · Gestão (claro)
def s4():
    bars = ''.join(f'<rect x="{20+i*62}" y="{170-h}" width="40" height="{h}" rx="7" fill="url(#gb)"/>' for i, h in enumerate([58, 84, 70, 106, 96, 128, 118, 150]))
    css = """<style>.pan{position:absolute;left:20px;right:0;top:24px;background:linear-gradient(180deg,#ffffff,#EAF1FA);border-radius:28px;padding:24px 28px 20px;box-shadow:0 60px 110px rgba(0,0,0,.5),0 0 90px rgba(100,157,255,.35);transform:perspective(1500px) rotateY(-13deg) rotateX(5deg);transform-origin:right center}
.tb{display:flex;align-items:center;gap:9px;font:500 17px 'JetBrains Mono';color:#7a8aa6;letter-spacing:1px;margin-bottom:18px}.tb i{width:11px;height:11px;border-radius:50%;background:#d5dde9}.tb span{margin-left:auto;color:#0E6BB5}
.kp{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.kp div{background:#F2F5F9;border-radius:16px;padding:22px 20px}
.kp small{font:500 15px 'JetBrains Mono';letter-spacing:2px;color:#7a8aa6}.kp b{display:block;font:600 50px 'Cormorant Garamond';color:#093779;margin-top:2px}.kp u{text-decoration:none;font:600 15px 'DM Sans';color:#1a9b6c}
</style>"""
    return frame(4, 'ges', f'''{css}<div class=main>{cab('ges', 'm')}<h2>Menos achismo. <i>Mais controle.</i></h2>
<p class=sub>Financeiro, caixa e indicadores em uma visão integrada do negócio.</p>
<div class=vis><div class=pan><div class=tb><i></i><i></i><i></i>&nbsp;Painel financeiro · dezembro<span>● atualizado hoje</span></div>
<div class=kp><div><small>ENTRADAS</small><b>R$ 48.200</b><u>▲ 12% no mês</u></div><div><small>A PAGAR</small><b>R$ 12.940</b><u style="color:#7a8aa6">7 contas</u></div><div><small>CAIXA</small><b>R$ 35.260</b><u>▲ positivo</u></div></div>
<svg viewBox="0 0 520 190" style="width:100%;margin-top:30px"><defs><linearGradient id=gb x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#649DFF"/><stop offset=1 stop-color="#cfe0ff"/></linearGradient></defs>
<path d="M0 170H520" stroke="#e1e8f2"/>{bars}<path d="M40 100L102 78 164 90 226 56 288 64 350 34 412 42 474 14" fill="none" stroke="#093779" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="474" cy="14" r="7" fill="#093779"/></svg></div></div>
<div class=nota>Painel de demonstração com dados fictícios.</div></div>''', 'm')

# ---------- 5 · Intelligence
def s5():
    G = {'adm': '<path d="M8 4h10l4 4v16H8z M11 13h8M11 17h8M11 21h5" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
         'fin': '<circle cx="14" cy="14" r="10" fill="none" stroke="#fff" stroke-width="2"/><path d="M14 8v12M17 11h-4.5a2 2 0 0 0 0 4h3a2 2 0 0 1 0 4H11" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>',
         'com': '<path d="M5 6h18l-7 8v7l-4 2v-9z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>',
         'ate': '<path d="M5 6h18v13H13l-5 4v-4H5z" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/><path d="M10 12h8" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'}
    ag = [('adm', 'Administrativo', 'organiza rotinas e documentos', 0, 0), ('fin', 'Financeiro', 'acompanha contas e prazos', 520, 0),
          ('com', 'Comercial', 'apoia propostas e retornos', 0, 360), ('ate', 'Atendimento', 'responde e encaminha clientes', 520, 360)]
    cards = ''.join(f'<div class="gc ag" style="left:{x}px;top:{y}px"><div class=av><svg viewBox="0 0 28 28" width=46 height=46>{G[k]}</svg></div><div><small>AGENTE</small><b>{n}</b><span>{d}</span></div></div>' for k, n, d, x, y in ag)
    ln = ''.join(f'<line x1="460" y1="250" x2="{x}" y2="{y}" stroke="#B29AFF" stroke-width="3" stroke-dasharray="2 11" stroke-linecap="round"/>' for x, y in [(300, 135), (620, 135), (300, 365), (620, 365)])
    css = """<style>.ag{position:absolute;width:400px;padding:22px;display:flex;gap:16px;align-items:center;box-shadow:0 24px 50px rgba(0,0,0,.4),inset 0 3px 0 var(--c)}
.av{width:78px;height:78px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#d6c8ff,#7a5cf0 70%);box-shadow:0 0 30px rgba(178,154,255,.6)}
.ag span{display:block;font:400 21px/1.25 'DM Sans';color:#c9cad2;margin-top:4px}
.nuc{position:absolute;left:460px;top:250px;transform:translate(-50%,-50%);width:170px;height:170px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.25),#150f2e 75%);border:2px solid #B29AFF;box-shadow:0 0 90px rgba(178,154,255,.7),inset 0 0 40px rgba(178,154,255,.35)}
.reg{position:absolute;left:0;right:0;top:500px;text-align:center;font:500 27px 'DM Sans';color:#e6e0ff}</style>"""
    return frame(5, 'int', f'''{css}<div class=main>{cab('int', selo='EM PREPARAÇÃO')}<h2>Seu próprio <i>departamento de IA.</i></h2>
<p class=sub>Uma equipe digital para apoiar e automatizar suas rotinas empresariais.</p>
<div class=vis><svg style="position:absolute;left:0;top:0" width=920 height=500>{ln}</svg>{cards}<div class=nuc>{svg('int', 'escuro', 92)}</div>
<div class=reg>Você aprova. A equipe digital executa.</div></div></div>''')

# ---------- 6 · Transformação
def s6():
    et = [('Entender', 'Ouvimos a operação e mapeamos onde ela trava.'), ('Planejar', 'Prioridades claras e um plano possível.'),
          ('Implantar', 'A mesma equipe coloca a solução para rodar.'), ('Acompanhar', 'Medimos o resultado e ajustamos a rota.')]
    P = [(400, 80), (520, 235), (400, 390), (520, 545)]
    path = f'M{P[0][0]} {P[0][1]} ' + ' '.join(f'C{P[i][0]} {P[i][1]+70} {P[i+1][0]} {P[i+1][1]-70} {P[i+1][0]} {P[i+1][1]}' for i in range(3))
    nodes = ''.join(f'<div class=nd style="left:{x}px;top:{y}px">{i+1}</div>' for i, (x, y) in enumerate(P))
    cards = ''.join(f'<div class="et {"L" if i%2==0 else "Rr"}" style="top:{y-62}px"><b>{t}</b><span>{d}</span></div>' for i, ((t, d), (x, y)) in enumerate(zip(et, P)))
    css = """<style>.nd{position:absolute;transform:translate(-50%,-50%);width:66px;height:66px;border-radius:50%;background:#12100a;border:2.5px solid var(--c);display:flex;align-items:center;justify-content:center;font:700 26px 'JetBrains Mono';color:var(--c);box-shadow:0 0 40px color-mix(in srgb,var(--c) 55%,transparent)}
.et{position:absolute;width:330px}.et.L{left:0;text-align:right}.et.Rr{left:590px}
.et b{display:block;font:600 48px 'Cormorant Garamond';color:var(--c)}.et span{display:block;font:400 26px/1.3 'DM Sans';color:#d6d7de;margin-top:2px}</style>"""
    return frame(6, 'tra', f'''{css}<div class=main>{cab('tra')}<h2 style="font-size:66px">Não vendemos apenas tecnologia. <i>Transformamos negócios.</i></h2>
<p class=sub>Entendemos seus desafios, planejamos, implantamos e acompanhamos soluções.</p>
<div class=vis><svg style="position:absolute;left:0;top:0" width=920 height=640><path d="{path}" fill="none" stroke="{COR['tra']}" stroke-width="3.5" stroke-dasharray="2 12" stroke-linecap="round"/></svg>{nodes}{cards}</div></div>''')

# ---------- 7 · Educação (claro)
def s7():
    fr = [('Consultoria', 'Apoio à gestão e ao projeto pedagógico.'), ('Automação', 'Menos tarefa manual na rotina da escola.'),
          ('Financeiro', 'Visão clara de receitas, contas e caixa.'), ('Marketing', 'Comunicação com as famílias e captação.')]
    cards = ''.join(f'<div class=fc><i>0{i+1}</i><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(fr))
    css = """<style>.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;position:relative;z-index:2}
.fc{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.18);border-radius:24px;padding:36px 30px 34px;box-shadow:0 26px 50px rgba(0,0,0,.35),inset 0 4px 0 #F19EAF}
.fc i{font:700 18px 'JetBrains Mono';font-style:normal;color:#F19EAF;letter-spacing:2px}.fc b{display:block;font:600 46px 'Cormorant Garamond';color:#fff;margin-top:6px}
.fc span{display:block;font:400 27px/1.3 'DM Sans';color:#d9deea;margin-top:4px}.gh{position:absolute;right:-150px;bottom:-190px;opacity:.07;z-index:1}
.pq{font:500 26px 'DM Sans';color:#e6e9f2;border-left:4px solid #F19EAF;padding-left:18px;margin-top:34px;position:relative;z-index:2}</style>"""
    return frame(7, 'edu', f'''{css}<div class=main style="--c2:#E0768E">{cab('edu', 'm')}<h2 style="font-size:64px">O futuro da educação começa com uma <i>gestão inteligente.</i></h2>
<p class=sub>Unimos desenvolvimento pedagógico, gestão educacional e tecnologia para transformar instituições de ensino.</p>
<div class=vis><div class=gh>{svg('edu', 'escuro', 520)}</div><div class=grid>{cards}</div><div class=pq>Para proprietários, diretores e coordenadores de instituições de ensino.</div></div></div>''', 'm')

# ---------- 8 · CTA
def s8():
    row = ''.join(f'<div class=mi style="--c:{COR[k]}">{svg(k, "escuro", 44)}</div>' for k in KEYS)
    css = """<style>.ct{position:absolute;left:80px;right:80px;top:190px;text-align:center;z-index:4}
.core{width:150px;height:150px;margin:0 auto 34px;border-radius:40px;background:linear-gradient(160deg,#fff,#dfe8f5);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 12px rgba(56,217,236,.14),0 0 120px rgba(56,217,236,.7)}.core img{width:120px}
.ct h2{font-size:80px}.ct p{font:400 32px/1.4 'DM Sans';color:#c9cad2;margin-top:22px}
.pill{display:inline-block;margin-top:40px;background:#38d9ec;color:#07080d;border-radius:80px;padding:28px 60px;font:700 40px 'DM Sans';box-shadow:0 0 80px rgba(56,217,236,.55)}
.op{display:flex;gap:16px;margin-top:40px;text-align:left}.op div{flex:1;border:1px solid rgba(255,255,255,.14);background:rgba(255,255,255,.05);border-radius:20px;padding:20px 22px}
.op small{font:500 16px 'JetBrains Mono';letter-spacing:2px;color:#38d9ec}.op b{display:block;font:600 25px/1.2 'DM Sans';margin-top:6px}
.rw{display:flex;justify-content:center;gap:16px;margin-top:38px}.mi{width:74px;height:74px;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1.5px solid color-mix(in srgb,var(--c) 70%,transparent);background:rgba(10,20,40,.7);box-shadow:0 0 24px color-mix(in srgb,var(--c) 40%,transparent)}
.url{margin-top:30px;font:500 26px 'JetBrains Mono';letter-spacing:3px;color:#f6f4ee}</style>"""
    return frame(8, None, f'''{css}<div class=ct><div class=core>{LOGO}</div><h2>O próximo nível da sua organização <i>começa aqui.</i></h2>
<p>Conte seu desafio. Conheça nossas soluções. Descubra novas possibilidades.</p><div class=pill>Converse com nossa equipe</div>
<div class=op><div><small>15 MIN · ONLINE</small><b>Apresentação comercial</b></div><div><small>45 MIN · COM PLANO DE AÇÃO</small><b>Diagnóstico Transformação Inteligente</b></div></div>
<div class=rw>{row}</div><div class=url>dedikaria.com.br · @dedikar.ia</div></div>''')


def s5():
    ag = ['Atendimento', 'Comercial', 'Financeiro', 'Administrativo']
    sil = '<svg viewBox="0 0 120 150" width="176"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e2ff"/><stop offset="1" stop-color="#38d9ec"/></linearGradient></defs><circle cx="60" cy="46" r="24" fill="none" stroke="url(#sg)" stroke-width="3.5"/><path d="M14 142c2-34 20-52 46-52s44 18 46 52" fill="none" stroke="url(#sg)" stroke-width="3.5" stroke-linecap="round"/><path d="M33 46a27 27 0 0 1 54 0" fill="none" stroke="#38d9ec" stroke-width="3" stroke-linecap="round"/><rect x="28" y="42" width="8" height="15" rx="4" fill="#38d9ec"/><rect x="84" y="42" width="8" height="15" rx="4" fill="#38d9ec"/><path d="M88 57c0 12-10 16-20 16" fill="none" stroke="#38d9ec" stroke-width="2.5" stroke-linecap="round"/><circle cx="66" cy="73" r="3.5" fill="#38d9ec"/></svg>'
    rot = [16, 6, -6, -16]
    pn = ''.join(f'<div class=hp style="transform:rotateY({r}deg) translateZ({0 if abs(r)>10 else 30}px)"><div class=hd><i></i>AGENTE · ONLINE</div>{sil}<div class=bars><u style="width:78%"></u><u style="width:54%"></u><u style="width:66%"></u></div><b>{n}</b></div>' for n, r in zip(ag, rot))
    css = """<style>.sala{display:flex;gap:16px;perspective:1300px;position:relative;padding-bottom:40px}
.hp{flex:1;border-radius:18px;padding:24px 10px 26px;text-align:center;border:1.5px solid rgba(178,154,255,.85);background:linear-gradient(180deg,rgba(178,154,255,.26),rgba(56,217,236,.07) 70%,rgba(10,20,40,.4));
box-shadow:0 0 50px rgba(178,154,255,.45),inset 0 0 40px rgba(56,217,236,.16),0 40px 50px rgba(0,0,0,.5)}
.hd{font:500 12px 'JetBrains Mono';letter-spacing:2px;color:#cfc3ff;margin-bottom:8px}.hd i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#43dfaf;box-shadow:0 0 10px #43dfaf;margin-right:6px}
.bars{margin:18px 18px 20px;display:flex;flex-direction:column;gap:7px}.bars u{display:block;height:5px;border-radius:5px;background:linear-gradient(90deg,#B29AFF,#38d9ec);text-decoration:none}
.hp b{font:600 27px 'DM Sans'}
.piso{position:absolute;left:-40px;right:-40px;bottom:-6px;height:70px;background:radial-gradient(60% 100% at 50% 0,rgba(178,154,255,.45),transparent);filter:blur(10px)}
.mais{display:flex;gap:14px;margin-top:26px}.mais div{flex:1;display:flex;align-items:center;gap:14px;padding:26px 24px;border-radius:18px;border:1px solid rgba(178,154,255,.5);background:rgba(178,154,255,.10);font:600 25px 'DM Sans'}
.mais i{width:14px;height:14px;border-radius:50%;background:#B29AFF;box-shadow:0 0 14px #B29AFF;flex-shrink:0}</style>"""
    return frame(5, 'int', f"""{css}<div class=main>{cab('int')}<h2>Imagine ter seu próprio <i>departamento de IA.</i></h2>
<p class=sub>Agentes inteligentes e automações para transformar a rotina da sua organização.</p>
<div class=vis><div class=sala>{pn}<div class=piso></div></div><div class=mais><div><i></i>Automação de processos</div><div><i></i>Assistentes personalizados</div></div></div>
<div class=nota>Agentes e automações sob projeto. Núcleo de IA terceirizado em preparação.</div></div>""")

# ---------- extras só para a prévia do feed
def x_alerta():
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{CSS}h1{{position:absolute;left:80px;right:80px;top:330px;font:600 118px/1 'Cormorant Garamond';letter-spacing:-2px;color:#fff}}h1 i{{font-style:italic;color:#38d9ec}}
.k{{position:absolute;left:80px;top:250px;font:700 22px 'JetBrains Mono';letter-spacing:5px;color:#07080d;background:#38d9ec;padding:10px 18px;border-radius:8px}}</style></head><body class=m style="--c:#38D9EC">
<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div><div class=k>ALERTA AO EMPRESÁRIO</div>
<h1>Sua empresa tem 7 planilhas. <i>E nenhuma resposta.</i></h1><div class=foot><span>@dedikar.ia</span><span>Arraste →</span></div></body></html>'''

def x_ze():
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{CSS}body{{background:linear-gradient(170deg,#0b1f3f,#07080d)!important}}h1{{position:absolute;left:80px;right:80px;top:210px;font:600 84px/1.03 'Cormorant Garamond'}}h1 i{{font-style:italic;color:#38d9ec}}
.k{{position:absolute;left:80px;top:160px;font:500 21px 'JetBrains Mono';letter-spacing:5px;color:#38d9ec}}.z{{position:absolute;left:200px;bottom:90px}}</style></head><body class=d style="--c:#38D9EC">
<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div><div class=k>SEU ZÉ, O EMPRESÁRIO</div>
<h1>O jantar esfriou. <i>O WhatsApp, não.</i></h1><div class=z>{ze('xz', olhos='abertos', boca='neutra', celular=True, w=680)}</div></body></html>'''

async def run(out):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    pcs = [(f'hub_{i}', f) for i, f in enumerate([s1, s2, s3, s4, s5, s6, s7, s8], 1)] + [('x_alerta', x_alerta), ('x_ze', x_ze)]
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for n, f in pcs:
            h = R/f'_h8_{n}.html'; h.write_text(f()); await pg.goto(h.resolve().as_uri()); await pg.wait_for_timeout(450)
            await pg.screenshot(path=str(out/f'{n}.jpg'), type='jpeg', quality=93)
        await b.close()

if __name__ == '__main__':
    asyncio.run(run(sys.argv[1]))
