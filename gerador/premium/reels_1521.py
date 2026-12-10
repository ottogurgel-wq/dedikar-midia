"""Reels da semana 15–21/12/2026 (lançamento Reativa ao vivo + vendas de fundador + diagnóstico).
Uso: python3 reels_1521.py <nome> [previa]"""
import sys
from reel_premium import fazer
from premium_aovivo import EXTRA_CSS
M = '/home/claude/dedikar-midia'
TRI = M + '/trilhas/trilha_tech_suave_01.mp3'
D3 = '<span class=d style="background:#ff5f57"></span><span class=d style="background:#febc2e"></span><span class=d style="background:#28c840"></span>'
CSS = EXTRA_CSS + """
.ze{position:absolute;filter:drop-shadow(0 30px 60px rgba(0,0,0,.55))}
.call{display:flex;align-items:center;gap:22px;padding:26px 28px;border-radius:24px;background:#121623;border:1px solid rgba(255,255,255,.1);margin-bottom:18px}
.call .ic{width:70px;height:70px;border-radius:50%;background:rgba(255,122,107,.15);border:2px solid #ff7a6b;display:flex;align-items:center;justify-content:center;font-size:34px}
.call b{display:block;font:700 34px 'DM Sans'}.call small{font:500 26px 'DM Sans';color:#aab2c5}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;padding:26px}
.cols div{border-radius:20px;background:#121623;padding:26px 18px;text-align:center;border:1px solid rgba(255,255,255,.08)}
.cols b{display:block;font:700 76px 'JetBrains Mono'}.cols small{font:700 18px 'JetBrains Mono';letter-spacing:2px;color:#8a93a8}
.of{border-radius:34px;padding:46px 44px}
.of .pr{font:700 120px/1 'JetBrains Mono';letter-spacing:-4px;color:#fff}.of .pr small{font:600 34px 'DM Sans';letter-spacing:0;color:#aab2c5;margin-left:12px}
.of .dp{font:600 40px 'DM Sans';color:#aab2c5;margin:14px 0 30px}.of .dp b{color:#38d9ec}
.li2{display:flex;align-items:center;gap:20px;font:600 36px/1.3 'DM Sans';padding:16px 0;border-top:1px solid rgba(255,255,255,.07)}
.li2 u{width:46px;height:46px;border-radius:50%;background:#3ddc97;color:#04160e;display:flex;align-items:center;justify-content:center;text-decoration:none;font:800 26px 'DM Sans';flex-shrink:0}
.step{display:flex;gap:26px;align-items:flex-start;padding:30px;border-radius:26px;background:#10131d;border:1px solid rgba(255,255,255,.08);margin-top:26px}
.step .nn{font:700 58px/1 'JetBrains Mono';color:#38d9ec;width:96px;flex-shrink:0}
.step b{display:block;font:700 42px 'DM Sans';margin-bottom:8px}.step small{font:500 30px/1.35 'DM Sans';color:#aab2c5}
.opp{display:flex;align-items:center;gap:18px;padding:24px 26px;border-top:1px solid rgba(255,255,255,.06)}
.opp .pp{font:700 22px 'JetBrains Mono';width:60px;color:#7d869b}.opp b{flex:1;font:700 30px 'DM Sans'}
.shot{border-radius:22px;overflow:hidden;border:1px solid rgba(255,255,255,.12);box-shadow:0 30px 80px rgba(0,0,0,.5)}
.shot img{width:100%;display:block}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:50px}
.vs div{border-radius:26px;padding:34px 28px;background:#121623;border:1px solid rgba(255,255,255,.08)}
.vs .on2{background:linear-gradient(160deg,rgba(61,220,151,.16),rgba(56,217,236,.06));border:2px solid #3ddc97}
.vs small{display:block;font:700 20px 'JetBrains Mono';letter-spacing:3px;color:#8a93a8;margin-bottom:18px}
.vs b{display:block;font:700 38px/1.3 'DM Sans'}.vs p{font:500 28px/1.4 'DM Sans';color:#aab2c5;margin-top:10px}
.clk{font:700 230px/1 'JetBrains Mono';letter-spacing:-8px;background:linear-gradient(180deg,#ffd38a,#ffb547 60%,#ff7a6b);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
.src{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;margin-top:56px}
.src div{border-radius:24px;padding:38px 16px;text-align:center;background:#121623;border:1px solid rgba(255,255,255,.1);font:700 26px 'JetBrains Mono';letter-spacing:2px}
.src div i{display:block;font-style:normal;font-size:64px;margin-bottom:14px}
"""
def topo(txt, cor='255,93,93'):
    return f'''<div class=brand><div class=tile><img src="logo.png"></div>Dedikar <b>IA</b></div>
<div class=live><u class=pulse data-rgb="{cor}" style="background:rgb({cor})"></u>{txt}</div>'''
def win(tit, dir_, corpo, extra='', d=.4):
    return f'<div class="win {extra}" data-d={d}><div class=bar>{D3}&nbsp;{tit}<span class=sp></span>{dir_}</div>{corpo}</div>'
def row(av, nome, sub, bd, cl, d):
    return f'<div class=row data-d={d} data-m=right><div class=av>{av}</div><div class=t><b>{nome}</b><small>{sub}</small></div><span class="badge {cl}">{bd}</span></div>'
def cta_live(quando, d0=0):
    return f"""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=.0 data-m=pop><div class=cta>
<div class=k>[ Apresentação ao vivo · Google Meet ]</div>
<div class=h>Veja a Reativa <i class=g>funcionando.</i></div>
<div class=drow><div data-d=.5><small>{quando}</small><b class=am>17/12</b></div><div data-d=.8><small>HORÁRIO</small><b class=cy>19H30</b></div><div data-d=1.1><small>INSCRIÇÃO</small><b class=gr>SEM CUSTO</b></div></div>
<div class=pill data-d=1.6 data-m=pop>Inscreva-se · link na bio →</div></div></div>"""
def cta_vendas(h='Vagas de fundador <i class=g>abertas.</i>'):
    return f"""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=.0 data-m=pop><div class=cta>
<div class="k gr">[ Reativa · Clientes Fundadores ]</div>
<div class=h>{h}</div>
<div class=drow><div data-d=.5><small>VAGAS</small><b class=am>50</b></div><div data-d=.8><small>FECHA</small><b class=co>DOM</b></div><div data-d=1.1><small>HORÁRIO</small><b class=cy>23H59</b></div></div>
<div class=pill data-d=1.6 data-m=pop>Garanta a sua · link na bio →</div></div></div>"""
def phone(nome, msgs, d0=.1):
    b = ''
    for i, (quem, txt, hora, dd) in enumerate(msgs):
        cls = 'me' if quem == 'me' else 'ele'
        st = '' if quem == 'me' else ' style="text-align:left;color:#7d869b"'
        b += f'<div class="bub {cls}" data-d={dd} data-m=pop data-v=.35>{txt}<small{st}>{hora}</small></div>'
    return f'<div class=phone data-d={d0} data-m=up><div class=ph-top><div class=av>{nome[:2].upper()}</div><div><b>{nome}</b><small>online</small></div></div><div class=chat>{b}</div></div>'
NOTA = '<div class=nota style="text-align:center" data-d=2.5>simulação · empresas, nomes e números fictícios</div>'

R = {}
# ---------- 15/12 · Faltam 2 dias: a Reativa em 30 s ----------
MSG1 = "Oi, Marcos! Aqui é da Auto Center Exemplo. A revisão dos 40 mil do seu carro passou do prazo em outubro. Quer agendar para esta semana?"
R['Faltam2'] = dict(voz='voz/2026-12-15_faltam2_reativa30s', topo=topo('REATIVA AO VIVO · 17/12'), cenas=[
 dict(t=0, html=f"""<div style="text-align:center"><div class="k am" data-d=0>[ Faltam 2 dias ]</div>
<div class=clk data-d=.1 data-m=pop>2</div><div class=h data-d=.4>A Reativa em <i class=g>30 segundos.</i></div>
<div class=occ style="margin-top:60px;padding:0" data-d=.6><span class=mono style="font-size:22px;color:#7d869b">00:00</span><div class=tr><div class=fi data-w=100 data-t0=.6 data-du=30></div></div><div class=n style="width:110px">30s</div></div></div>"""),
 dict(t='Ela lê', tr='wipe', sfx='entrada_reveal', html="""<div class=k>01 · Lê a carteira</div><div class="h md" data-d=.1>Encontra quem ficou <i class=g>esquecido.</i></div>
<div style="margin-top:50px">""" + win('carteira · leitura', '<span class=ok>● LENDO</span>',
   row('AC', 'Auto Center · Marcos', 'oficina · revisão 40 mil km', 'REVISÃO ATRASADA', 'b-co', 1.6) +
   row('ES', 'Estúdio Bella · Renata', 'estética · pacote de 10 sessões', 'SEM RETORNO', 'b-am', 2.6) +
   row('SO', 'Solar Norte · Paulo', 'energia solar · limpeza das placas', 'ORÇAMENTO PARADO', 'b-li', 3.6) +
   row('CL', 'Clima Fácil · Joana', 'climatização · contrato anual', 'CONTRATO VENCE', 'b-co', 4.6)) + '</div>' + NOTA),
 dict(t='Para cada', tr='push', sfx='meio_swish', html=f"""<div class="k gr">02 · Prepara a mensagem</div><div class="h md" data-d=.1>Você aprova. <i class=g>Ela envia.</i></div>
<div style="margin-top:50px">""" + win('reativa · rascunho', '<span class=am>AGUARDANDO VOCÊ</span>', f"""<div class=msgbox><div class=wa><span data-typ="{MSG1}" data-t0=.6 data-cps=48></span></div>
<div class="btn pulse" data-rgb="61,220,151" data-on=3.6><span class=a>APROVAR E ENVIAR</span><span class=b>✓✓ ENVIADO 08:12</span></div></div>""", 'gb') + '</div>'),
 dict(t='Quando o', tr='iris', sfx='entrada_tambor', html="""<div class="k gr">03 · O cliente responde</div>""" + phone('Auto Center Exemplo', [
   ('me', 'A revisão dos 40 mil passou do prazo em outubro. Quer agendar para esta semana?', '08:12 ✓✓', .1),
   ('ele', 'Quero sim! Sexta cedo tem vaga?', '08:47', .8)]) +
   '<div class=won data-d=1.8 data-m=pop><u class=pulse data-rgb="61,220,151"></u>AVISO: CLIENTE RESPONDEU</div>' + NOTA),
 dict(t='Quinta-feira', tr='flash', sfx='impacto_titulo', html=cta_live('QUINTA')),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'contador', .6, .3), (1, 'meio_scanner', 1.5, .3), (2, 'digitacao_etiqueta', .6, .35), (2, 'pop_card', 3.6, .5), (3, 'meio_bolha', .8, .5), (3, 'fecho_sucesso', 1.8, .45), (4, 'chime_cta', 1.6, .55)])

# ---------- 16/12 · Seu Zé ep. 4: o ar-condicionado ----------
ZE = M + '/dedikar/2026-12-10-reel-seu-ze-reativa/zé_'
R['SeuZe4'] = dict(voz='voz/2026-12-16_seu_ze_4', topo=topo('SEU ZÉ · EP. 04'), cenas=[
 dict(t=0, html=f"""<div class="k am">[ Seu Zé · episódio 04 ]</div><div class=h data-d=.1>Dezembro. <i class=g>35 graus.</i></div>
<div class=clk style="font-size:300px;margin-top:40px" data-d=.4 data-m=pop><span data-cnt=35 data-t0=.4 data-du=1.4>0</span>°</div>
<img class=ze src="{ZE}intro.png" style="right:90px;top:640px;width:430px" data-d=.8 data-m=right>"""),
 dict(t='O ar-condicionado', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ Chamada recebida ]</div><div class="h md" data-d=.1>Parou <i class=g>de gelar.</i></div><div style="margin-top:56px">
<div class=call data-d=.3 data-m=right><div class=ic>📞</div><div><b>Lanchonete do Gil</b><small>"O ar parou, tá um forno aqui!"</small></div></div>
<div class=call data-d=1.6 data-m=right><div class=ic>📞</div><div><b>Consultório da Dra. Ana</b><small>"Pinga água em cima da maca."</small></div></div>
<div class=call data-d=2.8 data-m=right><div class=ic>📞</div><div><b>Casa da Dona Rita</b><small>"Liga e desliga sozinho."</small></div></div>
<div class="won" style="margin:30px 0 0;color:#ffb547;border-color:rgba(255,181,71,.5);background:rgba(255,181,71,.1)" data-d=4.2 data-m=pop>TODOS INSTALADOS PELO SEU ZÉ</div></div>"""),
 dict(t='Nenhum fez', tr='zoom', sfx='meio_scanner', html="""<div class="k co">[ O histórico ]</div><div class="h md" data-d=.1>Manutenção depois da instalação: <i class=g>nenhuma.</i></div><div style="margin-top:56px">""" +
   win('clientes · seu zé', '<span class=co>SEM RETORNO</span>',
   row('GI', 'Lanchonete do Gil', 'instalado em 2024', 'MANUTENÇÃO: NUNCA', 'b-co', .7) +
   row('AN', 'Consultório Dra. Ana', 'instalado em 2025', 'MANUTENÇÃO: NUNCA', 'b-co', 1.1) +
   row('RI', 'Casa da Dona Rita', 'instalado em 2024', 'MANUTENÇÃO: NUNCA', 'b-co', 1.5)) + '</div>'),
 dict(t='Agora todo', tr='push', sfx='entrada_boom', html=f"""<div class="k co">[ Tudo ao mesmo tempo ]</div><div class="h md" data-d=.1>Com pressa <i class=g>e reclamando.</i></div>
<img class=ze src="{ZE}cansado.png" style="left:310px;top:560px;width:460px" data-d=.3 data-m=pop>
<div class=badge style="position:absolute;left:120px;top:640px;font-size:30px;background:#fff;color:#0b0a10" data-d=.6 data-m=pop>Vem hoje?</div>
<div class=badge style="position:absolute;right:80px;top:780px;font-size:30px;background:#fff;color:#0b0a10" data-d=.9 data-m=pop>É urgente!</div>
<div class=badge style="position:absolute;left:90px;top:960px;font-size:30px;background:#fff;color:#0b0a10" data-d=1.2 data-m=pop>Tô sem ar!</div>
<div class=badge style="position:absolute;right:110px;top:1100px;font-size:30px;background:#fff;color:#0b0a10" data-d=1.5 data-m=pop>Cadê o técnico?</div>"""),
 dict(t='Se alguém', tr='iris', sfx='entrada_reveal', html=f"""<div class="k gr">[ E se fosse em setembro? ]</div><div class="h md" data-d=.1>Uma visita <i class=g>marcada, com calma.</i></div><div style="margin-top:50px">""" +
   win('agenda · setembro', '<span class=ok>● PREVENTIVA</span>',
   row('GI', 'Lanchonete do Gil', 'ter 09/09 · 8h', 'MANUTENÇÃO', 'b-gr', .6) +
   row('AN', 'Consultório Dra. Ana', 'qua 10/09 · 14h', 'MANUTENÇÃO', 'b-gr', .9) +
   row('RI', 'Casa da Dona Rita', 'sex 12/09 · 9h', 'HIGIENIZAÇÃO', 'b-gr', 1.2)) +
   '</div>'),
 dict(t='A Reativa', tr='flip', sfx='meio_swish', html="""<div class=k>[ Reativa ]</div><div class=h data-d=.1>Lembra o cliente <i class=g>antes de quebrar.</i></div>
<div style="margin-top:56px" data-d=.5><div class=pipe><div data-on=.7>CARTEIRA</div><div data-on=1.1>VENCIMENTO</div><div data-on=1.5>SUA APROVAÇÃO</div><div data-on=1.9>WHATSAPP</div></div></div>
<div class=nota data-d=2.2>Seu Zé é um personagem fictício.</div>"""),
 dict(t='Amanhã', tr='flash', sfx='impacto_titulo', html=cta_live('AMANHÃ')),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'contador', .4, .3), (1, 'meio_bolha', .3, .45), (1, 'meio_bolha', 1.6, .45), (1, 'meio_bolha', 2.8, .45), (1, 'pop_card', 4.2, .45), (3, 'meio_tecla', .6, .3), (3, 'meio_tecla', 1.2, .3), (4, 'fecho_mensagem', 1.6, .45), (6, 'chime_cta', 1.6, .55)])

# ---------- 17/12 · Começa em 1 hora ----------
R['UmaHora'] = dict(voz='voz/2026-12-17_comeca_em_1_hora', topo=topo('AO VIVO HOJE · 19H30'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k am">[ Hoje · 17/12 ]</div><div class=clk data-d=.1 data-m=pop>18:30</div>
<div class=h data-d=.4>Começa em <i class=g>1 hora.</i></div></div>"""),
 dict(t='Pega um', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ O que você vai ver ]</div><div class="h md" data-d=.1>Separe <i class=g>uma hora.</i></div>
<div class=step data-d=1.2 data-m=left><div class=nn>01</div><div><b>A carteira entra</b><small>a planilha de clientes, sem trocar de sistema</small></div></div>
<div class=step data-d=2.0 data-m=left><div class=nn>02</div><div><b>As oportunidades aparecem</b><small>quem está vencendo, parado ou esquecido</small></div></div>
<div class=step data-d=2.8 data-m=left><div class=nn>03</div><div><b>Você aprova a mensagem</b><small>e o cliente responde no WhatsApp</small></div></div>"""),
 dict(t='no final', tr='zoom', sfx='entrada_glitch', html="""<div class="k gr">[ No final ]</div><div class=h data-d=.1>Condições de <i class=g>cliente fundador.</i></div>
<div class="won" style="margin:60px 0 0" data-d=.8 data-m=pop><u class=pulse data-rgb="61,220,151"></u>VAGAS REAIS · APRESENTADAS AO VIVO</div>"""),
 dict(t='O link', tr='push', sfx='meio_swish', html="""<div class=k>[ Onde está o link da sala ]</div><div class="h md" data-d=.1>Três lugares. <i class=g>Escolha um.</i></div>
<div class=src><div data-d=.6 data-m=pop><i>✉️</i>E-MAIL</div><div data-d=.9 data-m=pop><i>💬</i>GRUPO</div><div data-d=1.2 data-m=pop><i>🔗</i>BIO</div></div>"""),
 dict(t='A gente', tr='flash', sfx='impacto_titulo', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=cta style="text-align:center">
<div class=k>[ Reativa ao vivo · Google Meet ]</div><div class=clk style="font-size:200px" data-d=.3>19:30</div>
<div class="h md" data-d=.6>A gente se vê <i class=g>lá.</i></div><div class=pill style="margin-top:44px" data-d=1.2 data-m=pop>Entre pelo link da bio →</div></div></div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', 1.2, .4), (1, 'pop_card', 2.0, .4), (1, 'pop_card', 2.8, .4), (2, 'fecho_sucesso', .8, .45), (3, 'meio_bolha', .6, .4), (3, 'meio_bolha', 1.2, .4), (4, 'chime_cta', 1.2, .55)])

# ---------- 18/12 · A Reativa em 60 s (vagas abertas) ----------
MSG2 = "Oi, Fernanda! Aqui é da Clima Fácil. A higienização do seu split venceu em agosto. Posso deixar um horário reservado para você na semana que vem?"
R['Reativa60'] = dict(voz='voz/2026-12-18_reativa_60s', topo=topo('VAGAS DE FUNDADOR ABERTAS', '61,220,151'), cenas=[
 dict(t=0, html="""<div class=k>[ A Reativa em 60 segundos ]</div><div class=h data-d=.1>Receita parada <i class=g>na sua carteira.</i></div>
<div class=dots style="margin:70px 0 0">""" + ''.join(f'<u data-on={0.6+j*0.035:.2f}></u>' for j in range(52)) + '</div>'),
 dict(t='O cliente que', tr='wipe', sfx='entrada_reveal', html="""<div class="k co">[ Onde ela está ]</div><div style="margin-top:20px">""" + win('carteira', '<span class=co>PARADO</span>',
   row('01', 'Manutenção não feita', 'climatização', 'VENCIDA', 'b-co', .3) +
   row('02', 'Revisão fora do prazo', 'oficina', 'ATRASADA', 'b-am', 1.6) +
   row('03', 'Orçamento sem resposta', 'energia solar', 'PARADO', 'b-li', 2.9) +
   row('04', 'Contrato que venceu', 'serviços', 'VENCEU', 'b-co', 4.2), d=.1) + '</div>'),
 dict(t='Você envia', tr='push', sfx='meio_swish', html="""<div class=k>[ 01 · A carteira entra ]</div><div class="h md" data-d=.1>Planilha. <i class=g>Sem trocar de sistema.</i></div><div style="margin-top:50px">""" +
   win('importar · clientes.xlsx', '<span class=ok>● IMPORTANDO</span>', """<div class=occ style="padding:34px 26px"><span class=mono style="font-size:22px;color:#7d869b">LINHAS</span><div class=tr><div class=fi style="background:linear-gradient(90deg,#38d9ec,#7aa2ff)" data-w=100 data-t0=.6 data-du=2.2></div></div><div class="n cy"><span data-cnt=100 data-t0=.6 data-du=2.2 data-suf="%">0</span></div></div>""") + '</div>'),
 dict(t='Ela separa', tr='zoom', sfx='meio_scanner', html="""<div class=k>[ 02 · Ela separa ]</div><div class="h md" data-d=.1>Vencendo, parado <i class=g>ou esquecido.</i></div><div style="margin-top:50px">""" +
   win('reativa · oportunidades', '<span class=ok>● PRONTO</span>', """<div class=cols><div data-d=.6 data-m=pop><b class=am><span data-cnt=23 data-t0=.6>0</span></b><small>VENCENDO</small></div><div data-d=.9 data-m=pop><b class=co><span data-cnt=17 data-t0=.9>0</span></b><small>PARADO</small></div><div data-d=1.2 data-m=pop><b class=li><span data-cnt=31 data-t0=1.2>0</span></b><small>ESQUECIDO</small></div></div>""") + NOTA + '</div>'),
 dict(t='Nada sai', tr='push', sfx='meio_swish', html=f"""<div class="k gr">[ 03 · Nada sai sem você ]</div><div class="h md" data-d=.1>A mensagem de <i class=g>cada um.</i></div><div style="margin-top:50px">""" +
   win('reativa · rascunho', '<span class=am>AGUARDANDO VOCÊ</span>', f"""<div class=msgbox><div class=wa><span data-typ="{MSG2}" data-t0=.5 data-cps=55></span></div>
<div class="btn pulse" data-rgb="61,220,151" data-on=3.0><span class=a>APROVAR E ENVIAR</span><span class=b>✓✓ ENVIADO 09:05</span></div></div>""", 'gb') + '</div>'),
 dict(t='A conversa', tr='iris', sfx='entrada_tambor', html="""<div class="k gr">[ 04 · No WhatsApp da sua empresa ]</div>""" + phone('Clima Fácil', [
   ('me', 'A higienização do seu split venceu em agosto. Posso reservar um horário na semana que vem?', '09:05 ✓✓', .1),
   ('ele', 'Pode! Terça à tarde fica ótimo.', '09:31', 1.0)]) +
   '<div class=won data-d=2.2 data-m=pop><u class=pulse data-rgb="61,220,151"></u>AVISO: FECHAR O RETORNO</div>' + NOTA),
 dict(t='As vagas', tr='flash', sfx='impacto_titulo', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of>
<div class="k gr">[ Clientes Fundadores · condições ]</div>
<div class=pr data-d=.3>R$ 197<small>no 1º mês</small></div><div class=dp data-d=.6>depois <b>R$ 297/mês</b></div>
<div class=li2 data-d=1.0 data-m=left><u>✓</u>Implantação padrão isenta</div>
<div class=li2 data-d=1.4 data-m=left><u>✓</u>Paga só quando a conta for liberada</div>
<div class=li2 data-d=1.8 data-m=left><u>✓</u>Cancelamento sem multa</div>
<div class=nota data-d=2.2>O WhatsApp é contratado e pago pela sua empresa.</div></div></div>"""),
 dict(t='São cinquenta', tr='zoom', sfx='entrada_glitch', html=cta_vendas()),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'contador', .6, .25), (1, 'pop_card', .3, .4), (1, 'pop_card', 1.6, .4), (1, 'pop_card', 2.9, .4), (1, 'pop_card', 4.2, .4), (2, 'contador', .6, .3), (3, 'contador', .6, .3),
      (4, 'digitacao_etiqueta', .5, .3), (4, 'pop_card', 3.0, .5), (5, 'meio_bolha', 1.0, .5), (5, 'fecho_sucesso', 2.2, .45), (6, 'contador', .3, .3), (7, 'chime_cta', 1.6, .55)])

# ---------- 19/12 · Diagnóstico de 45 min: o que você recebe (telas reais) ----------
def shot(img, rot, d, w=936):
    return f'<div class=win data-d={d} style="width:{w}px"><div class=bar>{D3}&nbsp;{rot}<span class=sp></span><span class=ok>● EM USO</span></div><div class=shot style="border:0;border-radius:0;max-height:440px"><img src="telas/{img}.webp"></div></div>'
R['Diag45'] = dict(voz='voz/2026-12-19_diagnostico_45', topo=topo('DIAGNÓSTICO · 45 MIN', '56,217,236'), cenas=[
 dict(t=0, html="""<div class=k>[ Transformação Inteligente ]</div><div class=h data-d=.1>Diagnóstico de <i class=g>45 minutos.</i></div>
<div class="h md" style="margin-top:40px;color:#aab2c5" data-d=.6>O que você recebe:</div>
<div class=src style="grid-template-columns:repeat(4,1fr)"><div data-d=1.0 data-m=pop>01</div><div data-d=1.2 data-m=pop>02</div><div data-d=1.4 data-m=pop>03</div><div data-d=1.6 data-m=pop>04</div></div>"""),
 dict(t='Antes da', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ 01 · Antes da reunião ]</div><div class="h md" data-d=.1>Pré-diagnóstico <i class=g>da operação.</i></div><div style="margin-top:50px">""" +
   win('pré-diagnóstico', '<span class=ok>● 4 MIN</span>', """<div class=msgbox><div class=mono style="font-size:20px;color:#7d869b">PERGUNTA 3 DE 8</div>
<div class=wa style="background:#151a28;min-height:0">Qual tarefa da semana mais toma o seu tempo?</div>
<div class=wa style="min-height:110px"><span data-typ="Conferir pagamento e cobrar quem atrasou." data-t0=1.0 data-cps=30></span></div></div>""") + '</div>'),
 dict(t='Na reunião', tr='push', sfx='meio_swish', html="""<div class=k>[ 02 · A reunião ]</div><div class="h md" data-d=.1>Onde a empresa perde <i class=g>tempo e dinheiro.</i></div>
<div class=step data-d=.8 data-m=left><div class=nn>45</div><div><b>Minutos com você</b><small>online, olhando a rotina real da empresa</small></div></div>"""),
 dict(t='relatório com', tr='zoom', sfx='meio_scanner', html="""<div class=k>[ 03 · O relatório ]</div><div class="h md" data-d=.1>3 a 5 oportunidades, <i class=g>em ordem.</i></div><div style="margin-top:44px">""" +
   win('relatório · exemplo', '<span class=cy>PRIORIDADE</span>',
   '<div class=opp data-d=.6 data-m=right><span class=pp>P1</span><b>Cobrança automática no WhatsApp</b><span class="badge b-gr">CUSTO EST.</span></div>' +
   '<div class=opp data-d=1.0 data-m=right><span class=pp>P2</span><b>Painel de caixa diário</b><span class="badge b-gr">CUSTO EST.</span></div>' +
   '<div class=opp data-d=1.4 data-m=right><span class=pp>P3</span><b>Agenda com confirmação</b><span class="badge b-gr">CUSTO EST.</span></div>' +
   '<div class=opp data-d=1.8 data-m=right><span class=pp>P4</span><b>Carteira parada → Reativa</b><span class="badge b-gr">CUSTO EST.</span></div>') +
   '<div class=nota data-d=2.2>exemplo ilustrativo · cada relatório é feito para a sua empresa</div></div>'),
 dict(t='E uma', tr='iris', sfx='entrada_tambor', html="""<div class=k>[ 04 · A devolutiva ]</div><div class="h md" data-d=.1>30 minutos para <i class=g>tirar as dúvidas.</i></div>
<div class=step data-d=.8 data-m=left><div class=nn>30</div><div><b>Minutos de devolutiva</b><small>o relatório explicado, item por item</small></div></div>"""),
 dict(t='Desse tipo', tr='flip', sfx='entrada_reveal', html="""<div class="k gr">[ Telas reais · dados protegidos ]</div><div class="h md" data-d=.1>Projetos <i class=g>já rodando.</i></div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px">""" + shot('portal-inicio', 'portal de gestão · locadora', .5) + shot('crm-dedikar', 'crm · dados de demonstração', 1.4) + '</div>'),
 dict(t='São cento', tr='flash', sfx='impacto_titulo', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of>
<div class=k>[ Diagnóstico · 45 min ]</div>
<div class=pr data-d=.3>R$ 197<small>até 31/12</small></div><div class=dp data-d=.6>abatido do projeto fechado em <b>até 30 dias</b></div>
<div class=pill data-d=1.2 data-m=pop style="font-size:34px">Link na bio ou comente DIAGNÓSTICO</div></div></div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'pop_card', 1.0, .3), (0, 'pop_card', 1.6, .3), (1, 'digitacao_etiqueta', 1.0, .35), (2, 'meio_relogio', .8, .4), (3, 'pop_card', .6, .35), (3, 'pop_card', 1.4, .35), (4, 'meio_relogio', .8, .4), (5, 'meio_camera', .5, .4), (5, 'meio_camera', 1.4, .4), (6, 'chime_cta', 1.2, .55)])

# ---------- 20/12 · Últimas horas ----------
R['Ultimas'] = dict(voz='voz/2026-12-20_ultimas_horas', topo=topo('FECHA HOJE · 23H59'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k co">[ Clientes Fundadores · Reativa ]</div><div class=clk data-d=.1 data-m=pop>23:59</div>
<div class=h data-d=.4>Últimas <i class=g>horas.</i></div></div>"""),
 dict(t='Quem entra', tr='wipe', sfx='entrada_reveal', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of>
<div class="k gr">[ Quem entra hoje ]</div>
<div class=pr data-d=.3>R$ 197<small>no 1º mês</small></div><div class=dp data-d=.6>depois <b>R$ 297/mês</b></div>
<div class=li2 data-d=1.2 data-m=left><u>✓</u>Implantação padrão isenta</div>
<div class=li2 data-d=2.4 data-m=left><u>✓</u>Paga só quando a conta for liberada</div>
<div class=li2 data-d=3.6 data-m=left><u>✓</u>Cancelamento sem multa</div></div></div>"""),
 dict(t='Depois de', tr='push', sfx='meio_swish', html="""<div class=k>[ O que muda à meia-noite ]</div><div class="h md" data-d=.1>Hoje ou <i class=g>preço de tabela.</i></div>
<div class=vs><div class=on2 data-d=.5 data-m=pop><small>ATÉ 23H59</small><b>Condição de fundador</b><p>1º mês por R$ 197 e implantação padrão isenta</p></div>
<div data-d=.9 data-m=pop><small>DEPOIS</small><b>Preço de tabela</b><p>a partir de segunda</p></div></div>"""),
 dict(t='Se você', tr='flash', sfx='impacto_titulo', html=cta_vendas('A hora <i class=g>é hoje.</i>')),
], ev=[(0, 'impacto_titulo', .1, .45), (0, 'meio_relogio', .5, .35), (1, 'pop_card', 1.2, .35), (1, 'pop_card', 2.4, .35), (1, 'pop_card', 3.6, .35), (2, 'meio_bolha', .5, .35), (3, 'chime_cta', 1.6, .55)])

# ---------- 21/12 · 2027 começa com o diagnóstico ----------
R['Ano2027'] = dict(voz='voz/2026-12-21_2027_diagnostico', topo=topo('DIAGNÓSTICO · 2027', '56,217,236'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class=k>[ Planejamento ]</div><div class=clk style="font-size:280px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff,#e08cff);-webkit-background-clip:text;background-clip:text" data-d=.1 data-m=pop>2027</div>
<div class=h data-d=.4>começa <i class=g>agora.</i></div></div>"""),
 dict(t='Antes de', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Antes das metas ]</div><div class="h md" data-d=.1>Onde a sua empresa perde <i class=g>tempo e dinheiro?</i></div>
<div class=src style="grid-template-columns:1fr 1fr"><div data-d=.8 data-m=pop><i>⏱️</i>TEMPO</div><div data-d=1.1 data-m=pop><i>💸</i>DINHEIRO</div></div>"""),
 dict(t='Em quarenta', tr='zoom', sfx='meio_scanner', html="""<div class=k>[ Diagnóstico · 45 min ]</div><div class="h md" data-d=.1>As oportunidades <i class=g>em ordem.</i></div><div style="margin-top:44px">""" +
   win('relatório · exemplo', '<span class=cy>PRIORIDADE</span>',
   '<div class=opp data-d=.8 data-m=right><span class=pp>P1</span><b>Atendimento que responde na hora</b><span class="badge b-gr">CUSTO EST.</span></div>' +
   '<div class=opp data-d=1.3 data-m=right><span class=pp>P2</span><b>Relatório que se monta sozinho</b><span class="badge b-gr">CUSTO EST.</span></div>' +
   '<div class=opp data-d=1.8 data-m=right><span class=pp>P3</span><b>Follow-up que não depende de lembrar</b><span class="badge b-gr">CUSTO EST.</span></div>') +
   '<div class=nota data-d=2.2>exemplo ilustrativo</div></div>'),
 dict(t='Até trinta', tr='push', sfx='meio_swish', html="""<div class=k>[ O valor ]</div><div class="h md" data-d=.1>Até 31/12, <i class=g>R$ 197.</i></div>
<div class=vs><div class=on2 data-d=.5 data-m=pop><small>ATÉ 31/12</small><b>R$ 197</b><p>abatido do projeto fechado em até 30 dias</p></div>
<div data-d=1.0 data-m=pop><small>A PARTIR DE 01/01</small><b>R$ 597</b><p>mesmo diagnóstico</p></div></div>"""),
 dict(t='Link na', tr='flash', sfx='impacto_titulo', html="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=cta>
<div class=k>[ Diagnóstico · 45 min ]</div><div class=h>Comece 2027 <i class=g>com plano.</i></div>
<div class=pill style="margin-top:44px;font-size:34px" data-d=.6 data-m=pop>Link na bio ou comente DIAGNÓSTICO</div></div></div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .8, .35), (1, 'pop_card', 1.1, .35), (2, 'pop_card', .8, .35), (2, 'pop_card', 1.8, .35), (3, 'contador', .5, .3), (4, 'chime_cta', .6, .55)])

# ---------- 17/12 · @ottogurgel.ofc · Reels voz v2: o bônus de fim de ano ----------
POP = "".join(f"@font-face{{font-family:'Poppins';src:url('fonts/poppins/package/files/poppins-latin-{w}-normal.woff2');font-weight:{w}}}" for w in (400,600,700,800))
OGCSS = CSS + POP + """
body{background:radial-gradient(ellipse 900px 900px at 85% 10%,#0a3aa8,rgba(10,58,168,0) 70%),radial-gradient(ellipse 900px 900px at 0% 100%,#06307e,rgba(6,48,126,0) 70%),#020a2c!important;font-family:'Poppins'}
#bg{display:none}
.h{font:800 92px/1.06 'Poppins'!important;text-transform:uppercase;letter-spacing:-1px}.h.md{font-size:78px!important}
i.g{font-style:normal!important;background:linear-gradient(100deg,#4fc3f7 0%,#2f8cff 45%,#8fb8ff 70%,#4fc3f7 100%)!important;background-size:300% 100%!important;-webkit-background-clip:text!important;background-clip:text!important}
.k{font-family:'Poppins'!important;color:#4fc3f7!important;letter-spacing:4px}
.cap{font-family:'Poppins'}
.ogb{position:absolute;left:72px;top:120px;display:flex;align-items:center;gap:20px;z-index:5}
.ogb img{width:96px;height:96px;border-radius:50%;object-fit:cover;object-position:50% 20%;border:3px solid #4fc3f7}
.ogb b{display:block;font:700 34px 'Poppins'}.ogb small{font:400 24px 'Poppins';color:#b9c6ee}
.nb{display:flex;gap:30px;align-items:center;margin-top:60px;padding:40px;border-radius:30px;background:rgba(8,24,80,.72);border:1px solid rgba(120,170,255,.25)}
.nb .x{width:140px;height:140px;border-radius:50%;background:#29a8f0;color:#020a2c;font:800 80px 'Poppins';display:flex;align-items:center;justify-content:center;flex-shrink:0}
.nb b{display:block;font:700 46px/1.2 'Poppins'}.nb small{display:block;font:400 32px/1.35 'Poppins';color:#b9c6ee;margin-top:8px}
.vs{margin-top:120px!important}.vs div{padding:50px 34px!important;background:rgba(8,24,80,.72)!important;border-color:rgba(120,170,255,.25)!important}.vs b,.vs p{font-family:'Poppins'!important}.vs b{font-size:56px!important}
"""
TOPO_OG = """<div class=ogb><img src="fotos/otto_12_polo_bege.jpg"><div><b>Otto Gurgel</b><small>@ottogurgel.ofc</small></div></div>"""
def nb(n, t, s): return f'<div class=nb data-d=.4 data-m=left><div class=x>{n}</div><div><b>{t}</b><small>{s}</small></div></div>'
R['OG_Bonus'] = dict(voz='voz/2026-12-17_bonus_otto', topo=TOPO_OG, css=OGCSS, cenas=[
 dict(t=0, html="""<div class=k>[ Gestão de pessoas ]</div><div class=h data-d=.1>Bônus de fim de ano <i class=g>sem critério</i></div>
<div class="h md" style="margin-top:40px;color:#b9c6ee" data-d=1.9>vira obrigação no ano seguinte.</div>"""),
 dict(t='Um', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Se você vai dar ]</div><div class="h md" data-d=.1>Faça <i class=g>três coisas.</i></div>""" + nb('1', 'Explique o porquê', 'qual resultado está sendo reconhecido')),
 dict(t='Dois', tr='push', sfx='meio_swish', html="""<div class=k>[ Se você vai dar ]</div><div class="h md" data-d=.1>Faça <i class=g>três coisas.</i></div>""" + nb('2', 'Seja justo e claro', 'quem recebeu mais e quem recebeu menos precisam entender o porquê')),
 dict(t='entregue com', tr='push', sfx='meio_swish', html="""<div class=k>[ Se você vai dar ]</div><div class="h md" data-d=.1>Faça <i class=g>três coisas.</i></div>""" + nb('3', 'Entregue com conversa', 'cinco minutos olhando no olho valem mais do que o valor')),
 dict(t='Bônus bem', tr='zoom', sfx='impacto_titulo', html="""<div class=k>[ No fim das contas ]</div>
<div class=vs><div class=on2 data-d=.2 data-m=pop><small>BEM EXPLICADO</small><b>vira referência</b></div><div data-d=1.6 data-m=pop><small>MAL EXPLICADO</small><b>vira direito</b></div></div><div class="h md" style="margin-top:80px;font-size:54px!important;color:#b9c6ee" data-d=2.6>Envie para quem decide o bônus.</div>"""),
], ev=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .4), (2, 'pop_card', .4, .4), (3, 'pop_card', .4, .4), (4, 'meio_bolha', 1.6, .4), (4, 'fecho_sucesso', 2.6, .4)])

# ---------- Anúncio 15 s · Reativa ao vivo (convite logo no início) ----------
R['Ad15'] = dict(voz='voz/2026-12-10_anuncio_15s_reativa', topo=topo('AO VIVO · 17/12 · 19H30'), cenas=[
 dict(t=0, html="""<div class="k am">[ Quinta · 17/12 · 19h30 · online ]</div><div class=h data-d=0>Seus clientes antigos <i class=g>podem voltar.</i></div>
<div class=drow style="margin-top:60px" data-d=.3><div><small>QUINTA</small><b class=am>17/12</b></div><div><small>HORÁRIO</small><b class=cy>19H30</b></div><div><small>INSCRIÇÃO</small><b class=gr>SEM CUSTO</b></div></div>"""),
 dict(t='a gente mostra', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Reativa ]</div><div class="h md" data-d=.1>Encontra quem está <i class=g>vencido.</i></div><div style="margin-top:44px">""" + win('carteira · leitura', '<span class=ok>● LENDO</span>',
   row('CL', 'Clima Fácil · Joana', 'higienização do split', 'VENCIDA', 'b-co', .5) +
   row('AC', 'Auto Center · Marcos', 'revisão dos 40 mil', 'ATRASADA', 'b-am', 1.0) +
   row('ES', 'Estúdio Bella · Renata', 'pacote parado', 'SEM RETORNO', 'b-li', 1.5), d=.2) + NOTA + '</div>'),
 dict(t='chama cada', tr='iris', sfx='entrada_tambor', html=phone('Clima Fácil', [
   ('me', 'A higienização do seu split venceu em agosto. Reservo um horário para você?', '09:05 ✓✓', .1),
   ('ele', 'Pode! Terça à tarde.', '09:31', .9)]) + '<div class=won data-d=1.6 data-m=pop><u class=pulse data-rgb="61,220,151"></u>CLIENTE VOLTOU</div>'),
 dict(t='Toque', tr='flash', sfx='impacto_titulo', html=cta_live('QUINTA').replace('Inscreva-se · link na bio →', 'Toque em Inscrever-se →')),
], ev=[(0, 'impacto_titulo', 0, .45), (1, 'meio_scanner', .5, .3), (2, 'meio_bolha', .9, .45), (3, 'chime_cta', 1.6, .55)])

if __name__ == '__main__':
    nome = sys.argv[1]; c = R[nome]
    if len(sys.argv) > 2 and sys.argv[2] == 'previa':
        fs, cs = fazer(nome, c['voz'], c['cenas'], extra_css=c.get('css',CSS), topo=c['topo'], previa=[(k, 2.4) for k in range(len(c['cenas']))])
        print([str(f) for f in fs]); print([round(x['t'], 2) for x in cs])
    else:
        fazer(nome, c['voz'], c['cenas'], ev_extra=c['ev'], trilha=TRI, extra_css=c.get('css',CSS), topo=c['topo'])
