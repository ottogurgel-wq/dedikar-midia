"""Reels @dedikar.ia · lote 1 (17–20/12/2026), sem Reativa, CTA no diagnóstico.
Uso: python3 reels_1720.py <nome> [previa]"""
import sys, copy
from reel_premium import fazer
from reels_1521 import R as R0, CSS, TRI, topo, win, row, phone, shot, NOTA

def cta_diag(h='Comece 2027 <i class=g>com plano.</i>', k='[ Diagnóstico · 45 min ]'):
    return f"""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of>
<div class=k>{k}</div><div class=h style="margin-bottom:30px">{h}</div>
<div class=pr data-d=.3>R$ 197<small>até 31/12</small></div><div class=dp data-d=.6>a partir de janeiro, <b>R$ 597</b></div>
<div class=pill data-d=1.2 data-m=pop style="font-size:34px">Link na bio · dedikaria.com.br</div></div></div>"""

R = {}
# ---------- 17/12 · Seu Zé ep. 4 com final do Hub (sem Reativa) ----------
ze = copy.deepcopy(R0['SeuZe4'])
cenas = ze['cenas'][:5]
cenas.append(dict(t='Na Dedikar', tr='flip', sfx='meio_swish', html="""<div class=k>[ Dedikar · Hub de Soluções ]</div><div class=h data-d=.1>O lembrete <i class=g>vira sistema.</i></div>
<div style="margin-top:56px" data-d=.5><div class=pipe><div data-on=.7>CLIENTES</div><div data-on=1.1>VENCIMENTO</div><div data-on=1.5>SUA APROVAÇÃO</div><div data-on=1.9>WHATSAPP</div></div></div>
<div class="won" data-d=2.2 data-m=pop><u class=pulse data-rgb="61,220,151"></u>AVISADO ANTES DE QUEBRAR</div>
<div class=nota data-d=2.6>Seu Zé é um personagem fictício.</div>"""))
cenas.append(dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=cta_diag('Quem você esqueceu <i class=g>de lembrar?</i>')))
R['SeuZe4Hub'] = dict(voz='voz/2026-12-17_seu_ze_4_hub', topo=topo('SEU ZÉ · EP. 04'), cenas=cenas,
  ev=[e for e in ze['ev'] if e[0] < 5] + [(5, 'pop_card', 2.2, .45), (6, 'chime_cta', 1.2, .55)])

# ---------- 19/12 · Alerta ao empresário: governança de IA ----------
CHAT = lambda t, d: f'<div class=row data-d={d} data-m=right><div class=av>📋</div><div class=t><b>{t}</b><small>colado no chat · sem regra</small></div><span class="badge b-co">RISCO</span></div>'
R['AlertaIA'] = dict(voz='voz/2026-12-19_alerta_governanca', topo=topo('ALERTA AO EMPRESÁRIO', '255,181,71'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k am">[ Alerta ao empresário ]</div><div class=clk style="font-size:260px" data-d=.1 data-m=pop>⚠</div>
<div class=h data-d=.4>A IA da sua empresa <i class=g>tem dono?</i></div></div>"""),
 dict(t='Agora mesmo', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ Agora mesmo ]</div><div class="h md" data-d=.1>O que a sua equipe <i class=g>cola no chat.</i></div><div style="margin-top:50px">""" +
   win('chat de IA · uso livre', '<span class=co>● SEM REGRA</span>',
   CHAT('Planilha de clientes', .8) + CHAT('Contrato do fornecedor', 1.6) + CHAT('Folha de pagamento', 2.4), d=.3) + '<div class=nota data-d=3>cena ilustrativa</div></div>'),
 dict(t='Oitenta', tr='zoom', sfx='impacto_titulo', html="""<div style="text-align:center"><div class=k>[ Uso ]</div>
<div class=clk style="font-size:280px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff);-webkit-background-clip:text;background-clip:text" data-d=.1 data-m=pop><span data-cnt=86 data-t0=.2 data-du=1.4>0</span>%</div>
<div class="h md" data-d=.5>dizem que a empresa <i class=g>já usa IA.</i></div><div class=nota style="margin-top:30px" data-d=.8>KPMG · 2025 · brasileiros entrevistados</div></div>"""),
 dict(t='Num levantamento', tr='push', sfx='entrada_boom', html="""<div style="text-align:center"><div class="k co">[ Governança ]</div>
<div class=clk style="font-size:280px" data-d=.1 data-m=pop><span data-cnt=11 data-t0=.2 data-du=1.2>0</span>%</div>
<div class="h md" data-d=.5>atingem o critério <i class=g>de governança.</i></div><div class=nota style="margin-top:30px" data-d=.8>Leega · Raio-X da IA no Brasil · out/2026</div></div>"""),
 dict(t='Governança é', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Governança, sem burocracia ]</div><div class="h md" data-d=.1>Quatro perguntas <i class=g>respondidas.</i></div>
<div class=step data-d=.7 data-m=left><div class=nn>01</div><div><b>Quem usa</b><small>e com qual ferramenta</small></div></div>
<div class=step data-d=1.3 data-m=left><div class=nn>02</div><div><b>Para quê</b><small>o que está liberado e o que é proibido</small></div></div>
<div class=step data-d=1.9 data-m=left><div class=nn>03</div><div><b>Com quais dados</b><small>o que nunca sai da empresa</small></div></div>
<div class=step data-d=2.5 data-m=left><div class=nn>04</div><div><b>Quem responde</b><small>quando der errado</small></div></div>"""),
 dict(t='A Dedikar', tr='flash', sfx='impacto_titulo', html=cta_diag('IA com <i class=g>regra clara.</i>', '[ Dedikar Intelligence ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .8, .35), (1, 'pop_card', 1.6, .35), (1, 'pop_card', 2.4, .35), (2, 'contador', .2, .3), (3, 'contador', .2, .3),
       (4, 'pop_card', .7, .3), (4, 'pop_card', 1.3, .3), (4, 'pop_card', 1.9, .3), (4, 'pop_card', 2.5, .3), (5, 'chime_cta', 1.2, .55)])

# ---------- 20/12 · Dedikar Educação: rematrícula ----------
FAM = lambda n, s, b, c, d: row(n[:2].upper(), n, s, b, c, d)
R['EduRematricula'] = dict(voz='voz/2026-12-20_edu_rematricula', topo=topo('DEDIKAR EDUCAÇÃO', '241,158,175'), cenas=[
 dict(t=0, html="""<div class="k" style="color:#f19eaf">[ Rematrícula 2027 ]</div><div class=h data-d=.1>Dezembro. <i class=g>Rematrícula aberta.</i></div>
<div class=occ style="margin-top:80px;padding:0" data-d=.6><span class=mono style="font-size:22px;color:#7d869b">CONFIRMADAS</span><div class=tr><div class=fi data-w=58 data-t0=.8 data-du=2.0></div></div><div class=n style="width:130px"><span data-cnt=58 data-t0=.8 data-du=2.0 data-suf="%">0</span></div></div>"""),
 dict(t='Quantas', tr='wipe', sfx='meio_scanner', html="""<div class="k co">[ Quem ainda não confirmou ]</div><div class="h md" data-d=.1>A lista que <i class=g>ninguém tem.</i></div><div style="margin-top:50px">""" +
   win('rematrícula · 2027', '<span class=am>PENDENTES</span>',
   FAM('Família Souza', '3º ano · 2 filhos', 'SEM RESPOSTA', 'b-co', .6) + FAM('Família Lima', '5º ano', 'VAI PENSAR', 'b-am', 1.1) +
   FAM('Família Rocha', 'infantil 4', 'SEM RESPOSTA', 'b-co', 1.6) + FAM('Família Alves', '8º ano', 'PEDIU DESCONTO', 'b-li', 2.1), d=.3) + NOTA + '</div>'),
 dict(t='A secretaria', tr='push', sfx='entrada_boom', html="""<div class="k co">[ Hoje ]</div><div class="h md" data-d=.1>Liga uma por uma. <i class=g>Anota no caderno.</i></div>
<div class=src style="grid-template-columns:1fr 1fr 1fr"><div data-d=.6 data-m=pop><i>📞</i>LIGAÇÃO</div><div data-d=.9 data-m=pop><i>💬</i>MENSAGEM</div><div data-d=1.2 data-m=pop><i>📒</i>CADERNO</div></div>"""),
 dict(t='E janeiro', tr='zoom', sfx='meio_relogio', html="""<div style="text-align:center"><div class="k am">[ Janeiro ]</div><div class=clk style="font-size:220px" data-d=.1 data-m=pop>?</div>
<div class=h data-d=.4>Vaga ocupada <i class=g>ou livre?</i></div></div>"""),
 dict(t='A Dedikar', tr='iris', sfx='entrada_reveal', html="""<div class="k" style="color:#f19eaf">[ Dedikar Educação ]</div><div class="h md" data-d=.1>Cada família <i class=g>no lugar certo.</i></div>
<div style="margin-top:50px" data-d=.4><div class=pipe><div data-on=.8>LISTA</div><div data-on=1.4>MENSAGEM</div><div data-on=2.0>RESPOSTA</div><div data-on=2.6>PAINEL</div></div></div>""" +
   phone('Família Lima', [('me', 'Oi, Carla! A rematrícula do Pedro para o 6º ano está aberta. Posso reservar a vaga dele?', '19:02 ✓✓', 1.0), ('ele', 'Pode sim! Me manda o boleto.', '19:20', 2.2)], .6)),
 dict(t='Estamos', tr='flash', sfx='impacto_titulo', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=cta>
<div class=k style="color:#f19eaf">[ Dedikar Educação ]</div><div class=h>Escolas de Recife <i class=g>e região.</i></div>
<div class=pill style="margin-top:44px;font-size:34px" data-d=.6 data-m=pop>Fale com a gente · link na bio</div></div></div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'contador', .8, .3), (1, 'pop_card', .6, .3), (1, 'pop_card', 1.6, .3), (2, 'pop_card', .6, .3), (2, 'pop_card', 1.2, .3),
       (4, 'meio_bolha', 1.0, .4), (4, 'fecho_mensagem', 2.2, .45), (5, 'chime_cta', .6, .55)])

if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], extra_css=c.get('css', CSS), topo=c['topo'], previa=[(k, 2.6) for k in range(len(c['cenas']))])
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TRI, extra_css=c.get('css', CSS), topo=c['topo'])
