"""Carrossel Hub de soluções v2 (8 slides) com sistema de ícones por frente. 1080x1350."""
import sys, math
import base
from base import slide, render, CSS
T = 8
IC = {
 'com': '<path d="M4 6h16l-6 7v5l-4 2v-7z" fill="none" stroke="#0a3979" stroke-width="2.2" stroke-linejoin="round"/><circle cx="18.5" cy="5.5" r="2.6" fill="#38d9ec"/>',
 'rea': '<path d="M19 8a8 8 0 1 0 1 6" fill="none" stroke="#0a3979" stroke-width="2.4" stroke-linecap="round"/><path d="M20 3v5h-5" fill="none" stroke="#38d9ec" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
 'ges': '<path d="M4 20V11M10 20V6M16 20v-6" stroke="#0a3979" stroke-width="2.6" stroke-linecap="round"/><path d="M3 9l6-4 6 5 6-6" fill="none" stroke="#38d9ec" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'age': '<circle cx="12" cy="12" r="3.2" fill="#38d9ec"/><circle cx="4.5" cy="6" r="2" fill="#0a3979"/><circle cx="19.5" cy="6" r="2" fill="#0a3979"/><circle cx="4.5" cy="18" r="2" fill="#0a3979"/><circle cx="19.5" cy="18" r="2" fill="#0a3979"/><path d="M6.2 7.2 9.6 10M17.8 7.2 14.4 10M6.2 16.8 9.6 14M17.8 16.8 14.4 14" stroke="#0a3979" stroke-width="1.8"/>',
 'tra': '<circle cx="12" cy="12" r="8.5" fill="none" stroke="#0a3979" stroke-width="2.2"/><circle cx="12" cy="12" r="4.5" fill="none" stroke="#0a3979" stroke-width="2.2"/><circle cx="12" cy="12" r="1.8" fill="#38d9ec"/><path d="M16 8l5-5" stroke="#38d9ec" stroke-width="2.2" stroke-linecap="round"/>',
}
def ico(k, s=64): return f'<svg viewBox="0 0 24 24" width={s} height={s}>{IC[k]}</svg>'
X = """
.hub{position:relative;height:640px}
.hub svg.l{position:absolute;inset:0}
.core{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:150px;height:150px;border-radius:38px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 12px rgba(56,217,236,.12),0 0 100px rgba(56,217,236,.55)}
.core img{width:124px}
.nd{position:absolute;transform:translate(-50%,-50%);text-align:center;width:240px}
.it{width:104px;height:104px;margin:0 auto;border-radius:28px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px rgba(56,217,236,.12),0 0 40px rgba(56,217,236,.3)}
.nd b{display:block;font:600 30px 'DM Sans';margin-top:10px}.nd small{display:block;font:500 16px 'JetBrains Mono';letter-spacing:2px;color:#38d9ec;text-transform:uppercase;margin-top:2px}
.tag2{font:500 30px 'DM Sans';color:#c9cad2;text-align:center}
.map{display:flex;flex-direction:column;gap:14px}
.mr{display:flex;align-items:center;gap:22px;background:rgba(20,22,32,.88);border:1px solid rgba(255,255,255,.10);border-radius:20px;padding:20px 24px}
.mr .q{flex:1;font:500 31px/1.25 'DM Sans'}
.mr .ar{font:500 26px 'JetBrains Mono';color:#38d9ec}
.mr .to{display:flex;align-items:center;gap:12px;font:600 26px 'DM Sans';min-width:255px}
.mi{width:56px;height:56px;border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.pil{display:flex;align-items:center;gap:26px}
.pil .it{margin:0;width:120px;height:120px;border-radius:32px}
.pil .k{font-size:22px}.pil .nm{font:600 46px 'DM Sans';margin-top:4px}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:#38d9ec;box-shadow:0 0 12px #38d9ec;margin-right:10px}
.win{background:rgba(14,16,24,.94);border:1px solid rgba(255,255,255,.12);border-radius:22px;overflow:hidden}
.wb{display:flex;align-items:center;gap:10px;padding:14px 22px;border-bottom:1px solid rgba(255,255,255,.08);font:500 19px 'JetBrains Mono';color:#8d909c;letter-spacing:1px}
.wb i{width:12px;height:12px;border-radius:50%;background:#2a2d3a;display:inline-block}.wb span{margin-left:auto;color:#38d9ec}
.row{display:flex;align-items:center;gap:16px;padding:16px 22px;border-bottom:1px solid rgba(255,255,255,.06);font:500 26px 'DM Sans'}.row:last-child{border-bottom:0}
.row em{font-style:normal;margin-left:auto;font:500 18px 'JetBrains Mono';letter-spacing:1px;padding:7px 14px;border-radius:30px;white-space:nowrap}
.ok{background:rgba(56,217,236,.14);color:#38d9ec}.wt{background:rgba(180,140,255,.14);color:#c7aaff}.nw{background:rgba(255,255,255,.07);color:#c9cad2}
.blur{filter:blur(5px);color:#c9cad2}
.list{display:flex;flex-wrap:wrap;gap:12px}
.tag{font:500 24px 'DM Sans';padding:11px 20px;border-radius:40px;border:1px solid rgba(56,217,236,.35);background:rgba(56,217,236,.07)}
.res{font:500 27px 'DM Sans';color:#d6d7de;border-left:3px solid #38d9ec;padding-left:20px}.res b{color:#fff}
.bars{display:flex;align-items:flex-end;gap:14px;height:150px;padding:18px 22px 0}
.bars div{flex:1;border-radius:8px 8px 0 0;background:linear-gradient(180deg,#38d9ec,rgba(122,162,255,.35))}
.kp{display:flex;gap:12px;padding:18px 22px 0}.kp div{flex:1;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:14px;padding:14px}
.kp small{display:block;font:500 15px 'JetBrains Mono';letter-spacing:2px;color:#8d909c;text-transform:uppercase}.kp b{display:block;font:600 36px 'Cormorant Garamond';margin-top:4px}
.term{font:500 22px/1.75 'JetBrains Mono';padding:16px 24px;color:#c9cad2}.term b{color:#38d9ec;font-weight:500}.term u{text-decoration:none;color:#b48cff}
.door{background:rgba(20,22,32,.88);border:1px solid rgba(255,255,255,.12);border-radius:22px;padding:28px 32px}
.door.on{border:2px solid #38d9ec;box-shadow:0 0 60px rgba(56,217,236,.2);background:linear-gradient(90deg,rgba(56,217,236,.12),rgba(122,162,255,.04))}
.door .t{font:500 21px 'JetBrains Mono';color:#38d9ec;letter-spacing:3px;text-transform:uppercase}
.door b{display:block;font:600 40px 'DM Sans';margin-top:6px}.door p{font-size:28px;margin-top:6px;color:#b9bbc5}
.sim{font:500 17px 'JetBrains Mono';color:#6f7280;letter-spacing:1px}
.main{gap:26px!important}
"""
base.CSS = CSS + X
FAM = [('com', 'Comercial', 'vender'), ('rea', 'Reativa', 'recuperar'), ('ges', 'Gestão', 'controlar'), ('age', 'Agentes de IA', 'automatizar'), ('tra', 'Transformação', 'diagnosticar')]

def capa():
    W, H, r = 928, 640, 250
    cx, cy = W/2, H/2
    pts = [(cx + r*1.45*math.cos(math.radians(a)), cy + r*math.sin(math.radians(a))) for a in (-90, -18, 54, 126, 198)]
    lines = ''.join(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="url(#g)" stroke-width="3"/><circle cx="{cx+(x-cx)*.55:.0f}" cy="{cy+(y-cy)*.55:.0f}" r="6" fill="#8beaf5"/>' for x, y in pts)
    nd = ''.join(f'<div class=nd style="left:{x/W*100:.1f}%;top:{y/H*100:.1f}%"><div class=it>{ico(k)}</div><b>{n}</b><small>{v}</small></div>' for (k, n, v), (x, y) in zip(FAM, pts))
    hub = f'''<div class=hub><svg class=l viewBox="0 0 {W} {H}"><defs><linearGradient id=g gradientUnits=userSpaceOnUse x1=0 y1=0 x2={W} y2={H}><stop offset=0 stop-color="#38d9ec"/><stop offset=1 stop-color="#b48cff"/></linearGradient></defs>{lines}</svg>
<div class=core><img src="logo.png"></div>{nd}</div>'''
    return slide(1, T, f'''<div class=k>Hub de soluções · Dedikar IA</div>
<h1 style="font-size:84px">Cinco frentes. <i>Uma empresa conectada.</i></h1>{hub}
<div class=tag2>Venda mais. Reduza custos. Recupere seu tempo.</div>''', capa=True)

def mapa():
    rows = [('O lead chega e ninguém responde a tempo', 'com', 'Comercial'),
            ('O cliente antigo sumiu e não voltou', 'rea', 'Reativa'),
            ('Você não sabe quanto sobrou no mês', 'ges', 'Gestão'),
            ('A equipe vive presa em tarefa repetida', 'age', 'Agentes de IA'),
            ('Você não sabe por onde começar', 'tra', 'Transformação')]
    rr = ''.join(f'<div class=mr><div class=q>{q}</div><span class=ar>→</span><div class=to><div class=mi>{ico(k, 34)}</div>{n}</div></div>' for q, k, n in rows)
    return slide(2, T, f'<div class=k>Comece pelo problema</div><h2 style="font-size:78px">Qual é o desafio da <i>sua empresa?</i></h2><div class=map>{rr}</div>')

def pilar(i, k, nome, verbo, h, mock, tags, res):
    tg = ''.join(f'<span class=tag>{t}</span>' for t in tags)
    return slide(i, T, f'''<div class=pil><div class=it>{ico(k, 76)}</div><div><div class=k>0{i-2} · {verbo}</div><div class=nm>Dedikar {nome}</div></div></div>
<h2 style="font-size:72px">{h}</h2>{mock}<div class=list>{tg}</div><div class=res>{res}</div>''')

S3 = pilar(3, 'com', 'Comercial', 'vender', 'Nenhum cliente <i>sem resposta.</i>',
 '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;CRM · funil de vendas<span>● ao vivo</span></div>
<div class=row><span class=dot></span>Novo lead · site<span class=blur>&nbsp;Empresa ▒▒▒</span><em class=ok>respondido 00:47</em></div>
<div class=row><span class=dot></span>Qualificação no WhatsApp<em class=wt>agente atendendo</em></div>
<div class=row><span class=dot></span>Reunião marcada · ter 09h<em class=ok>convite enviado</em></div></div>''',
 ['CRM', 'Orion · prospecção', 'Agente de WhatsApp', 'Sites', 'Agendamento automático'],
 '<b>Para quem:</b> empresa que perde venda por demora ou falta de acompanhamento.')
S4 = pilar(4, 'rea', 'Reativa', 'recuperar', 'O cliente antigo <i>volta a comprar.</i>',
 '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Reativa · carteira<span>3 prontos</span></div>
<div class=row>Manutenção vencida há 7 meses<em class=nw>mensagem pronta</em></div>
<div class=row>Orçamento parado desde agosto<em class=wt>aguardando você</em></div>
<div class=row>Cliente voltou · serviço agendado<em class=ok>+ receita</em></div></div><div class=sim>Simulação com empresa e clientes fictícios.</div>''',
 ['Leitura da carteira', 'WhatsApp com sua aprovação', 'Relatório de receita'],
 '<b>Para quem:</b> empresa com carteira de clientes que compraram e pararam.')
S5 = pilar(5, 'ges', 'Gestão', 'controlar', 'Os números <i>num painel só.</i>',
 '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Painel financeiro<span>atualizado hoje</span></div>
<div class=kp><div><small>Entradas</small><b class=blur>R$ ▒▒.▒▒▒</b></div><div><small>A pagar</small><b class=blur>R$ ▒.▒▒▒</b></div><div><small>Caixa</small><b class=blur>R$ ▒▒.▒▒▒</b></div></div>
<div class=bars><div style="height:45%"></div><div style="height:62%"></div><div style="height:54%"></div><div style="height:78%"></div><div style="height:70%"></div><div style="height:92%"></div></div></div>''',
 ['Painel financeiro', 'DRE e fluxo de caixa', 'Indicadores', 'Painéis sob medida'],
 '<b>Para quem:</b> dono que decide no escuro e fecha conta no fim de semana.')
S6 = pilar(6, 'age', 'Agentes de IA', 'automatizar', 'Um time de IA <i>trabalhando por você.</i>',
 '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;dedikar:~$ agentes<span>● 4 ativos</span></div>
<div class=term><b>coordenadora</b> · distribuiu 12 tarefas<br><b>atendimento</b> · 31 conversas respondidas<br><b>marketing</b> · post de amanhã pronto<br><b>financeiro</b> · 2 cobranças <u>aguardando sua aprovação</u></div></div>''',
 ['Agentes de IA', 'Automação de processos', 'Assistente personalizado'],
 '<b>Regra da casa:</b> nada sai sem a aprovação do dono.')
S7 = pilar(7, 'tra', 'Transformação', 'diagnosticar', 'Primeiro entender. <i>Depois implantar.</i>',
 '''<div class=win><div class=wb><i></i><i></i><i></i>&nbsp;Plano de ação<span>3 etapas</span></div>
<div class=row><span class=dot></span>Diagnóstico de 45 min<em class=ok>gargalos mapeados</em></div>
<div class=row><span class=dot></span>Plano personalizado<em class=ok>prioridades</em></div>
<div class=row><span class=dot></span>Implantação e acompanhamento<em class=wt>resultado medido</em></div></div>''',
 ['Diagnóstico de 45 min', 'Consultoria de gestão', 'Sistemas sob medida'],
 '<b>Para quem:</b> empresa que sabe que precisa mudar, mas não sabe por onde.')
CTA = slide(8, T, '''<div class=k>Por onde começar</div><h2 style="font-size:80px">Escolha a sua <i>porta de entrada.</i></h2>
<div class="door on"><div class=t>15 min · online</div><b>Converse com nossa equipe</b><p>Você conta o desafio e vê as soluções funcionando.</p></div>
<div class=door><div class=t>45 min · com plano de ação</div><b>Diagnóstico de 45 min</b><p>Para quem quer um mapa completo de gargalos e oportunidades.</p></div>
<p style="font-size:33px">Agende em <b style="color:#38d9ec">dedikaria.com.br</b> ou chame no direct.</p>''', foot=('@dedikar.ia', 'Salve para consultar'))

if __name__ == '__main__':
    print(render('hub2', [capa(), mapa(), S3, S4, S5, S6, S7, CTA], sys.argv[1]))
