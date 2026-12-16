"""Reels · lote 3 (28–31/12/2026). Uso: python3 reels_2831.py <nome> [previa]"""
import sys
from reel_premium import fazer
from reels_1521 import CSS, TRI, topo, win, row, shot, OGCSS, TOPO_OG, nb
from reels_1720 import cta_diag

R = {}
# ---------- 28/12 · IA invisível ----------
def uso(av, quem, o_que, d): return row(av, quem, o_que, 'SEM REGRA', 'b-co', d)
R['IAInvisivel'] = dict(voz='voz/2026-12-28_ia_invisivel', topo=topo('ALERTA AO EMPRESÁRIO', '255,181,71'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k am">[ Alerta ao empresário ]</div><div class=clk style="font-size:220px" data-d=.1 data-m=pop>👁</div>
<div class=h data-d=.4>Qual IA a sua empresa <i class=g>usa de verdade?</i></div></div>"""),
 dict(t='O vendedor', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ O que ninguém vê ]</div><div class="h md" data-d=.1>Cada um com <i class=g>a sua ferramenta.</i></div><div style="margin-top:44px">""" +
   win('uso de IA · levantamento', '<span class=co>● SEM REGISTRO</span>', uso('VE', 'Vendedor', 'app para escrever proposta', .4) + uso('FI', 'Financeiro', 'outro app para ler planilha', 2.4) + uso('AT', 'Atendimento', 'conversa de cliente em chat gratuito', 4.4)) +
   '<div class=nota data-d=5>cena ilustrativa</div></div>'),
 dict(t='Ninguém', tr='zoom', sfx='impacto_titulo', html="""<div style="text-align:center"><div class="k co">[ Ninguém pediu permissão ]</div><div class=h data-d=.1>Isso tem nome:</div>
<div class=h style="margin-top:20px" data-d=1.2><i class=g>IA invisível.</i></div></div>"""),
 dict(t='O primeiro', tr='push', sfx='entrada_reveal', html="""<div class="k gr">[ O primeiro passo ]</div><div class="h md" data-d=.1>Uma lista <i class=g>simples.</i></div>
<div class=step data-d=.6 data-m=left><div class=nn>01</div><div><b>Quem usa</b><small>pessoa e área</small></div></div>
<div class=step data-d=1.2 data-m=left><div class=nn>02</div><div><b>Qual ferramenta</b><small>gratuita ou paga</small></div></div>
<div class=step data-d=1.8 data-m=left><div class=nn>03</div><div><b>Com quais dados</b><small>o que entra nela</small></div></div>"""),
 dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=cta_diag('Torne a IA <i class=g>visível.</i>', '[ Dedikar Intelligence ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .3), (1, 'pop_card', 2.4, .3), (1, 'pop_card', 4.4, .3), (3, 'pop_card', .6, .3), (3, 'pop_card', 1.2, .3), (3, 'pop_card', 1.8, .3), (4, 'chime_cta', 1.2, .55)])

# ---------- 29/12 · Hub: 6 soluções, 1 parceiro ----------
PIL = [('com', 'Comercial', 'vender mais', '#38D9EC'), ('rea', 'Reativa', 'trazer de volta quem sumiu', '#43DFAF'), ('ges', 'Gestão', 'controlar o caixa', '#649DFF'),
       ('int', 'Intelligence', 'automatizar com regra', '#B29AFF'), ('tra', 'Transformação', 'evoluir a empresa inteira', '#F1BF79'), ('edu', 'Educação', 'escolas que querem crescer', '#F19EAF')]
def pil(i, d): k, n, v, c = PIL[i]; return f'<div class=step data-d={d} data-m=left style="border-color:{c}55"><div class=nn style="color:{c}">{i+1:02d}</div><div><b>{n}</b><small>{v}</small></div></div>'
R['Hub6'] = dict(voz='voz/2026-12-29_hub_6', topo=topo('HUB DE SOLUÇÕES', '56,217,236'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class=k>[ Dedikar · Hub de Soluções ]</div><div class=clk style="font-size:300px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff);-webkit-background-clip:text;background-clip:text" data-d=.1 data-m=pop>6</div>
<div class=h data-d=.4>soluções. <i class=g>Um parceiro.</i></div></div>"""),
 dict(t='Comercial', tr='wipe', sfx='entrada_reveal', html='<div class=k>[ Os seis pilares ]</div>' + pil(0, .1) + pil(1, 1.6) + pil(2, 3.4)),
 dict(t='Intelligence', tr='push', sfx='meio_swish', html='<div class=k>[ Os seis pilares ]</div>' + pil(3, .1) + pil(4, 1.8) + pil(5, 4.2)),
 dict(t='Tudo', tr='zoom', sfx='impacto_titulo', html="""<div class=k>[ Por onde começar ]</div><div class=h data-d=.1>Tudo começa num <i class=g>diagnóstico.</i></div>
<div class=step data-d=.8 data-m=left><div class=nn>45</div><div><b>Minutos</b><small>para descobrir por onde a sua empresa deve começar</small></div></div>"""),
 dict(t='Até', tr='flash', sfx='impacto_titulo', html=cta_diag('Comece pelo <i class=g>certo.</i>', '[ Hub de Soluções ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .1, .3), (1, 'pop_card', 1.6, .3), (1, 'pop_card', 3.4, .3), (2, 'pop_card', .1, .3), (2, 'pop_card', 1.8, .3), (2, 'pop_card', 4.2, .3), (3, 'meio_relogio', .8, .4), (4, 'chime_cta', 1.2, .55)])

# ---------- 30/12 · Gestão: a empresa numa tela ----------
R['GestaoPortal'] = dict(voz='voz/2026-12-30_gestao_portal', topo=topo('DEDIKAR GESTÃO', '100,157,255'), cenas=[
 dict(t=0, html="""<div class=k>[ Dedikar Gestão ]</div><div class=h data-d=.1>A empresa inteira <i class=g>numa tela.</i></div><div style="margin-top:50px">""" + shot('portal-inicio', 'portal de gestão · início', .5) + '</div>'),
 dict(t='De manhã', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ De manhã ]</div><div class="h md" data-d=.1>O que entra e sai <i class=g>no dia.</i></div><div style="margin-top:44px">""" + shot('portal-financeiro', 'portal de gestão · financeiro', .4) + '</div>'),
 dict(t='No meio', tr='push', sfx='meio_swish', html="""<div class="k am">[ No meio do mês ]</div><div class="h md" data-d=.1>O aviso chega <i class=g>antes de faltar.</i></div><div style="margin-top:44px">""" + shot('portal-fluxo', 'portal de gestão · fluxo de caixa', .4) + '</div>'),
 dict(t='A frota', tr='zoom', sfx='meio_camera', html="""<div class=k>[ Operação ]</div><div class="h md" data-d=.1>Custo e manutenção <i class=g>de cada veículo.</i></div><div style="margin-top:44px">""" + shot('portal-frota-manut', 'portal de gestão · frota', .4) + '</div>'),
 dict(t='Isso não', tr='iris', sfx='impacto_titulo', html="""<div class="k gr">[ Projeto real ]</div><div class=h data-d=.1>Não é demonstração.</div>
<div class=won data-d=.8 data-m=pop><u class=pulse data-rgb="61,220,151"></u>RODANDO HOJE NO SERVIDOR DO CLIENTE</div><div class=nota data-d=1.4>telas reais · dados protegidos</div>"""),
 dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=cta_diag('A sua empresa <i class=g>numa tela.</i>', '[ Dedikar Gestão ]')),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'meio_camera', .5, .35), (1, 'meio_camera', .4, .35), (2, 'meio_camera', .4, .35), (4, 'fecho_sucesso', .8, .45), (5, 'chime_cta', 1.2, .55)])

# ---------- 28/12 · @ottogurgel.ofc · a reunião de planejamento ----------
R['OG_Reuniao'] = dict(voz='voz/2026-12-28_reuniao_planejamento_otto', topo=TOPO_OG, css=OGCSS, cenas=[
 dict(t=0, html="""<div class=k>[ Planejamento ]</div><div class=h data-d=.1>A reunião que <i class=g>quase ninguém faz.</i></div>"""),
 dict(t='Não é', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Não é a festa ]</div><div class="h md" data-d=.1>Duas horas com <i class=g>a liderança.</i></div>""" + nb('2h', 'Três perguntas', 'e ninguém sai sem resposta')),
 dict(t='o que funcionou', tr='push', sfx='meio_swish', html="""<div class=k>[ Pergunta 1 ]</div><div class="h md" data-d=.1>O que funcionou <i class=g>e continua?</i></div>""" + nb('1', 'Continuar', 'o que deu resultado em 2026')),
 dict(t='o que não', tr='push', sfx='meio_swish', html="""<div class=k>[ Pergunta 2 ]</div><div class="h md" data-d=.1>O que não funcionou <i class=g>e vai parar?</i></div>""" + nb('2', 'Parar', 'o que consumiu tempo sem retorno')),
 dict(t='qual é', tr='push', sfx='meio_swish', html="""<div class=k>[ Pergunta 3 ]</div><div class="h md" data-d=.1>Qual é a meta <i class=g>de janeiro?</i></div>""" + nb('3', 'Por pessoa', 'não só o número da empresa')),
 dict(t='Sai', tr='zoom', sfx='impacto_titulo', html="""<div class=k>[ No fim ]</div><div class=h data-d=.1>Tudo escrito. <i class=g>Um responsável por ponto.</i></div>
<div class="h md" style="margin-top:80px;font-size:54px!important;color:#b9c6ee" data-d=1.6>Envie para o seu sócio.</div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .4), (2, 'pop_card', .4, .4), (3, 'pop_card', .4, .4), (4, 'pop_card', .4, .4), (5, 'fecho_sucesso', 1.6, .4)])

if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], extra_css=c.get('css', CSS), topo=c['topo'], previa=[(k, 2.6) for k in range(len(c['cenas']))])
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TRI, extra_css=c.get('css', CSS), topo=c['topo'])
