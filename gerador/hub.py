"""Carrossel fixado @dedikar.ia · Hub de soluções (5 famílias). 1080x1350."""
import sys, shutil, pathlib
from base import slide, render, CSS, R
T = 7
X = """
.hub{position:relative;height:520px;margin-top:10px}
.hub svg{position:absolute;inset:0}
.core{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:150px;height:150px;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 10px rgba(56,217,236,.12),0 0 90px rgba(56,217,236,.55)}
.core img{width:120px}
.nd{position:absolute;transform:translate(-50%,-50%);background:rgba(16,18,28,.94);border:1.5px solid rgba(56,217,236,.55);border-radius:18px;padding:14px 22px;text-align:center;box-shadow:0 0 30px rgba(56,217,236,.15)}
.nd b{display:block;font:600 30px 'DM Sans'}.nd small{display:block;font:500 17px 'JetBrains Mono';letter-spacing:2px;color:#38d9ec;text-transform:uppercase;margin-top:4px}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:#38d9ec;box-shadow:0 0 12px #38d9ec;margin-right:10px}
.win{background:rgba(14,16,24,.94);border:1px solid rgba(255,255,255,.12);border-radius:22px;overflow:hidden}
.wb{display:flex;align-items:center;gap:10px;padding:16px 22px;border-bottom:1px solid rgba(255,255,255,.08);font:500 20px 'JetBrains Mono';color:#8d909c;letter-spacing:1px}
.wb i{width:13px;height:13px;border-radius:50%;background:#2a2d3a;display:inline-block}
.wb span{margin-left:auto;color:#38d9ec}
.row{display:flex;align-items:center;gap:18px;padding:18px 24px;border-bottom:1px solid rgba(255,255,255,.06);font:500 27px 'DM Sans'}
.row:last-child{border-bottom:0}
.row em{font-style:normal;margin-left:auto;font:500 19px 'JetBrains Mono';letter-spacing:1px;padding:7px 14px;border-radius:30px}
.ok{background:rgba(56,217,236,.14);color:#38d9ec}.wt{background:rgba(180,140,255,.14);color:#c7aaff}.nw{background:rgba(255,255,255,.07);color:#c9cad2}
.blur{filter:blur(5px);color:#c9cad2}
.list{display:flex;flex-wrap:wrap;gap:14px}
.tag{font:500 24px 'DM Sans';padding:12px 22px;border-radius:40px;border:1px solid rgba(56,217,236,.35);background:rgba(56,217,236,.07)}
.bars{display:flex;align-items:flex-end;gap:16px;height:190px;padding:20px 24px 0}
.bars div{flex:1;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#38d9ec,rgba(122,162,255,.35))}
.kp{display:flex;gap:14px;padding:20px 24px}
.kp div{flex:1;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:14px;padding:16px}
.kp small{display:block;font:500 16px 'JetBrains Mono';letter-spacing:2px;color:#8d909c;text-transform:uppercase}
.kp b{display:block;font:600 40px 'Cormorant Garamond';margin-top:6px}
.term{font:500 23px/1.75 'JetBrains Mono';padding:20px 26px;color:#c9cad2}
.term b{color:#38d9ec;font-weight:500}.term u{text-decoration:none;color:#b48cff}
.door{display:flex;gap:24px;align-items:flex-start;background:rgba(20,22,32,.88);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:30px 32px}
.door.on{border:2px solid #38d9ec;box-shadow:0 0 60px rgba(56,217,236,.2);background:linear-gradient(90deg,rgba(56,217,236,.12),rgba(122,162,255,.04))}
.door .t{font:500 22px 'JetBrains Mono';color:#38d9ec;letter-spacing:3px;text-transform:uppercase}
.door b{display:block;font:600 40px 'DM Sans';margin-top:6px}.door p{font-size:29px;margin-top:6px;color:#b9bbc5}
.sim{font:500 18px 'JetBrains Mono';color:#6f7280;letter-spacing:1px}
"""
import base
base.CSS = CSS + X

def capa():
    nodes = [(50, 8, 'Comercial', 'vender'), (91, 37, 'Reativa', 'recuperar'), (78, 90, 'Gestão', 'controlar'),
             (22, 90, 'Intelligence', 'automatizar'), (9, 37, 'Transformação', 'diagnosticar')]
    W, H = 928, 520
    lines = ''.join(f'<line x1="{W/2}" y1="{H/2}" x2="{x*W/100}" y2="{y*H/100}" stroke="url(#g)" stroke-width="2.5" stroke-dasharray="6 8"/>' for x, y, *_ in nodes)
    nd = ''.join(f'<div class=nd style="left:{x}%;top:{y}%"><b>{n}</b><small>{s}</small></div>' for x, y, n, s in nodes)
    hub = f'''<div class=hub><svg viewBox="0 0 {W} {H}"><defs><linearGradient id=g><stop offset=0 stop-color="#38d9ec"/><stop offset=1 stop-color="#b48cff"/></linearGradient></defs>{lines}</svg>
<div class=core><img src="logo.png"></div>{nd}</div>'''
    body = f'''<div class=k>Hub de soluções · Dedikar</div>
<h1 style="font-size:92px">Venda mais. Reduza custos. <i>Recupere seu tempo.</i></h1>{hub}'''
    return slide(1, T, body, capa=True)

def fam(i, k, h, txt, mock, tags):
    tg = ''.join(f'<span class=tag>{t}</span>' for t in tags)
    return slide(i, T, f'<div class=k>{k}</div><h2>{h}</h2><p>{txt}</p>{mock}<div class=list>{tg}</div>')

comercial = fam(2, '01 · Dedikar Comercial', 'Nenhum cliente <i>sem resposta.</i>',
  'O lead chega, o agente atende no WhatsApp a qualquer hora e a reunião já cai na sua agenda.',
  '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;CRM · funil de vendas<span>● ao vivo</span></div>
<div class=row><span class=dot></span>Novo lead · site<span class=blur>&nbsp;Empresa ▒▒▒▒</span><em class=ok>respondido 00:47</em></div>
<div class=row><span class=dot></span>Qualificação · WhatsApp<em class=wt>agente atendendo</em></div>
<div class=row><span class=dot></span>Reunião marcada · ter 09h<em class=ok>convite enviado</em></div></div>''',
  ['CRM', 'Orion · prospecção', 'Agente de WhatsApp', 'Sites e landing pages', 'Agendamento automático'])

reativa = fam(3, '02 · Dedikar Reativa', 'O cliente antigo <i>volta a comprar.</i>',
  'Lê a sua carteira, prepara a mensagem e, com a sua aprovação, chama cada cliente esquecido.',
  '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Reativa · carteira<span>3 prontos</span></div>
<div class=row>Manutenção vencida há 7 meses<em class=nw>mensagem pronta</em></div>
<div class=row>Orçamento parado desde agosto<em class=wt>aguardando você</em></div>
<div class=row>Cliente voltou · serviço agendado<em class=ok>+ receita</em></div></div>
<div class=sim>Simulação com empresa e clientes fictícios.</div>''',
  ['Carteira de clientes', 'WhatsApp com aprovação', 'Relatório de receita'])

gestao = fam(4, '03 · Dedikar Gestão', 'Os números da empresa <i>num painel só.</i>',
  'Contas, caixa, DRE e indicadores atualizados, para decidir sem esperar o fim do mês.',
  '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Painel financeiro<span>atualizado hoje</span></div>
<div class=kp><div><small>Entradas</small><b class=blur>R$ ▒▒.▒▒▒</b></div><div><small>A pagar</small><b class=blur>R$ ▒.▒▒▒</b></div><div><small>Caixa</small><b class=blur>R$ ▒▒.▒▒▒</b></div></div>
<div class=bars><div style="height:45%"></div><div style="height:62%"></div><div style="height:54%"></div><div style="height:78%"></div><div style="height:70%"></div><div style="height:92%"></div></div></div>''',
  ['Painel financeiro', 'DRE e fluxo de caixa', 'Painéis sob medida'])

intel = fam(5, '04 · Dedikar Intelligence', 'Um time de IA <i>trabalhando por você.</i>',
  'Agentes que atendem, organizam e acompanham a operação. Nada sai sem a aprovação do dono.',
  '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;dedikar:~$ agentes<span>● 4 ativos</span></div>
<div class=term><b>coordenadora</b> · distribuiu 12 tarefas<br><b>atendimento</b> · 31 conversas respondidas<br><b>marketing</b> · post de amanhã pronto<br><b>financeiro</b> · 2 cobranças <u>aguardando sua aprovação</u></div></div>''',
  ['Agentes de IA', 'Automação de processos', 'Assistente personalizado'])

transf = fam(6, '05 · Transformação Inteligente', 'Primeiro entender. <i>Depois implantar.</i>',
  'Encontramos onde a operação perde venda, tempo e dinheiro e implantamos a solução com a mesma equipe.',
  '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Plano de ação<span>3 etapas</span></div>
<div class=row><span class=dot></span>Diagnóstico de 45 min<em class=ok>gargalos mapeados</em></div>
<div class=row><span class=dot></span>Plano personalizado<em class=ok>prioridades</em></div>
<div class=row><span class=dot></span>Implantação e acompanhamento<em class=wt>resultado medido</em></div></div>''',
  ['Diagnóstico de 45 min', 'Consultoria de gestão', 'Sistemas sob medida'])

cta = slide(7, T, '''<div class=k>Por onde começar</div><h2>Duas portas para <i>entrar.</i></h2>
<div class="door"><div><div class=t>15 min · online</div><b>Apresentação comercial</b><p>Você conta o desafio e vê as soluções funcionando.</p></div></div>
<div class="door on"><div><div class=t>45 min · com plano de ação</div><b>Diagnóstico de 45 min</b><p>Mapeamos gargalos e oportunidades da sua empresa.</p></div></div>
<p style="font-size:34px">Agende em <b style="color:#38d9ec">dedikaria.com.br</b> ou chame no direct.</p>''',
  foot=('@dedikar.ia', 'Salve este post'))

if __name__ == '__main__':
    out = sys.argv[1]
    shutil.copy(R.parent/'marca'/'dedikar_logo_512.png', R/'logo.png') if not (R/'logo.png').exists() else None
    print(render('hub', [capa(), comercial, reativa, gestao, intel, transf, cta], out))
