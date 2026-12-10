"""Reels Reativa no padrão premium (10/12): Seu Zé e o carro parado + o dono à noite com a lista.
Uso: python3 reels_1012.py <nome> [previa]"""
import sys
from reel_premium import fazer
from reels_1521 import CSS, TRI, topo, win, row, cta_live, phone, NOTA, M

ZE = M + '/dedikar/2026-12-10-reel-seu-ze-reativa/zé_'
R = {}

# ---------- Seu Zé · o carro parado é o cliente antigo ----------
MSGZ = "Oi, Marcos! Aqui é da oficina do Seu Zé. A revisão do seu carro está parada desde maio. Quer deixar ele em dia esta semana?"
R['ZeCarro'] = dict(voz='voz/2026-12-10_seu_ze_higgsfield', topo=topo('SEU ZÉ · REATIVA'), cenas=[
 dict(t=0, html=f"""<div class="k am">[ Seu Zé · oficina ]</div><div class=h data-d=0>Esse carro é o seu <i class=g>cliente antigo.</i></div>
<div style="margin-top:56px">""" + win('carteira · cliente', '<span class=co>PARADO</span>',
   row('MA', 'Marcos · sedan prata', 'última revisão: maio', '7 MESES SEM VIR', 'b-co', .5), d=.3) + f"""</div>
<img class=ze src="{ZE}intro.png" style="right:100px;top:520px;width:320px" data-d=.6 data-m=right>"""),
 dict(t='Parado', tr='wipe', sfx='entrada_glitch', html=f"""<div class="k co">[ Ninguém lembrou ]</div><div class="h md" data-d=.1>Parado há meses. <i class=g>Esquecido.</i></div>
<div class=cols style="margin-top:50px;padding:0" data-d=.4><div><b class=co><span data-cnt=7 data-t0=.5 data-du=1.2>0</span></b><small>MESES</small></div><div><b class=am>0</b><small>MENSAGENS</small></div><div><b class=li>0</b><small>LIGAÇÕES</small></div></div>
<img class=ze src="{ZE}cansado.png" style="left:380px;top:470px;width:320px" data-d=.6 data-m=pop>"""),
 dict(t='Uma mensagem', tr='iris', sfx='entrada_reveal', html="""<div class="k gr">[ Na hora certa ]</div>""" + phone('Oficina do Seu Zé', [
   ('me', MSGZ, '08:10 ✓✓', .1),
   ('ele', 'Verdade, esqueci! Sexta de manhã dá?', '08:42', 1.6)]) + NOTA),
 dict(t='e ele volta', tr='zoom', sfx='fecho_sucesso', html=f"""<div class="k gr">[ De volta ]</div><div class=h data-d=0>E ele volta <i class=g>a rodar.</i></div>
<div class=won style="margin-top:50px" data-d=.3 data-m=pop><u class=pulse data-rgb="61,220,151"></u>REVISÃO AGENDADA · SEX 08H</div>
<img class=ze src="{ZE}feliz.png" style="left:380px;top:420px;width:330px" data-d=.5 data-m=pop>"""),
 dict(t='É isso', tr='flip', sfx='meio_swish', html="""<div class=k>[ Reativa ]</div><div class=h data-d=.1>É isso que ela faz com <i class=g>a sua carteira.</i></div>
<div style="margin-top:56px" data-d=.4><div class=pipe><div data-on=.6>CARTEIRA</div><div data-on=1.0>QUEM SUMIU</div><div data-on=1.4>SUA APROVAÇÃO</div><div data-on=1.8>WHATSAPP</div></div></div>
<div class=nota data-d=2.2>Seu Zé é um personagem fictício.</div>"""),
 dict(t='Veja', tr='flash', sfx='impacto_titulo', html=cta_live('QUINTA')),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'contador', .5, .3), (2, 'meio_bolha', .1, .4), (2, 'meio_bolha', 1.6, .5), (3, 'pop_card', .3, .45), (4, 'meio_tecla', 1.0, .3), (5, 'chime_cta', 1.6, .55)])

# ---------- O dono, à noite, com a lista de clientes ----------
MSGD = "Oi, Renata! Faz um tempo que você não aparece por aqui. Separei um horário para você nesta semana. Quer que eu reserve?"
LISTA = lambda bd: (row('RE', 'Renata', 'última visita: abril', bd[0], bd[3], .3) + row('PA', 'Paulo', 'orçamento de agosto', bd[1], bd[4], .5) +
                    row('JO', 'Joana', 'contrato venceu em junho', bd[2], bd[5], .7))
R['DonoNoite'] = dict(voz='voz/2026-12-10_avatar_otto_reativa', topo=topo('REATIVA · 23H14', '180,140,255'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k li">[ Noite ]</div><div class=clk style="font-size:200px;margin-top:20px" data-d=0 data-m=pop>23:14</div></div>
<div class="h md" data-d=.3 style="margin-top:30px">A lista de clientes antigos <i class=g>aberta.</i></div><div style="margin-top:40px">""" +
   win('clientes.xlsx', '<span class=co>412 LINHAS</span>', LISTA(['?', '?', '?', 'b-li', 'b-li', 'b-li']), d=.5) + '</div>' + NOTA),
 dict(t='sem saber', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ E agora? ]</div><div class=h data-d=.1>Sem saber por onde <i class=g>começar.</i></div>
<div class=cols style="margin-top:60px;padding:0" data-d=.4><div><b class=co><span data-cnt=412 data-t0=.5 data-du=1.2>0</span></b><small>CLIENTES</small></div><div><b class=am>?</b><small>QUEM PRIMEIRO</small></div><div><b class=li>?</b><small>O QUE DIZER</small></div></div>"""),
 dict(t='A Reativa', tr='push', sfx='entrada_reveal', html="""<div class=k>[ Reativa ]</div><div class="h md" data-d=.1>Encontra quem <i class=g>sumiu.</i></div><div style="margin-top:50px">""" +
   win('reativa · leitura', '<span class=ok>● LENDO</span>', LISTA(['SEM VIR HÁ 8 MESES', 'ORÇAMENTO PARADO', 'CONTRATO VENCIDO', 'b-co', 'b-am', 'b-li']), d=.2) + '</div>' + NOTA),
 dict(t='prepara', tr='iris', sfx='meio_swish', html=f"""<div class="k gr">[ A mensagem pronta ]</div><div class="h md" data-d=.1>Você aprova. <i class=g>Ela envia.</i></div>
<div style="margin-top:50px">""" + win('reativa · rascunho', '<span class=am>AGUARDANDO VOCÊ</span>', f"""<div class=msgbox><div class=wa><span data-typ="{MSGD}" data-t0=.3 data-cps=60></span></div>
<div class="btn pulse" data-rgb="61,220,151" data-on=2.3><span class=a>APROVAR E ENVIAR</span><span class=b>✓✓ ENVIADO 09:02</span></div></div>""", 'gb') + '</div>'),
 dict(t='E o cliente', tr='zoom', sfx='entrada_tambor', html="""<div class="k gr">[ O cliente responde ]</div>""" + phone('Studio Exemplo', [
   ('me', 'Separei um horário para você nesta semana. Quer que eu reserve?', '09:02 ✓✓', .1),
   ('ele', 'Quero! Pode ser quinta?', '09:20', .6)]) +
   '<div class=won data-d=1.3 data-m=pop><u class=pulse data-rgb="61,220,151"></u>CLIENTE VOLTOU</div>'),
 dict(t='Veja', tr='flash', sfx='impacto_titulo', html=cta_live('QUINTA')),
], ev=[(0, 'impacto_titulo', 0, .45), (0, 'meio_relogio', .3, .3), (1, 'contador', .5, .3), (2, 'meio_scanner', .4, .3), (3, 'digitacao_etiqueta', .3, .35), (3, 'pop_card', 2.3, .5), (4, 'meio_bolha', .6, .5), (5, 'chime_cta', 1.6, .55)])

if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], extra_css=c.get('css', CSS), topo=c['topo'], previa=[(k, 2.4) for k in range(len(c['cenas']))])
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TRI, extra_css=c.get('css', CSS), topo=c['topo'])
