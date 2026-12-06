"""Destaques do @dedikar.ia · 8 capas (1080x1080) + stories iniciais de Hub, Reativa e Dúvidas (1080x1920)."""
import sys, math, asyncio, pathlib
from playwright.async_api import async_playwright
from base import FONTS, R
from simbolos import svg, KEYS, COR

LOGO = '<img src="logo.png">'
NOME = {'com': 'Comercial', 'rea': 'Reativa', 'ges': 'Gestão', 'int': 'Intelligence', 'tra': 'Transformação', 'edu': 'Educação'}
PRE = {k: 'DEDIKAR' for k in KEYS}; PRE['tra'] = 'TRANSFORMAÇÃO'
NOMEC = dict(NOME); NOMEC['tra'] = 'Inteligente'
VERBO = {'com': 'vender', 'rea': 'recuperar', 'ges': 'controlar', 'int': 'automatizar', 'tra': 'evoluir', 'edu': 'desenvolver'}
FRASE = {'com': 'Encontrar, atender e acompanhar clientes', 'rea': 'Recuperar clientes e orçamentos esquecidos',
         'ges': 'Financeiro, caixa e indicadores em uma visão só', 'int': 'Agentes e automações, com a sua aprovação',
         'tra': 'Entender, planejar, implantar e acompanhar', 'edu': 'Gestão e tecnologia para instituições de ensino'}
QM = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="{px}" height="{px}"><path d="M8 10h32a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H22l-9 7v-7H8a4 4 0 0 1-4-4V14a4 4 0 0 1 4-4z" fill="none" stroke="#fff" stroke-width="2.75" stroke-linejoin="round"/><path d="M19.5 19a4.6 4.6 0 1 1 6.6 4.1c-1.3.7-2.1 1.5-2.1 3" fill="none" stroke="#9FE9F3" stroke-width="2.75" stroke-linecap="round"/><circle cx="24" cy="30.4" r="1.9" fill="#9FE9F3"/></svg>'


def fundo(w, h, seed, n=90):
    return f"""<canvas id=c></canvas><script>const c=document.getElementById('c');c.width={w};c.height={h};const x=c.getContext('2d');let s={seed};const r=()=>{{s=(s*16807)%2147483647;return s/2147483647}};
const p=[];for(let i=0;i<{n};i++)p.push([r()*{w},r()*{h}]);x.lineWidth=1;
for(const a of p)for(const b of p){{const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d>0&&d<190){{x.strokeStyle='rgba(56,217,236,'+(.15*(1-d/190))+')';x.beginPath();x.moveTo(a[0],a[1]);x.lineTo(b[0],b[1]);x.stroke()}}}}
for(const a of p){{x.fillStyle=r()>.5?'rgba(56,217,236,.6)':'rgba(122,162,255,.5)';x.beginPath();x.arc(a[0],a[1],2.6,0,7);x.fill()}}
x.fillStyle='rgba(255,255,255,.03)';for(let i=0;i<{w};i+=36)for(let j=0;j<{h};j+=36)x.fillRect(i,j,2,2);</script>"""


# ---------------------------------------------------------------- capas
def capa(k):
    c = {'hub': '#38D9EC', 'duv': '#9FE9F3'}.get(k, COR.get(k))
    if k == 'hub':
        pts = ''.join(f'<i style="left:{540+300*math.cos(math.radians(a)):.0f}px;top:{540+300*math.sin(math.radians(a)):.0f}px;background:{COR[kk]};box-shadow:0 0 26px {COR[kk]}"></i>' for kk, a in zip(KEYS, [270, 330, 30, 90, 150, 210]))
        miolo = f'<div class=ring></div>{pts}<div class=core>{LOGO}</div>'
    else:
        ic = QM.format(px=320) if k == 'duv' else svg(k, 'escuro', 330)
        miolo = f'<div class=orb>{ic}</div>'
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1080px;overflow:hidden;position:relative;background:radial-gradient(60% 60% at 50% 46%,color-mix(in srgb,{c} 30%,#07080d) 0%,#07080d 72%)}}
canvas{{position:absolute;inset:0;opacity:.5}}
.orb{{position:absolute;left:540px;top:540px;transform:translate(-50%,-50%);width:580px;height:580px;border-radius:50%;display:flex;align-items:center;justify-content:center;
background:radial-gradient(circle at 35% 28%,rgba(255,255,255,.24),rgba(255,255,255,.05) 45%,#0a1428 80%);border:5px solid color-mix(in srgb,{c} 78%,transparent);
box-shadow:0 0 150px color-mix(in srgb,{c} 55%,transparent),inset 0 0 80px color-mix(in srgb,{c} 28%,transparent)}}
.ring{{position:absolute;left:540px;top:540px;transform:translate(-50%,-50%);width:600px;height:600px;border-radius:50%;border:3px dashed rgba(56,217,236,.45)}}
i{{position:absolute;width:46px;height:46px;border-radius:50%;transform:translate(-50%,-50%)}}
.core{{position:absolute;left:540px;top:540px;transform:translate(-50%,-50%);width:330px;height:330px;border-radius:84px;background:linear-gradient(160deg,#fff,#dfe8f5);display:flex;align-items:center;justify-content:center;
box-shadow:0 0 0 18px rgba(56,217,236,.14),0 0 170px rgba(56,217,236,.75)}}.core img{{width:268px}}
</style></head><body>{fundo(1080, 1080, 17 + len(k) * 53, 60)}{miolo}</body></html>'''


# ---------------------------------------------------------------- stories
SCSS = FONTS + """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'DM Sans';font-variant-numeric:lining-nums;color:#f6f4ee;
background:radial-gradient(95% 48% at 86% 6%,color-mix(in srgb,var(--c) 24%,#07080d) 0%,#07080d 62%)}
canvas{position:absolute;inset:0;opacity:.5}
.br{position:absolute;left:80px;top:250px;display:flex;align-items:center;gap:18px;z-index:5}
.tile{width:64px;height:64px;background:#fff;border-radius:16px;display:flex;align-items:center;justify-content:center}.tile img{width:54px}
.brand{font:600 40px 'Cormorant Garamond'}.brand span{color:#38d9ec}
.tag{position:absolute;right:80px;top:266px;font:500 21px 'JetBrains Mono';letter-spacing:3px;color:var(--c);border:1px solid color-mix(in srgb,var(--c) 60%,transparent);padding:9px 16px;border-radius:40px;z-index:5}
.main{position:absolute;left:80px;right:80px;top:390px;bottom:350px;display:flex;flex-direction:column;justify-content:center;gap:38px;z-index:4}
.k{font:500 24px 'JetBrains Mono';letter-spacing:5px;color:var(--c);text-transform:uppercase}
h1{font:600 104px/1.01 'Cormorant Garamond';letter-spacing:-1.2px}
h2{font:600 82px/1.04 'Cormorant Garamond';letter-spacing:-.8px}
h1 i,h2 i{font-style:italic;background:linear-gradient(100deg,var(--c),#7aa2ff 60%,#b48cff);-webkit-background-clip:text;color:transparent;padding-right:.06em}
p.sub{font:400 37px/1.38 'DM Sans';color:#c9cad2}p.sub b{color:#fff;font-weight:600}
.nota{font:500 18px 'JetBrains Mono';letter-spacing:1px;opacity:.55}
.foot{position:absolute;left:80px;right:80px;bottom:270px;display:flex;justify-content:space-between;font:500 24px 'JetBrains Mono';z-index:5}.foot span:last-child{color:var(--c)}
.gc{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:26px;box-shadow:0 24px 50px rgba(0,0,0,.4),inset 4px 0 0 var(--c)}
.row{display:flex;align-items:center;gap:30px;padding:36px 34px}
.row .o{width:128px;height:128px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.22),rgba(255,255,255,.04) 45%,#0a1428 78%);
border:1.5px solid color-mix(in srgb,var(--c) 75%,transparent);box-shadow:0 0 40px color-mix(in srgb,var(--c) 45%,transparent)}
.row small{display:block;font:500 20px 'JetBrains Mono';letter-spacing:4px;color:var(--c)}
.row b{display:block;font:600 52px/1.1 'DM Sans'}
.row span{display:block;font:400 33px/1.3 'DM Sans';color:#b9bcc8;margin-top:6px}
.row em{margin-left:auto;font:500 18px 'JetBrains Mono';font-style:normal;letter-spacing:2px;text-transform:uppercase;padding:9px 16px;border-radius:40px;border:1px solid color-mix(in srgb,var(--c) 60%,transparent);color:var(--c)}
.cta{align-self:flex-start;display:inline-flex;align-items:center;gap:16px;background:var(--c);color:#07080d;font:700 34px 'DM Sans';padding:26px 40px;border-radius:80px;box-shadow:0 0 70px color-mix(in srgb,var(--c) 55%,transparent)}
"""


def story(seed, cor, tag, body, pe='dedikaria.com.br'):
    return f'''<!doctype html><html><head><meta charset=utf-8><style>{SCSS}</style></head><body style="--c:{cor}">{fundo(1080, 1920, seed, 110)}
<div class=br><div class=tile>{LOGO}</div><div class=brand>Dedikar <span>IA</span></div></div><div class=tag>{tag}</div>
<div class=main>{body}</div><div class=foot><span>@dedikar.ia</span><span>{pe}</span></div></body></html>'''


def linha(k):
    return f'<div class="gc row" style="--c:{COR[k]}"><div class=o>{svg(k, "escuro", 74)}</div><div><small>{PRE[k]}</small><b>{NOMEC[k]}</b><span>{FRASE[k]}</span></div></div>'


# ----- HUB
def hub1():
    cx, cy, rad = 460, 470, 330
    orbs = lines = ''
    for k, a in zip(KEYS, [270, 330, 30, 90, 150, 210]):
        x, y = cx + rad*math.cos(math.radians(a)), cy + rad*math.sin(math.radians(a)); c = COR[k]
        ux, uy = (x-cx)/rad, (y-cy)/rad
        lines += f'<line x1="{cx+ux*128:.0f}" y1="{cy+uy*128:.0f}" x2="{x-ux*84:.0f}" y2="{y-uy*84:.0f}" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="2 12"></line>'
        orbs += f'<div class=n style="left:{x:.0f}px;top:{y:.0f}px;--c:{c}"><div class=g>{svg(k, "escuro", 70)}</div><b>{NOME[k]}</b></div>'
    css = """<style>.orbita{position:relative;height:960px;flex-shrink:0}
.core{position:absolute;left:460px;top:470px;transform:translate(-50%,-50%);width:200px;height:200px;border-radius:52px;background:linear-gradient(160deg,#fff,#dfe8f5);display:flex;align-items:center;justify-content:center;z-index:3;
box-shadow:0 0 0 14px rgba(56,217,236,.14),0 0 140px rgba(56,217,236,.7)}.core img{width:160px}
.n{position:absolute;transform:translate(-50%,-50%);text-align:center;width:260px;z-index:2}
.g{width:136px;height:136px;margin:0 auto;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.24),rgba(255,255,255,.05) 45%,#0a1428 78%);
border:1.5px solid color-mix(in srgb,var(--c) 75%,transparent);box-shadow:0 0 50px color-mix(in srgb,var(--c) 45%,transparent)}
.n b{display:block;font:600 27px 'DM Sans';margin-top:8px;text-shadow:0 2px 12px #000}</style>"""
    return story(11, '#38D9EC', 'HUB DE SOLUÇÕES', f'''{css}<div class=k>Tecnologia própria</div><h2>Seis soluções. <i>Uma nova forma de gerir.</i></h2>
<div class=orbita><svg style="position:absolute;inset:0" width="920" height="960">{lines}</svg><div class=core>{LOGO}</div>{orbs}</div>''', 'Toque para avançar →')


def hub2():
    return story(23, '#38D9EC', 'HUB · 1 DE 2', f'<div class=k>Vender · Recuperar · Controlar</div><h2>Mais receita, <i>mais controle.</i></h2>{linha("com")}{linha("rea")}{linha("ges")}', 'Toque para avançar →')


def hub3():
    return story(37, '#B29AFF', 'HUB · 2 DE 2', f'<div class=k>Automatizar · Evoluir · Desenvolver</div><h2>Menos esforço, <i>mais evolução.</i></h2>{linha("int")}{linha("tra")}{linha("edu")}', 'Toque para avançar →')


def hub4():
    return story(51, '#38D9EC', 'HUB DE SOLUÇÕES', '''<div style="flex:1"></div><div class=k>Por onde começar</div><h1>Venda mais. Reduza custos. <i>Recupere seu tempo.</i></h1>
<p class=sub>Conte o que a sua empresa precisa. A gente mostra, em <b>15 minutos</b>, qual solução do Hub resolve.</p>
<div class=cta>Converse com nossa equipe →</div><p class=sub style="font-size:30px">Pelo direct ou em dedikaria.com.br</p><div style="flex:1"></div>''')


# ----- REATIVA
V = '#43DFAF'
RCSS = """<style>.pn{padding:30px 32px;display:flex;flex-direction:column;gap:20px}
.hd{display:flex;align-items:center;gap:14px;font:500 20px 'JetBrains Mono';letter-spacing:2px;color:#aeb2c0}.hd i{width:14px;height:14px;border-radius:50%;background:#43DFAF;box-shadow:0 0 14px #43DFAF}.hd u{margin-left:auto;text-decoration:none;color:#43DFAF}
.cl{display:flex;align-items:center;gap:18px;padding:20px 22px;border-radius:18px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.cl b{font:600 30px 'DM Sans'}.cl small{display:block;font:500 18px 'JetBrains Mono';letter-spacing:1.5px;color:#F1BF79;margin-top:4px}.cl em{margin-left:auto;font:500 18px 'JetBrains Mono';font-style:normal;padding:8px 14px;border-radius:30px;background:rgba(67,223,175,.16);color:#43DFAF;white-space:nowrap}
.bal{max-width:78%;padding:22px 26px;border-radius:24px;font:400 31px/1.34 'DM Sans'}.bal small{display:block;text-align:right;font:500 17px 'JetBrains Mono';opacity:.6;margin-top:6px}
.out{align-self:flex-end;background:#0f5c49;border-bottom-right-radius:6px}.in{align-self:flex-start;background:rgba(255,255,255,.1);border-bottom-left-radius:6px}
.res{display:flex;align-items:center;gap:18px;padding:22px 26px;border-radius:20px;background:linear-gradient(90deg,rgba(67,223,175,.22),rgba(67,223,175,.05));border:1.5px solid #43DFAF}
.res b{font:600 34px 'DM Sans'}.res em{margin-left:auto;font:700 22px 'JetBrains Mono';font-style:normal;color:#43DFAF}
.st{display:flex;gap:28px;align-items:flex-start;padding:38px 34px}.st .nn{width:74px;height:74px;border-radius:20px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font:700 34px 'JetBrains Mono';color:#07080d;background:#43DFAF;box-shadow:0 0 40px rgba(67,223,175,.5)}
.st b{display:block;font:600 46px/1.15 'DM Sans'}.st span{display:block;font:400 34px/1.35 'DM Sans';color:#b9bcc8;margin-top:6px}
.dt{display:flex;gap:20px}.dt div{flex:1;padding:28px 24px;text-align:center}.dt small{display:block;font:500 18px 'JetBrains Mono';letter-spacing:3px;color:#43DFAF}.dt b{display:block;font:600 58px/1.1 'Cormorant Garamond';margin-top:6px}</style>"""


def rea1():
    return story(61, V, 'DEDIKAR REATIVA', f'''{RCSS}<div class=k>Recuperar</div><h2>Seus clientes antigos <i>de volta.</i></h2>
<p class=sub>Manutenção vencida, retorno esquecido, orçamento parado. A Reativa encontra e chama cada um.</p>
<div class="gc pn" style="--c:{V}"><div class=hd><i></i>REATIVA · CONVERSAS<u>AO VIVO</u></div>
<div class=cl><div><b>Cliente Fulano · split 12k</b><small>MANUTENÇÃO VENCIDA · 214 DIAS</small></div><em>enviado 07:03</em></div>
<div class="bal out">Oi, Carla! A manutenção do seu split venceu em maio. Quer que a gente passe aí essa semana?<small>07:03 ✓✓</small></div>
<div class="bal in">Pode sim! Quinta de manhã dá?<small>07:41</small></div>
<div class=res><b>Cliente voltou</b><em>AGENDADO · QUI 8H</em></div></div>
<div class=nota>Tela de demonstração. Empresa, nomes e números fictícios.</div>''', 'Toque para avançar →')


def rea2():
    def st(n, b, s): return f'<div class="gc st" style="--c:{V}"><div class=nn>{n}</div><div><b>{b}</b><span>{s}</span></div></div>'
    return story(73, V, 'COMO FUNCIONA', f'''{RCSS}<div class=k>Em três passos</div><h2>Da carteira parada <i>à agenda cheia.</i></h2>
{st(1, 'Encontra', 'A Reativa lê a sua carteira e acha quem está com manutenção vencida, retorno ou orçamento parado.')}
{st(2, 'Chama no WhatsApp', 'Prepara a mensagem certa para cada cliente. Você aprova antes de enviar.')}
{st(3, 'Cliente volta', 'A resposta chega, o serviço entra na agenda e você acompanha tudo no painel.')}
<div class=nota>O WhatsApp é o da sua empresa, na sua conta.</div>''', 'Toque para avançar →')


def rea3():
    return story(89, V, 'AO VIVO', f'''{RCSS}<div style="flex:1"></div><div class=k>Apresentação online</div><h1>Veja a Reativa <i>funcionando.</i></h1>
<p class=sub>Uma hora, ao vivo, mostrando o sistema que traz de volta quem já comprou de você.</p>
<div class=dt><div class=gc style="--c:{V}"><small>DATA</small><b>17/12</b></div><div class=gc style="--c:{V}"><small>HORA</small><b>19h30</b></div><div class=gc style="--c:{V}"><small>ONDE</small><b>Online</b></div></div>
<div class=cta>Inscreva-se pelo link da bio →</div><div style="flex:1"></div>''', 'Link na bio')


def rea4():
    def ck(t): return f'<div class="gc row" style="--c:{V};padding:24px 28px"><div class=o style="width:64px;height:64px"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#43DFAF" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><div><b style="font-size:36px">{t}</b></div></div>'
    return story(97, V, 'CLIENTES FUNDADORES', f'''{RCSS}<div class=k>Programa de lançamento</div><h2>Seja um dos <i>fundadores</i> da Reativa.</h2>
<p class=sub>As 50 primeiras empresas entram com condição de fundador. Reservas até <b>20/12</b>.</p>
{ck('Ativação padrão da conta incluída')}{ck('Você só paga depois que a conta é liberada')}{ck('Cancelamento sem multa')}{ck('Acompanhamento nos primeiros 30 dias')}
<div class=cta>Detalhes no link da bio →</div>''', 'Link na bio')


# ----- DÚVIDAS
D = '#9FE9F3'
DCSS = """<style>.qa{padding:40px 38px}.qa small{display:block;font:500 20px 'JetBrains Mono';letter-spacing:3px;color:#9FE9F3}.qa b{display:block;font:600 50px/1.15 'DM Sans';margin-top:8px}
.qa span{display:block;font:400 36px/1.38 'DM Sans';color:#c9cad2;margin-top:14px}</style>"""


def qa(p, r): return f'<div class="gc qa" style="--c:{D}"><small>PERGUNTA</small><b>{p}</b><span>{r}</span></div>'


def duv1():
    return story(103, D, 'DÚVIDAS', f'''{DCSS}<div style="flex:1"></div><div style="width:190px;height:190px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.22),rgba(255,255,255,.04) 45%,#0a1428 78%);border:2px solid rgba(159,233,243,.7);box-shadow:0 0 70px rgba(159,233,243,.45)">{QM.format(px=104)}</div>
<div class=k>Perguntas frequentes</div><h1>O que mais <i>perguntam</i> para a gente.</h1><p class=sub>Respostas curtas sobre como a Dedikar IA trabalha.</p><div style="flex:1"></div>''', 'Toque para avançar →')


def duv2():
    return story(109, D, 'DÚVIDAS · 1 DE 2', f'''{DCSS}<div class=k>Como funciona</div><h2>Antes de <i>começar.</i></h2>
{qa('Como é o primeiro passo?', 'Uma apresentação de 15 minutos. A gente entende a sua necessidade e mostra a solução do Hub que resolve.')}
{qa('Para que tipo de empresa?', 'Para todas: serviço, produto, comércio ou ensino. O que muda é por qual solução do Hub começar.')}
{qa('É tudo um sistema só?', 'São seis soluções. Você começa pela que resolve o seu problema de hoje.')}''', 'Toque para avançar →')


def duv3():
    return story(113, D, 'DÚVIDAS · 2 DE 2', f'''{DCSS}<div class=k>Reativa e agentes</div><h2>No <i>dia a dia.</i></h2>
{qa('A IA fala sozinha com meus clientes?', 'Não. Na Reativa, você aprova as mensagens antes do envio.')}
{qa('De quem é o WhatsApp?', 'Da sua empresa, na sua conta. A Dedikar não revende mensagens.')}
{qa('E se eu quiser sair da Reativa?', 'O cancelamento é sem multa.')}''', 'Toque para avançar →')


def duv4():
    return story(127, D, 'DÚVIDAS', '''<div style="flex:1"></div><div class=k>Faltou a sua?</div><h1>Mande a sua dúvida <i>no direct.</i></h1>
<p class=sub>Nossa equipe responde e, se fizer sentido, marca uma apresentação de <b>15 minutos</b>.</p><div class=cta>Enviar mensagem →</div>
<p class=sub>Ou conheça as soluções em <b>dedikaria.com.br</b></p><div style="flex:1"></div>''')


async def run(out):
    out = pathlib.Path(out); (out/'capas').mkdir(parents=True, exist_ok=True); (out/'stories').mkdir(exist_ok=True)
    capas = [('1_hub', 'hub'), ('2_comercial', 'com'), ('3_reativa', 'rea'), ('4_gestao', 'ges'), ('5_intelligence', 'int'), ('6_transformacao', 'tra'), ('7_educacao', 'edu'), ('8_duvidas', 'duv')]
    sts = [('hub_1', hub1), ('hub_2', hub2), ('hub_3', hub3), ('hub_4', hub4), ('reativa_1', rea1), ('reativa_2', rea2), ('reativa_3', rea3), ('reativa_4', rea4),
           ('duvidas_1', duv1), ('duvidas_2', duv2), ('duvidas_3', duv3), ('duvidas_4', duv4)]
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1080})
        for n, k in capas:
            h = R/f'_dq_capa_{k}.html'; h.write_text(capa(k)); await pg.goto(h.resolve().as_uri()); await pg.wait_for_timeout(350)
            await pg.screenshot(path=str(out/'capas'/f'capa_{n}.jpg'), type='jpeg', quality=94)
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for n, f in sts:
            h = R/f'_dq_{n}.html'; h.write_text(f()); await pg.goto(h.resolve().as_uri()); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(out/'stories'/f'{n}.jpg'), type='jpeg', quality=93)
        await b.close()
    # folhas de contato para conferência
    from PIL import Image
    def folha(arqs, cols, tw, nome):
        ims = [Image.open(a) for a in arqs]; th = int(tw*ims[0].height/ims[0].width); rows = -(-len(ims)//cols)
        f = Image.new('RGB', (cols*tw + (cols+1)*16, rows*th + (rows+1)*16), '#1a1c24')
        for i, im in enumerate(ims): f.paste(im.resize((tw, th)), (16 + (i % cols)*(tw+16), 16 + (i//cols)*(th+16)))
        f.save(out/nome, quality=90)
    folha([out/'capas'/f'capa_{n}.jpg' for n, _ in capas], 4, 300, 'previa_capas.jpg')
    for g in ('hub', 'reativa', 'duvidas'):
        folha([out/'stories'/f'{g}_{i}.jpg' for i in range(1, 5)], 4, 400, f'previa_stories_{g}.jpg')

if __name__ == '__main__':
    asyncio.run(run(sys.argv[1]))
