"""Reels @dedikar.ia · lote 2 (22–27/12/2026), sem Reativa, CTA no diagnóstico.
Uso: python3 reels_2227.py <nome> [previa]"""
import sys
from reel_premium import fazer
from reels_1521 import CSS, TRI, topo, win, row, phone, NOTA
from reels_1720 import cta_diag

ZE = '/home/claude/dedikar-midia/dedikar/2026-12-10-reel-seu-ze-reativa/zé_'
R = {}
def regra(n, t, s, d=.5): return f'<div class=step data-d={d} data-m=left><div class=nn>{n:02d}</div><div><b>{t}</b><small>{s}</small></div></div>'

# ---------- 22/12 · Política de uso de IA em 5 regras ----------
R['Gov5'] = dict(voz='voz/2026-12-22_gov_5_regras', topo=topo('GOVERNANÇA DE IA', '178,154,255'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k li">[ Dedikar Intelligence ]</div><div class=clk style="font-size:280px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff);-webkit-background-clip:text;background-clip:text" data-d=.1 data-m=pop>5</div>
<div class=h data-d=.4>regras de uso <i class=g>de IA.</i></div></div>"""),
 dict(t='Um', tr='wipe', sfx='entrada_reveal', html='<div class=k>[ Regra 1 ]</div><div class="h md" data-d=.1>Só ferramentas <i class=g>aprovadas.</i></div>' + regra(1, 'Lista oficial', 'o que a empresa paga e conhece', .6)),
 dict(t='Dois', tr='push', sfx='meio_swish', html='<div class="k co">[ Regra 2 ]</div><div class="h md" data-d=.1>Dado sensível <i class=g>não entra.</i></div>' + regra(2, 'Cliente, contrato e salário', 'nunca em ferramenta aberta', .6)),
 dict(t='Três', tr='push', sfx='meio_swish', html='<div class=k>[ Regra 3 ]</div><div class="h md" data-d=.1>Uma pessoa <i class=g>confere antes.</i></div>' + regra(3, 'Tudo que vai para o cliente', 'passa por alguém antes de sair', .6)),
 dict(t='Quatro', tr='push', sfx='meio_swish', html='<div class=k>[ Regra 4 ]</div><div class="h md" data-d=.1>Toda ferramenta <i class=g>tem dono.</i></div>' + regra(4, 'Um responsável por ferramenta', 'que sabe o que ela faz e quanto custa', .6)),
 dict(t='deu', tr='push', sfx='meio_swish', html='<div class="k gr">[ Regra 5 ]</div><div class="h md" data-d=.1>Errou? <i class=g>Registra e corrige.</i></div>' + regra(5, 'Sem caça às bruxas', 'o erro vira regra melhor', .6)),
 dict(t='Cabe', tr='zoom', sfx='impacto_titulo', html="""<div class=k>[ Política de uso de IA ]</div><div class=h data-d=.1>Cabe <i class=g>numa página.</i></div>
<div class=won data-d=.6 data-m=pop><u class=pulse data-rgb="61,220,151"></u>E PROTEGE A SUA EMPRESA</div>"""),
 dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=cta_diag('IA com <i class=g>regra clara.</i>', '[ Dedikar Intelligence ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .6, .35), (2, 'pop_card', .6, .35), (3, 'pop_card', .6, .35), (4, 'pop_card', .6, .35), (5, 'pop_card', .6, .35), (6, 'fecho_sucesso', .6, .45), (7, 'chime_cta', 1.2, .55)])

# ---------- 23/12 · Seu Zé ep. 5: o orçamento que ninguém cobrou ----------
R['SeuZe5'] = dict(voz='voz/2026-12-23_seu_ze_5', topo=topo('SEU ZÉ · EP. 05'), cenas=[
 dict(t=0, html=f"""<div class="k am">[ Seu Zé · episódio 05 ]</div><div class=h data-d=.1>O orçamento <i class=g>esquecido.</i></div>
<img class=ze src="{ZE}intro.png" style="right:90px;top:600px;width:430px" data-d=.6 data-m=right>"""),
 dict(t='Segunda-feira', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Segunda-feira ]</div><div class="h md" data-d=.1>Pedido de orçamento: <i class=g>10 aparelhos.</i></div>""" +
   phone('Cliente · empresa', [('ele', 'Bom dia! Preciso da limpeza de 10 splits. Me manda um orçamento?', '08:40', .5)], .2) + NOTA),
 dict(t='Seu Zé mandou', tr='push', sfx='meio_swish', html="""<div class="k gr">[ Terça-feira ]</div><div class="h md" data-d=.1>Orçamento <i class=g>enviado.</i></div>""" +
   phone('Cliente · empresa', [('me', 'Segue o orçamento da limpeza dos 10 aparelhos. 📄', '10:12 ✓✓', .3), ('ele', 'Vou ver e te falo.', '10:30', 1.4)], .1)),
 dict(t='Ninguém', tr='zoom', sfx='meio_relogio', html="""<div style="text-align:center"><div class="k co">[ Quarta · quinta ]</div><div class=clk style="font-size:220px" data-d=.1 data-m=pop>…</div>
<div class=h data-d=.4>Ninguém falou <i class=g>mais nada.</i></div></div>"""),
 dict(t='Na sexta', tr='push', sfx='entrada_boom', html=f"""<div class="k co">[ Sexta-feira ]</div><div class="h md" data-d=.1>A van do concorrente <i class=g>na porta.</i></div>
<img class=ze src="{ZE}cansado.png" style="left:310px;top:620px;width:440px" data-d=.4 data-m=pop>"""),
 dict(t='Não foi', tr='flip', sfx='impacto_titulo', html="""<div style="text-align:center"><div class="k am">[ O motivo ]</div><div class=h data-d=.1>Não foi o preço.</div>
<div class=h style="margin-top:30px" data-d=1.2><i class=g>Foi o silêncio.</i></div></div>"""),
 dict(t='Um lembrete', tr='iris', sfx='entrada_reveal', html="""<div class="k gr">[ Com o sistema certo ]</div><div class="h md" data-d=.1>O lembrete <i class=g>no dia certo.</i></div><div style="margin-top:50px">""" +
   win('follow-up · quinta 09:00', '<span class=ok>● LEMBRETE</span>', """<div class=msgbox><div class=wa><span data-typ="Oi! Conseguiu ver o orçamento da limpeza? Consigo encaixar a equipe já na semana que vem." data-t0=.8 data-cps=44></span></div></div>""", 'gb') +
   '</div><div class=nota data-d=2.6>Seu Zé é um personagem fictício.</div>'),
 dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=cta_diag('Quantos orçamentos <i class=g>estão parados?</i>')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'meio_bolha', .5, .4), (2, 'meio_bolha', .3, .4), (2, 'meio_bolha', 1.4, .4), (4, 'meio_tecla', .4, .3), (6, 'digitacao_etiqueta', .8, .35), (7, 'chime_cta', 1.2, .55)])

# ---------- 26/12 · Alerta: o caixa de janeiro ----------
def linha(t, v, c, d): return f'<div class=opp data-d={d} data-m=right><span class=pp>{t}</span><b>{v}</b><span class="badge {c}">{"SAI" if c == "b-co" else "ENTRA"}</span></div>'
R['AlertaCaixa'] = dict(voz='voz/2026-12-26_alerta_caixa_janeiro', topo=topo('ALERTA AO EMPRESÁRIO', '255,181,71'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k am">[ Alerta ao empresário ]</div><div class=clk style="font-size:200px" data-d=.1 data-m=pop>JAN</div>
<div class=h data-d=.4>O mês em que o caixa <i class=g>mais aperta.</i></div></div>"""),
 dict(t='O décimo', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ O que já saiu e o que chega ]</div><div class="h md" data-d=.1>Tudo ao <i class=g>mesmo tempo.</i></div><div style="margin-top:44px">""" +
   win('caixa · janeiro', '<span class=co>ATENÇÃO</span>', linha('DEZ', '13º salário', 'b-co', .5) + linha('DEZ', 'Férias da equipe', 'b-co', 1.0) + linha('JAN', 'Impostos e taxas do início do ano', 'b-co', 1.5) + linha('JAN', 'Cliente de recesso: vendas mais lentas', 'b-co', 2.0)) + '<div class=nota data-d=2.4>exemplo ilustrativo</div></div>'),
 dict(t='Se você', tr='zoom', sfx='meio_relogio', html="""<div style="text-align:center"><div class="k co">[ Sem previsão ]</div><div class=clk style="font-size:220px" data-d=.1 data-m=pop>?</div>
<div class=h data-d=.4>Janeiro decide <i class=g>por você.</i></div></div>"""),
 dict(t='Faça agora', tr='push', sfx='entrada_reveal', html="""<div class="k gr">[ Faça agora ]</div><div class="h md" data-d=.1>Três listas, <i class=g>com data.</i></div>
<div class=step data-d=.7 data-m=left><div class=nn>01</div><div><b>O que vence</b><small>contas, impostos e folha</small></div></div>
<div class=step data-d=1.3 data-m=left><div class=nn>02</div><div><b>O que tem para receber</b><small>de quem e quando</small></div></div>
<div class=step data-d=1.9 data-m=left><div class=nn>03</div><div><b>A data de cada um</b><small>semana a semana, até fevereiro</small></div></div>"""),
 dict(t='A Dedikar', tr='flash', sfx='impacto_titulo', html=cta_diag('Janeiro <i class=g>numa tela.</i>', '[ Dedikar Gestão ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .5, .3), (1, 'pop_card', 1.0, .3), (1, 'pop_card', 1.5, .3), (1, 'pop_card', 2.0, .3), (3, 'pop_card', .7, .3), (3, 'pop_card', 1.3, .3), (3, 'pop_card', 1.9, .3), (4, 'chime_cta', 1.2, .55)])

if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], extra_css=c.get('css', CSS), topo=c['topo'], previa=[(k, 2.6) for k in range(len(c['cenas']))])
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TRI, extra_css=c.get('css', CSS), topo=c['topo'])
