"""Stories iniciais dos 5 pilares restantes (3 por pilar, 1080x1920) · mesmo padrão de destaques.py."""
import sys, asyncio, pathlib
from playwright.async_api import async_playwright
from base import R
from simbolos import svg, COR
from destaques import story, PRE, NOMEC, FRASE, LOGO

CK = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PCSS = """<style>
.hdp{display:flex;align-items:center;gap:26px}
.hdp .o{width:150px;height:150px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.24),rgba(255,255,255,.05) 45%,#0a1428 78%);
border:2px solid color-mix(in srgb,var(--c) 75%,transparent);box-shadow:0 0 60px color-mix(in srgb,var(--c) 50%,transparent)}
.hdp small{display:block;font:500 21px 'JetBrains Mono';letter-spacing:5px;color:var(--c)}.hdp b{display:block;font:600 58px/1.05 'DM Sans'}
.st{display:flex;gap:28px;align-items:flex-start;padding:36px 34px}
.st .nn{width:74px;height:74px;border-radius:20px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font:700 32px 'JetBrains Mono';color:#07080d;background:var(--c);box-shadow:0 0 40px color-mix(in srgb,var(--c) 50%,transparent)}
.st b{display:block;font:600 46px/1.15 'DM Sans'}.st span{display:block;font:400 33px/1.35 'DM Sans';color:#b9bcc8;margin-top:6px}
.fx{display:flex;flex-direction:column;gap:20px}
.fx .gc{display:flex;align-items:center;gap:22px;padding:26px 28px}
.fx .nb{width:58px;height:58px;border-radius:16px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font:700 26px 'JetBrains Mono';color:var(--c);border:1.5px solid var(--c);background:color-mix(in srgb,var(--c) 14%,transparent)}
.fx small{display:block;font:500 18px 'JetBrains Mono';letter-spacing:2px;color:var(--c);text-transform:uppercase}.fx b{display:block;font:600 33px/1.2 'DM Sans';margin-top:4px}
.fx em{margin-left:auto;font:500 18px 'JetBrains Mono';font-style:normal;padding:8px 14px;border-radius:30px;background:color-mix(in srgb,var(--c) 16%,transparent);color:var(--c);white-space:nowrap}
.pan{padding:32px 34px}.pan .tb{font:500 20px 'JetBrains Mono';letter-spacing:2px;color:#aeb2c0;display:flex;align-items:center;gap:10px}.pan .tb span{margin-left:auto;color:#43DFAF}
.kp{display:flex;gap:16px;margin-top:24px}.kp div{flex:1;padding:22px 20px;border-radius:18px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.kp small{display:block;font:500 17px 'JetBrains Mono';letter-spacing:2px;color:#aeb2c0}.kp b{display:block;font:600 36px 'DM Sans';margin-top:6px}.kp u{display:block;text-decoration:none;font:500 18px 'JetBrains Mono';color:#43DFAF;margin-top:6px}
.ags{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.ags .gc{padding:22px;text-align:center}.ags .ft{width:168px;height:168px;margin:0 auto;border-radius:50%;background-size:cover;background-position:50% 22%;border:3px solid var(--c);box-shadow:0 0 40px color-mix(in srgb,var(--c) 55%,transparent)}
.ags small{display:block;margin-top:16px;font:500 19px 'JetBrains Mono';letter-spacing:4px;color:var(--c)}.ags b{display:block;font:600 36px 'DM Sans';margin-top:4px}.ags span{display:block;font:400 26px/1.3 'DM Sans';color:#b9bcc8;margin-top:4px}
.ck{display:flex;align-items:center;gap:24px;padding:28px 30px}.ck .o{width:66px;height:66px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;border:1.5px solid var(--c);background:color-mix(in srgb,var(--c) 12%,transparent)}
.ck b{display:block;font:600 40px/1.2 'DM Sans'}.ck span{display:block;font:400 30px/1.3 'DM Sans';color:#b9bcc8;margin-top:4px}
</style>"""


def head(k):
    return f'<div class=hdp><div class=o>{svg(k, "escuro", 88)}</div><div><small>{PRE[k]}</small><b>{NOMEC[k]}</b></div></div>'


def passos(k, itens):
    return ''.join(f'<div class="gc st" style="--c:{COR[k]}"><div class=nn>{i+1}</div><div><b>{t}</b><span>{d}</span></div></div>' for i, (t, d) in enumerate(itens))


def checks(k, itens):
    return ''.join(f'<div class="gc ck" style="--c:{COR[k]}"><div class=o>{CK.format(c=COR[k])}</div><div><b>{t}</b><span>{d}</span></div></div>' for t, d in itens)


def cta(k, seed, linha, extra=''):
    return story(seed, COR[k], NOMEC[k].upper() if k != 'tra' else 'TRANSFORMAÇÃO', f'''{PCSS}<div style="flex:1"></div>{head(k)}
<div class=k>Por onde começar</div><h2>{linha}</h2>
<p class=sub>Uma apresentação de <b>15 minutos</b>, online. A gente entende o seu cenário e mostra como a solução se aplica.</p>{extra}
<div class=cta>Converse com nossa equipe →</div><p class=sub style="font-size:30px">Pelo direct ou em <b>dedikaria.com.br</b></p><div style="flex:1"></div>''')


# ---------------- COMERCIAL
def com1():
    k = 'com'; c = COR[k]
    st = [('Prospecção', 'Empresas do seu segmento encontradas', 'hoje'), ('Atendimento', '"Olá! Posso ajudar com o seu orçamento?"', 'respondido'),
          ('Acompanhamento', 'Proposta enviada · retorno marcado', 'em andamento'), ('Agendamento', 'Reunião confirmada · terça, 9h', 'confirmado')]
    rows = ''.join(f'<div class=gc style="--c:{c}"><div class=nb>{i+1}</div><div><small>{a}</small><b>{b}</b></div><em>{e}</em></div>' for i, (a, b, e) in enumerate(st))
    return story(201, c, 'DEDIKAR COMERCIAL', f'''{PCSS}{head(k)}<div class=k>Vender</div><h2>Mais oportunidades. <i>Mais vendas.</i></h2>
<p class=sub>{FRASE[k]}, com ferramentas inteligentes.</p><div class=fx>{rows}</div><div class=nota>Demonstração com dados fictícios.</div>''', 'Toque para avançar →')


def com2():
    k = 'com'
    return story(207, COR[k], 'COMO FUNCIONA', f'''{PCSS}<div class=k>Do primeiro contato ao fechamento</div><h2>Nenhum cliente <i>esquecido no caminho.</i></h2>
{passos(k, [('Encontrar', 'Novas empresas do seu segmento, prontas para abordar.'), ('Atender', 'Resposta rápida no WhatsApp, com o seu jeito de falar.'), ('Acompanhar', 'Cada proposta com próximo passo e data de retorno.')])}''', 'Toque para avançar →')


def com3(): return cta('com', 211, 'Quer vender mais <i>com o que já tem?</i>')


# ---------------- GESTÃO
def ges1():
    k = 'ges'; c = COR[k]
    bars = ''.join(f'<rect x="{20+i*62}" y="{170-h}" width="40" height="{h}" rx="7" fill="url(#gb)"/>' for i, h in enumerate([58, 84, 70, 106, 96, 128, 118, 150]))
    pan = f'''<div class="gc pan" style="--c:{c}"><div class=tb>PAINEL FINANCEIRO · DEZEMBRO<span>● atualizado hoje</span></div>
<div class=kp><div><small>ENTRADAS</small><b>R$ 48.200</b><u>▲ 12% no mês</u></div><div><small>A PAGAR</small><b>R$ 12.940</b><u style="color:#9aa6c0">7 contas</u></div><div><small>CAIXA</small><b>R$ 35.260</b><u>▲ positivo</u></div></div>
<svg viewBox="0 0 520 190" style="width:100%;margin-top:26px"><defs><linearGradient id=gb x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#649DFF"/><stop offset=1 stop-color="#2a4a8a"/></linearGradient></defs>
<path d="M0 170H520" stroke="#2a3757"/>{bars}<path d="M40 100L102 78 164 90 226 56 288 64 350 34 412 42 474 14" fill="none" stroke="#38d9ec" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/><circle cx="474" cy="14" r="7" fill="#38d9ec"/></svg></div>'''
    return story(221, c, 'DEDIKAR GESTÃO', f'''{PCSS}{head(k)}<div class=k>Controlar</div><h2>Menos achismo. <i>Mais controle.</i></h2>
<p class=sub>{FRASE[k]}.</p>{pan}<div class=nota>Painel de demonstração com dados fictícios.</div>''', 'Toque para avançar →')


def ges2():
    k = 'ges'
    return story(227, COR[k], 'O QUE VOCÊ ENXERGA', f'''{PCSS}<div class=k>Na palma da mão</div><h2>O dinheiro da empresa <i>sem surpresa.</i></h2>
{checks(k, [('Contas a pagar e a receber', 'Tudo com data, valor e situação.'), ('Caixa do dia', 'Quanto entrou, quanto saiu e quanto sobra.'), ('Indicadores do mês', 'Comparação com o mês anterior, em gráficos.')])}''', 'Toque para avançar →')


def ges3(): return cta('ges', 231, 'Quer saber para onde <i>vai o seu dinheiro?</i>')


# ---------------- INTELLIGENCE
def int1():
    k = 'int'; c = COR[k]
    ag = [('clara', 'Clara', 'Atendimento'), ('zoe', 'Zoe', 'Comercial'), ('orion', 'Orion', 'Financeiro'), ('olga', 'Olga', 'Administrativo')]
    g = ''.join(f'<div class=gc style="--c:{c}"><div class=ft style="background-image:url(ag_{a}.jpg)"></div><small>AGENTE</small><b>{n}</b><span>{ar}</span></div>' for a, n, ar in ag)
    return story(241, c, 'DEDIKAR INTELLIGENCE', f'''{PCSS}{head(k)}<div class=k>Automatizar</div><h2>Seu próprio <i>departamento de IA.</i></h2>
<div class=ags>{g}</div><div class=nota>Agentes e automações sob projeto.</div>''', 'Toque para avançar →')


def int2():
    k = 'int'
    return story(247, COR[k], 'COMO TRABALHA', f'''{PCSS}<div class=k>Uma equipe digital</div><h2>Você aprova. <i>A equipe executa.</i></h2>
{passos(k, [('Você define a rotina', 'O que precisa ser feito, quando e com qual cuidado.'), ('O agente executa', 'Atende, organiza, acompanha prazos e prepara respostas.'), ('Você aprova', 'Nada sensível sai sem o seu ok.')])}''', 'Toque para avançar →')


def int3(): return cta('int', 251, 'Que rotina você <i>quer tirar das suas mãos?</i>')


# ---------------- TRANSFORMAÇÃO
def tra1():
    k = 'tra'
    return story(261, COR[k], 'TRANSFORMAÇÃO INTELIGENTE', f'''{PCSS}<div style="flex:1"></div>{head(k)}<div class=k>Evoluir</div>
<h1>Não vendemos apenas tecnologia. <i>Transformamos negócios.</i></h1><p class=sub>Entendemos seus desafios, planejamos, implantamos e acompanhamos as soluções.</p><div style="flex:1"></div>''', 'Toque para avançar →')


def tra2():
    k = 'tra'
    return story(267, COR[k], 'O MÉTODO', f'''{PCSS}<div class=k>Quatro etapas</div><h2>Da conversa <i>ao resultado.</i></h2>
{passos(k, [('Entender', 'Ouvimos a operação e mapeamos onde ela trava.'), ('Planejar', 'Prioridades claras e um plano possível.'), ('Implantar', 'A mesma equipe coloca a solução para rodar.'), ('Acompanhar', 'Medimos o resultado e ajustamos a rota.')])}''', 'Toque para avançar →')


def tra3():
    extra = '<p class=sub>Para uma análise aprofundada, há o <b>Diagnóstico Transformação Inteligente</b>: 45 minutos, com plano de ação.</p>'
    return cta('tra', 271, 'Por onde a sua empresa <i>deveria começar?</i>', extra)


# ---------------- EDUCAÇÃO
def edu1():
    k = 'edu'
    return story(281, COR[k], 'DEDIKAR EDUCAÇÃO', f'''{PCSS}<div style="flex:1"></div>{head(k)}<div class=k>Desenvolver</div>
<h1>O futuro da educação começa com uma <i>gestão inteligente.</i></h1><p class=sub>Desenvolvimento pedagógico, gestão educacional e tecnologia para instituições de ensino.</p><div style="flex:1"></div>''', 'Toque para avançar →')


def edu2():
    k = 'edu'
    return story(287, COR[k], 'AS FRENTES', f'''{PCSS}<div class=k>Quatro frentes</div><h2>Tudo o que a escola <i>precisa para crescer.</i></h2>
{checks(k, [('Consultoria', 'Apoio à gestão e ao projeto pedagógico.'), ('Automação', 'Menos tarefa manual na rotina da escola.'), ('Financeiro', 'Visão clara de receitas, contas e caixa.'), ('Marketing', 'Comunicação com as famílias e captação.')])}''', 'Toque para avançar →')


def edu3():
    extra = '<p class=sub>Para proprietários, diretores e coordenadores de instituições de ensino.</p>'
    return cta('edu', 291, 'Vamos conversar sobre <i>a sua escola?</i>', extra)


GRUPOS = {'comercial': [com1, com2, com3], 'gestao': [ges1, ges2, ges3], 'intelligence': [int1, int2, int3],
          'transformacao': [tra1, tra2, tra3], 'educacao': [edu1, edu2, edu3]}


async def run(out):
    out = pathlib.Path(out); (out/'stories').mkdir(parents=True, exist_ok=True)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for g, fs in GRUPOS.items():
            for i, f in enumerate(fs, 1):
                h = R/f'_dp_{g}_{i}.html'; h.write_text(f()); await pg.goto(h.resolve().as_uri()); await pg.wait_for_timeout(400)
                await pg.screenshot(path=str(out/'stories'/f'{g}_{i}.jpg'), type='jpeg', quality=93)
        await b.close()
    from PIL import Image
    arqs = [out/'stories'/f'{g}_{i}.jpg' for g in GRUPOS for i in (1, 2, 3)]
    ims = [Image.open(a) for a in arqs]; tw = 330; th = int(tw*1920/1080); cols = 3
    for gi, g in enumerate(GRUPOS):
        f = Image.new('RGB', (cols*tw + 4*16, th + 32), '#1a1c24')
        for j in range(3): f.paste(ims[gi*3+j].resize((tw, th)), (16 + j*(tw+16), 16))
        f.save(out/f'previa_stories_{g}.jpg', quality=90)

if __name__ == '__main__':
    asyncio.run(run(sys.argv[1]))
