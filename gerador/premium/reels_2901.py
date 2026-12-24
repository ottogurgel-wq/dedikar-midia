"""Reels sem preço · 26/12/2026 a 04/01/2027 (decisão do Otto em 24/12). Som: pacote 2027.
Uso: python3 reels_2901.py <nome> [previa]"""
import sys, os, copy
sys.path.insert(0, '/home/claude/dedikar-midia/gerador')
from reel_premium import fazer
from reels_1521 import CSS, topo, win, row, phone, shot, OGCSS, TOPO_OG, nb, NOTA, ZE
from cta2027 import cta_reel
import reels_2227, reels_2831

R = {}
# ---------- refeitos sem preço ----------
c = copy.deepcopy(reels_2227.R['AlertaCaixa']); c['voz'] = 'voz/2026-12-26_alerta_caixa_janeiro_v2'
c['cenas'][-1]['html'] = cta_reel('Janeiro <i class=g>numa tela.</i>', '[ Dedikar Gestão ]'); c['trilha'] = 'ambient'; R['AlertaCaixa'] = c

c = copy.deepcopy(reels_2831.R['IAInvisivel']); c['voz'] = 'voz/2026-12-28_ia_invisivel_v2'
c['cenas'][-1].update(t='A Dedikar', html=cta_reel('Torne a IA <i class=g>visível.</i>', '[ Dedikar Intelligence ]')); c['trilha'] = 'pulse'; R['IAInvisivel'] = c

c = copy.deepcopy(reels_2831.R['Hub6']); c['voz'] = 'voz/2026-12-29_hub_6_v2'
c['cenas'][3]['html'] = """<div class=k>[ Por onde começar ]</div><div class=h data-d=.1>Tudo começa numa <i class=g>conversa.</i></div>
<div class=step data-d=.8 data-m=left><div class=nn>01</div><div><b>Você conta onde trava</b><small>a rotina real da sua empresa</small></div></div>
<div class=step data-d=1.8 data-m=left><div class=nn>02</div><div><b>A gente mostra por onde começar</b><small>com o que já entregamos para outras empresas</small></div></div>"""
c['cenas'][4].update(t='Agende', html=cta_reel('Comece pelo <i class=g>certo.</i>', '[ Hub de Soluções ]'))
c['ev'] = [e for e in c['ev'] if e[1] != 'meio_relogio'] + [(3, 'pop_card', .8, .3), (3, 'pop_card', 1.8, .3)]; c['trilha'] = 'glitch'; R['Hub6'] = c

c = copy.deepcopy(reels_2831.R['GestaoPortal']); c['voz'] = 'voz/2026-12-30_gestao_portal_v2'
c['cenas'][-1].update(t='Quer isso', html=cta_reel('A sua empresa <i class=g>numa tela.</i>', '[ Dedikar Gestão ]')); c['trilha'] = 'ambient'; R['GestaoPortal'] = c

# ---------- 01/01 · Janeiro chegou: 3 tarefas que o sistema tira da sua mão ----------
R['Janeiro3'] = dict(voz='voz/2027-01-01_janeiro_3_tarefas', topo=topo('JANEIRO · 2027', '56,217,236'), trilha='pulse', cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class=k>[ Janeiro chegou ]</div><div class=clk style="font-size:220px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff);-webkit-background-clip:text;background-clip:text" data-d=.1 data-m=pop>3</div>
<div class=h data-d=.4>tarefas que você ainda faz <i class=g>na mão.</i></div></div>"""),
 dict(t='Primeira', tr='wipe', sfx='entrada_glitch', html="""<div class=k>[ 01 · Quem chamou no recesso ]</div><div class="h md" data-d=.1>Cada contato no CRM, <i class=g>com origem e etapa.</i></div><div style="margin-top:44px">""" + shot('crm-dedikar', 'dedikar crm · dados de demonstração', .4) + '</div>'),
 dict(t='Segunda', tr='push', sfx='meio_swish', html="""<div class=k>[ 02 · A lista de prospecção ]</div><div class="h md" data-d=.1>Empresas por região e segmento, <i class=g>lista pronta.</i></div><div style="margin-top:44px">""" + shot('orion-buscar-anon', 'orion · buscar empresas', .4) + '</div>'),
 dict(t='Terceira', tr='zoom', sfx='meio_camera', html="""<div class=k>[ 03 · Quem respondeu ]</div><div class="h md" data-d=.1>Interesse primeiro. <i class=g>Curioso depois.</i></div><div style="margin-top:44px">""" + shot('orion-respostas-anon', 'orion · respostas classificadas', .4) + '</div>'),
 dict(t='Isso', tr='iris', sfx='impacto_titulo', html="""<div style="text-align:center"><div class="k gr">[ Em janeiro ]</div><div class=h data-d=.1>Tempo que volta <i class=g>para você.</i></div>
<div class=won data-d=.8 data-m=pop><u class=pulse data-rgb="61,220,151"></u>TELAS REAIS · DADOS DE DEMONSTRAÇÃO</div></div>"""),
 dict(t='Quer ver', tr='flash', sfx='impacto_titulo', html=cta_reel('Janeiro <i class=g>sem trabalho braçal.</i>')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'meio_camera', .4, .35), (2, 'meio_camera', .4, .35), (4, 'fecho_sucesso', .8, .45), (5, 'chime_cta', 1.0, .55)])

# ---------- 02/01 · Pousada em janeiro ----------
R['Pousada'] = dict(voz='voz/2027-01-02_pousada_janeiro', topo=topo('ALTA TEMPORADA', '255,181,71'), trilha='glitch', cenas=[
 dict(t=0, html="""<div class="k am">[ Pousada em janeiro ]</div><div class=h data-d=.1>Pousada lotada. <i class=g>WhatsApp também.</i></div>""" +
   phone('Hóspedes · 14 conversas', [('ele', 'Tem quarto de 10 a 14/01? Quanto fica?', '08:02', .6), ('ele', 'Manda foto do quarto com varanda 🙏', '08:05', 1.3), ('ele', 'Que horas é o café?', '08:07', 2.0), ('ele', 'Oi?? Alguém aí?', '09:15', 2.7)], .2) + NOTA),
 dict(t='Quem responde', tr='wipe', sfx='entrada_glitch', html="""<div style="text-align:center"><div class="k co">[ A regra da alta temporada ]</div><div class=clk style="font-size:200px" data-d=.1 data-m=pop>5min</div>
<div class=h data-d=.4>Quem responde rápido <i class=g>fecha.</i></div></div>"""),
 dict(t='E no meio', tr='push', sfx='meio_relogio', html="""<div class="k co">[ No meio da correria ]</div><div class="h md" data-d=.1>Quem perguntou e não fechou <i class=g>some.</i></div><div style="margin-top:44px">""" +
   win('anotações da recepção', '<span class=co>● SEM REGISTRO</span>', row('??', 'Casal · réveillon', 'perguntou preço · sem retorno', 'PERDIDO', 'b-co', .4) + row('??', 'Família · 4 pessoas', 'pediu foto · sem retorno', 'PERDIDO', 'b-co', 1.2) + row('??', 'Grupo · 3 quartos', 'quis data · sem retorno', 'PERDIDO', 'b-co', 2.0)) + '<div class=nota data-d=2.6>cena ilustrativa</div></div>'),
 dict(t='Alta', tr='zoom', sfx='impacto_titulo', html="""<div style="text-align:center"><div class="k am">[ Alta temporada ]</div><div class=h data-d=.1>Não perdoa <i class=g>improviso.</i></div></div>"""),
 dict(t='Numa', tr='iris', sfx='meio_camera', html="""<div class="k gr">[ Pousada real · cliente Dedikar ]</div><div class="h md" data-d=.1>De onde vem cada reserva, <i class=g>num painel.</i></div><div style="margin-top:44px">""" + shot('pousada', 'painel · pousada · valores ocultos', .4) + '<div class=nota data-d=1.6>tela real · dados protegidos</div></div>'),
 dict(t='Quer ver', tr='flash', sfx='impacto_titulo', html=cta_reel('Alta temporada <i class=g>para lotar.</i>')),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'meio_bolha', .6, .35), (0, 'meio_bolha', 1.3, .35), (0, 'meio_bolha', 2.0, .35), (0, 'meio_bolha', 2.7, .35), (2, 'pop_card', .4, .3), (2, 'pop_card', 1.2, .3), (2, 'pop_card', 2.0, .3), (4, 'meio_camera', .4, .35), (5, 'chime_cta', 1.0, .55)])

# ---------- 03/01 · Seu Zé ep. 6: o cliente que sumiu em dezembro ----------
R['SeuZe6'] = dict(voz='voz/2027-01-03_seu_ze_6', topo=topo('SEU ZÉ · EP. 06'), trilha='ambient', cenas=[
 dict(t=0, html=f"""<div class="k am">[ Seu Zé · episódio 06 ]</div><div class=h data-d=.1>O cliente que sumiu <i class=g>em dezembro.</i></div>
<img class=ze src="{ZE}intro.png" style="right:90px;top:520px;width:400px" data-d=.6 data-m=right>"""),
 dict(t='A Dona', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Todo mês, sem falhar ]</div><div class="h md" data-d=.1>Dona Lúcia: <i class=g>manutenção mensal.</i></div><div style="margin-top:44px">""" +
   win('agenda do Seu Zé · Dona Lúcia', '<span class=ok>● CLIENTE FIEL</span>', row('JUL', 'Manutenção · ar da loja', 'chamou dia 05', 'FEITO', 'b-gr', .4) + row('AGO', 'Manutenção · ar da loja', 'chamou dia 04', 'FEITO', 'b-gr', .9) + row('SET', 'Manutenção · ar da loja', 'chamou dia 06', 'FEITO', 'b-gr', 1.4) + row('NOV', 'Manutenção · ar da loja', 'chamou dia 05', 'FEITO', 'b-gr', 1.9)) + NOTA + '</div>'),
 dict(t='Em dezembro', tr='zoom', sfx='meio_relogio', html="""<div style="text-align:center"><div class="k co">[ Dezembro ]</div><div class=clk style="font-size:220px" data-d=.1 data-m=pop>…</div>
<div class=h data-d=.4>Ela não chamou. <i class=g>Ninguém percebeu.</i></div></div>"""),
 dict(t='Em janeiro', tr='push', sfx='entrada_boom', html=f"""<div class="k co">[ Janeiro ]</div>""" +
   phone('Dona Lúcia', [('me', 'Bom dia, Dona Lúcia! Vamos marcar a manutenção de janeiro?', '08:30 ✓✓', .3), ('ele', 'Ah, Seu Zé… fechei com outra empresa. Eles me ligaram primeiro. 😕', '08:52', 1.4)], .1)),
 dict(t='Cliente fiel', tr='flip', sfx='impacto_titulo', html=f"""<div style="text-align:center"><div class="k am">[ A lição ]</div><div class=h data-d=.1>Cliente fiel não avisa <i class=g>que vai embora.</i></div>
<div class="h md" style="margin-top:40px;color:#aab2c5" data-d=1.4>Ele só para de chamar.</div></div>
<img class=ze src="{ZE}cansado.png" style="left:380px;top:600px;width:320px" data-d=.6 data-m=pop>"""),
 dict(t='Um aviso', tr='iris', sfx='entrada_reveal', html="""<div class="k gr">[ Com o sistema certo ]</div><div class="h md" data-d=.1>O aviso <i class=g>no dia certo.</i></div><div style="margin-top:50px">""" +
   win('alerta · clientes fiéis', '<span class=am>● FORA DO PRAZO</span>', row('DL', 'Dona Lúcia', 'sempre chama até o dia 06 · hoje é dia 09', 'LIGAR HOJE', 'b-co', .6)) +
   '</div><div class=nota data-d=2.0>Seu Zé e Dona Lúcia são personagens fictícios.</div>'),
 dict(t='Quantos', tr='flash', sfx='impacto_titulo', html=cta_reel('Quantos clientes <i class=g>estão sumindo?</i>')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .3), (1, 'pop_card', .9, .3), (1, 'pop_card', 1.4, .3), (1, 'pop_card', 1.9, .3), (3, 'meio_bolha', .3, .4), (3, 'meio_bolha', 1.4, .4), (5, 'digitacao_etiqueta', .6, .35), (6, 'chime_cta', 1.0, .55)])

# ---------- 04/01 · Você é o gargalo da sua empresa ----------
def notif(quem, txt, d): return row('⚠', quem, txt, 'ESPERANDO VOCÊ', 'b-co', d)
R['Gargalo'] = dict(voz='voz/2027-01-04_gargalo', topo=topo('DOR DO DONO', '255,93,93'), trilha='pulse', cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k co">[ Pergunta honesta ]</div><div class=h data-d=.1>Se você tirar uma semana de férias, <i class=g>a empresa para?</i></div></div>"""),
 dict(t='Se a resposta', tr='zoom', sfx='impacto_titulo', html="""<div style="text-align:center"><div class="k co">[ Se a resposta é sim ]</div><div class="h md" data-d=.1>O problema não é a equipe.</div><div class=h style="margin-top:60px" data-d=1.9>O gargalo</div>
<div class=h style="margin-top:20px;font-size:150px!important" data-d=2.5><i class=g>é você.</i></div></div>"""),
 dict(t='Todo orçamento', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ Tudo passa por você ]</div><div class="h md" data-d=.1>A fila que só <i class=g>você destrava.</i></div><div style="margin-top:44px">""" +
   win('pendências do dono · hoje', '<span class=co>● 3 PARADAS</span>', notif('Vendas', 'orçamento aguardando o seu ok', .5) + notif('Comercial', 'desconto aguardando aprovação', 1.6) + notif('Atendimento', 'dúvida de cliente no seu WhatsApp', 2.7)) + '<div class=nota data-d=3.2>cena ilustrativa</div></div>'),
 dict(t='Você trabalha', tr='push', sfx='meio_relogio', html="""<div style="text-align:center"><div class="k am">[ O teto ]</div><div class=h data-d=.1>A empresa cresce até onde <i class=g>você aguenta.</i></div></div>"""),
 dict(t='Sair', tr='iris', sfx='entrada_reveal', html="""<div class="k gr">[ Sair do gargalo ]</div><div class="h md" data-d=.1>Não é trabalhar <i class=g>mais.</i></div>
<div class=step data-d=.8 data-m=left><div class=nn>01</div><div><b>Processo</b><small>cada um sabe o que fazer</small></div></div>
<div class=step data-d=1.4 data-m=left><div class=nn>02</div><div><b>Regra</b><small>até onde cada um decide</small></div></div>
<div class=step data-d=2.0 data-m=left><div class=nn>03</div><div><b>Sistema</b><small>que avisa sem você perguntar</small></div></div>"""),
 dict(t='A consultoria', tr='flip', sfx='impacto_titulo', html="""<div style="text-align:center"><div class=k>[ Dedikar · Consultoria ]</div><div class=h data-d=.1>Começa pelo que mais <i class=g>depende de você.</i></div></div>"""),
 dict(t='Quer começar', tr='flash', sfx='impacto_titulo', html=cta_reel('2027 <i class=g>sem gargalo.</i>')),
], ev=[(1, 'contador', 2.5, .35), (2, 'pop_card', .5, .3), (2, 'pop_card', 1.6, .3), (2, 'pop_card', 2.7, .3), (4, 'pop_card', .8, .3), (4, 'pop_card', 1.4, .3), (4, 'pop_card', 2.0, .3), (6, 'chime_cta', 1.0, .55)])

# ---------- 02/01 · @ottogurgel.ofc · O que eu parei de fazer em 2026 ----------
R['OG_Parei'] = dict(voz='voz/2027-01-02_parei_de_fazer_otto', topo=TOPO_OG, css=OGCSS, trilha='ambient', cenas=[
 dict(t=0, html="""<div class=k>[ Liderança ]</div><div class=h data-d=.1>3 coisas que eu <i class=g>parei de fazer</i> em 2026.</div>"""),
 dict(t='Um parei', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ 1 ]</div><div class="h md" data-d=.1>Responder tudo <i class=g>na hora.</i></div>""" + nb('22h', 'Espera até de manhã', 'e nada quebrou')),
 dict(t='Dois parei', tr='push', sfx='meio_swish', html="""<div class=k>[ 2 ]</div><div class="h md" data-d=.1>Resolver o problema <i class=g>que era do time.</i></div>""" + nb('?', 'Agora eu pergunto', '“E o que você sugere?”')),
 dict(t='Três parei', tr='push', sfx='meio_swish', html="""<div class=k>[ 3 ]</div><div class="h md" data-d=.1>Marcar reunião <i class=g>sem pauta.</i></div>""" + nb('✕', 'Sem pauta', 'não tem reunião')),
 dict(t='Parar', tr='zoom', sfx='impacto_titulo', html="""<div class=k>[ Em 2027 ]</div><div class=h data-d=.1>Parar também <i class=g>é decisão.</i></div>
<div class="h md" style="margin-top:80px;font-size:54px!important;color:#b9c6ee" data-d=1.6>O que você vai parar de fazer? Comenta aqui.</div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .4), (2, 'pop_card', .4, .4), (3, 'pop_card', .4, .4), (4, 'fecho_sucesso', 1.6, .4)])

TR = '/home/claude/dedikar-midia/trilhas/2027/loop_{}.mp3'
os.environ.setdefault('SFXDIR', '/home/claude/dedikar-midia/sfx2027n/')
if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    kw = dict(extra_css=c.get('css', CSS), topo=c['topo'])
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], previa=[(k, 2.8) for k in range(len(c['cenas']))], **kw)
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TR.format(c['trilha']), **kw)
