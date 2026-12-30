"""Gerador da série 'O que você faria?' (@ottogurgel.ofc): episódio e resposta a partir de dados."""
import sys, json
from reel_premium import fazer
from reel_narrado import palavras
from personagens_og import otto, rafa, pessoa
from og_oqvf import OG_CSS, JS, TRILHA
from og_oqvf_resp01 import CSS2
import os
TRILHA=os.environ.get('TRILHA_OG',TRILHA)
M='/home/claude/dedikar-midia/'
CSS3=CSS2+"""
.wa2{border-radius:30px;overflow:hidden;background:#0b1430;border:1px solid rgba(143,184,255,.25);box-shadow:0 30px 90px rgba(0,0,0,.5)}
.wa2 .whd{display:flex;align-items:center;gap:18px;padding:22px 26px;background:#0f1e4a;font:700 30px 'Poppins'}
.wa2 .whd u{width:64px;height:64px;border-radius:50%;background:linear-gradient(135deg,#8fb8ff,#2f8cff);display:block}
.wa2 .whd small{display:block;font:500 22px 'Poppins';color:#8fb8ff}
.wa2 .bd{padding:30px 26px;display:flex;flex-direction:column;gap:18px}
.msg{align-self:flex-start;background:#1c2a55;border-radius:24px 24px 24px 6px;padding:20px 24px;font:600 36px/1.3 'Poppins'}
.tag{align-self:flex-start;font:700 22px 'JetBrains Mono';letter-spacing:2px;padding:12px 16px;border-radius:12px}
.t-co{background:rgba(255,122,107,.14);border:1px solid rgba(255,122,107,.6);color:#ff9d92}
.t-am{background:rgba(255,181,71,.14);border:1px solid rgba(255,181,71,.6);color:#ffc976}
.metr{padding:34px}.metr .l{font:700 22px 'JetBrains Mono';letter-spacing:3px;color:#8fb8ff}
.metr .bar{height:30px;border-radius:16px;background:rgba(255,255,255,.08);margin:18px 0;overflow:hidden}.metr .fi{height:100%;border-radius:16px;background:linear-gradient(90deg,#ffb547,#ff7a6b)}
.metr .big{font:800 120px/1 'Poppins';color:#ffb547}
.duo{display:flex;justify-content:space-around;align-items:flex-end;margin-top:40px}
.bub2{background:#fff;color:#0b1430;border-radius:26px;padding:20px 24px;font:700 36px/1.2 'Poppins';box-shadow:0 14px 40px rgba(0,0,0,.4);margin-bottom:12px;text-align:center}
.cm{padding:28px}.cm .u{display:flex;gap:16px;align-items:center;font:700 30px 'Poppins'}.cm .u u{width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,#ff9f6b,#e06a45);display:block}
.cm p{font:500 36px/1.35 'Poppins';margin:18px 0 0;color:#e6ecff}.cm .st2{color:#ffb547;font-size:34px;letter-spacing:4px;margin-top:10px}
"""
def tempos(voz, palavras_alvo):
    W=palavras(M+voz+'.json'); out=[]; i0=0
    for alvo in palavras_alvo:
        for i in range(i0,len(W)):
            if W[i]['w'].lower().strip(':,.?!').startswith(alvo.lower()):
                out.append(W[i]['s']); i0=i+1; break
    return out
def ep(n, voz, rotulo, titulo, visual, ops, previa=False):
    tAgora,t1,t2,t3,tQ=tempos(voz,['agora','um','dois','três','que'])
    s1=tAgora-0.25; s2=tQ-0.3
    TOPO=f'<div class=ogb>OTTO GURGEL<small>GESTÃO · VENDAS · LIDERANÇA</small></div><div class=ser>O QUE VOCÊ FARIA? · EP. {n:02d}</div>'
    S0=f'<div class=k>[ {rotulo} ]</div><div class="h md" data-d=.1>{titulo}</div><div style="margin-top:56px" data-d=.5 data-m=up>{visual}</div>'
    cards=''.join(f'<div class="op" data-d={t-s1-.1:.2f} data-m=right><span class="n n{i+1}">{i+1}</span><b>{o}</b></div>' for i,(o,t) in enumerate(zip(ops,[t1,t2,t3])))
    S1=f'<div class=h data-d=.1>E agora? <i class=g>3 caminhos.</i></div><div style="margin-top:70px">{cards}</div>'
    S2=f'''<div class=k>[ Sua vez ]</div><div class=h data-d=.1>O que <i class=g>você</i> faria?</div>
<div class=chips data-d=.8 data-m=pop><span class=n1>1</span><span class=n2>2</span><span class=n3>3</span></div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:40px"><div data-d=.4 data-m=up>{otto(f"s2e{n}","sorriso","explica",520)}</div>
<div class="gb card2" style="flex:1;margin-bottom:60px" data-d=2.2 data-m=pop><div class=k style="margin-bottom:14px">Amanhã</div><b>Eu conto o que eu faria.</b></div></div>'''
    C=[dict(t=0,html=S0,tr='fade'),dict(t=s1,html=S1,tr=['push','wipe','zoom'][n%3],sfx='entrada_glitch'),dict(t=s2,html=S2,tr=['iris','flip','push'][n%3],sfx='entrada_reveal')]
    EV=[(0,'impacto_titulo',.2,.4)]+[(1,'pop_card',t-s1-.1,.45) for t in (t1,t2,t3)]+[(2,'contador',.8,.3),(2,'chime_cta',2.2,.5)]
    kw=dict(extra_css=CSS3,js=JS,topo=TOPO,fim_extra=2.6)
    nome=f'OG_OQVF_{n:02d}'
    if previa: return fazer(nome,voz,C,previa=[(0,2.6),(1,(t3-s1)+1.0),(2,3.0)],**kw)
    return fazer(nome,voz,C,ev_extra=EV,trilha=TRILHA,trilha_vol=.13,**kw)
def resp(n, voz, passos, erro_titulo, erros, escolha=3, previa=False):
    t1,t2,t3,tE=tempos(voz,['primeiro','segundo','terceiro','erro'])
    s1=t1-0.25; s2=tE-0.6
    TOPO=f'<div class=ogb>OTTO GURGEL<small>GESTÃO · VENDAS · LIDERANÇA</small></div><div class=ser>RESPOSTA · EP. {n:02d}</div>'
    S0=f'''<div class="k" style="color:#3ddc97">[ Resposta do ep. {n:02d} ]</div><div class=h data-d=.1>Eu ficaria com o <span style="color:{['#ffb547','#ff7a6b','#3ddc97'][escolha-1]}">{escolha}</span>. <i class=g>Com método.</i></div>
<div style="display:flex;justify-content:center;margin-top:60px" data-d=.4 data-m=up>{otto(f"r0e{n}","sorriso","explica",560)}</div>'''
    sq=''.join(f'<div class="st{" gb" if i==2 else ""}" data-d={t-s1:.2f} data-m=right><span class="n n{i+1}" style="width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 50px Poppins;color:#020a2c;flex-shrink:0">{i+1}</span><div><span class=k2>{k}</span><b>{b}</b><small>{sm}</small></div></div>' for i,((k,b,sm),t) in enumerate(zip(passos,[t1,t2,t3])))
    S1=f'<div class=k>[ O método em 3 passos ]</div>{sq}'
    S2=f'''<div class=k style="color:#ff7a6b">[ O erro mais comum ]</div><div class=h data-d=.1>{erro_titulo}</div>
<div class=x data-d=.6><div>{erros[0]}</div><div>{erros[1]}</div></div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:40px"><div data-d=.5 data-m=up>{otto(f"r2e{n}","serio","aberto",420)}</div>
<div class="gb card2" style="flex:1;margin-bottom:70px" data-d=3.4 data-m=pop><div class=k style="margin-bottom:12px">📲 Manda</div><b>Para quem já passou por isso.</b></div></div>'''
    C=[dict(t=0,html=S0,tr='fade'),dict(t=s1,html=S1,tr=['wipe','push','flip'][n%3],sfx='entrada_reveal'),dict(t=s2,html=S2,tr=['zoom','iris','wipe'][n%3],sfx='entrada_glitch')]
    EV=[(0,'impacto_titulo',.2,.4)]+[(1,'pop_card',t-s1,.45) for t in (t1,t2,t3)]+[(2,'fecho_sucesso',1.3,.3),(2,'chime_cta',3.4,.5)]
    js=JS+"\nconst _a=anim;anim=function(t){_a(t);document.querySelectorAll('.x div').forEach((el,i)=>{const L=t-TS[2]-1.2-i*.5;el.style.setProperty('--s',Math.max(0,Math.min(1,L/.4)))})};"
    kw=dict(extra_css=CSS3,js=js,topo=TOPO,fim_extra=2.6)
    nome=f'OG_OQVF_{n:02d}R'
    if previa: return fazer(nome,voz,C,previa=[(0,2.4),(1,(t3-s1)+1.5),(2,4.2)],**kw)
    return fazer(nome,voz,C,ev_extra=EV,trilha=TRILHA,trilha_vol=.13,**kw)

V_EP2='''<div class=wa2><div class=whd><u></u><div>Seu maior cliente<small>online</small></div></div><div class=bd>
<span class="tag t-co" data-d=.6 data-m=pop>60 DIAS EM ATRASO</span>
<div class=msg data-d=1.4 data-m=pop>Preciso de mais um pedido. Urgente, pra essa semana! 🙏</div></div></div>'''
V_EP3='''<div class="wa2 metr"><div class=l>META DO MÊS · DIA 20 DE 30</div><div class=bar><div class=fi data-w=58 data-t0=.8 data-du=1.6></div></div>
<div style="display:flex;align-items:flex-end;gap:24px"><div class=big><span data-cnt=58 data-t0=.8 data-du=1.6>0</span>%</div><span class="tag t-co" data-d=2.2 data-m=pop>A META JÁ FUROU</span></div>
<div class=l style="margin-top:22px;color:#b9c6ee">TIME DESANIMADO · 😮‍💨</div></div>'''
V_EP4=f'''<div class=duo><div style="text-align:center" data-d=.6 data-m=pop><div class=bub2>Eu atendi<br>primeiro!</div>{rafa("e4a","firme",330)}</div>
<div style="text-align:center" data-d=1.4 data-m=pop><div class=bub2>Mas eu<br>fechei!</div>{pessoa("e4b","firme",330,polo=("#4fd1a5","#1f9e74"),cabelo=("#1c1c1f","#0d0d0f"))}</div></div>'''
V_EP5=f'''<div style="display:flex;flex-direction:column;align-items:center"><div class=bub2 data-d=.8 data-m=pop>Sempre fiz assim<br>e sempre deu certo.</div>
{pessoa("e5a","firme",440,polo=("#6f8fd8","#3d5aa8"),cabelo=("#c9ccd2","#9a9da4"),bigode=True)}</div>'''
V_EP6='''<div class="wa2 cm"><div class=u><u></u><div>cliente_insatisfeito<small style="display:block;font:500 22px Poppins;color:#8fb8ff">comentou no seu post</small></div></div>
<div class=st2 data-d=.6>★★☆☆☆</div><p data-d=1.0>"Pedi orçamento e levaram 3 dias pra responder. Depois ninguém retornou." 😤</p>
<div style="display:flex;gap:14px;margin-top:22px" data-d=1.8 data-m=pop><span class="tag t-co">❤ 27 CURTIDAS</span><span class="tag t-am">12 RESPOSTAS</span></div></div>'''
V_EP7='''<div class=wa2><div class=whd><u></u><div>Bruno · seu melhor vendedor<small>online</small></div></div><div class=bd>
<span class="tag t-am" data-d=.6 data-m=pop>1º NO RANKING · 14 MESES</span>
<div class=msg data-d=1.4 data-m=pop>Recebi uma proposta do concorrente. +30%. Preciso de uma resposta até sexta.</div></div></div>'''
V_EP8='''<div class=wa2><div class=whd><u></u><div>Cliente · proposta aberta<small>online</small></div></div><div class=bd>
<span class="tag t-co" data-d=.6 data-m=pop>ÚLTIMO DIA DO MÊS</span>
<div class=msg data-d=1.4 data-m=pop>Fecho hoje se você me der 20% de desconto. 🤝</div></div></div>'''
V_EP9='''<div class="wa2 metr"><div class=l>META DO MÊS · DIA 15 DE 31</div><div class=bar style="padding:0;display:block"><div class=fi style="width:100%;background:linear-gradient(90deg,#3ddc97,#38d9ec)"></div></div>
<div style="display:flex;align-items:flex-end;gap:24px"><div class=big style="color:#3ddc97"><span data-cnt=100 data-t0=.8 data-du=1.6>0</span>%</div><span class="tag t-am" data-d=2.2 data-m=pop>BATEU NO DIA 15</span></div>
<div class=l style="margin-top:22px;color:#b9c6ee">DEPOIS DISSO: 0 VENDAS · 😴</div></div>'''
V_EP10='''<div class=wa2><div class=whd><u></u><div>Lucas · atendimento<small>online</small></div></div><div class=bd>
<span class="tag t-am" data-d=.6 data-m=pop>SEMANA MAIS CHEIA DO ANO</span>
<div class=msg data-d=1.4 data-m=pop>Chefe, posso tirar férias de 26/12 a 02/01? Já comprei a passagem. 😬</div></div></div>'''
V_EP11='''<div class=wa2><div class=whd><u></u><div>Cliente desde 2019<small>online</small></div></div><div class=bd>
<span class="tag t-co" data-d=.6 data-m=pop>VENCIMENTO: 10/01</span>
<div class=msg data-d=1.4 data-m=pop>Dá para dividir a fatura de janeiro em 4 vezes? O começo do ano tá pesado.</div></div></div>'''
V_EP12='''<div class=wa2><div class=whd><u></u><div>Cliente · pedido grande<small>online</small></div></div><div class=bd>
<span class="tag t-am" data-d=.6 data-m=pop>EQUIPE DE RECESSO ATÉ 04/01</span>
<div class=msg data-d=1.4 data-m=pop>Preciso de tudo entregue até dia 2. Se não der, vou ter que procurar outro. 😬</div></div></div>'''
V_EP13='''<div class="wa2 metr"><div class=l>DESCONTO MÁXIMO PERMITIDO: 10%</div><div class=bar style="padding:0;display:block"><div class=fi style="width:100%;background:linear-gradient(90deg,#ffb547,#ff7a6b)"></div></div>
<div style="display:flex;align-items:flex-end;gap:24px"><div class=big style="color:#ff7a6b"><span data-cnt=25 data-t0=.8 data-du=1.4>0</span>%</div><span class="tag t-co" data-d=2.2 data-m=pop>DESCONTO DADO · 31/12</span></div>
<div class=l style="margin-top:22px;color:#b9c6ee">META DO ANO: BATIDA ✓</div></div>'''
V_EP14='''<div class=wa2><div class=whd><u></u><div>Rafael · vendedor<small>online</small></div></div><div class=bd>
<span class="tag t-am" data-d=.6 data-m=pop>PRIMEIRO DIA ÚTIL · 08:00</span>
<div class=msg data-d=1.4 data-m=pop>Perdi a hora 😅 Chego lá pelas 10.</div>
<span class="tag t-co" data-d=2.2 data-m=pop>SEM AVISO ANTES</span></div></div>'''
V_EP15='''<div class=wa2><div class=whd><u></u><div>Seu principal fornecedor<small>online</small></div></div><div class=bd>
<span class="tag t-co" data-d=.6 data-m=pop>A PARTIR DE 01/02</span>
<div class=msg data-d=1.4 data-m=pop>Informamos reajuste de 18% em toda a tabela.</div></div></div>'''
V_EP16='''<div class=wa2><div class=whd><u></u><div>Marcos · seu melhor vendedor<small>online</small></div></div><div class=bd>
<span class="tag t-am" data-d=.6 data-m=pop>1º EM VENDAS · NUNCA LIDEROU</span>
<div class=msg data-d=1.4 data-m=pop>Quero crescer aqui. Quando eu viro gerente? 🚀</div></div></div>'''
V_EP17='''<div class=wa2><div class=whd><u></u><div>Cliente · orçamento enviado<small>visto por último há 10 dias</small></div></div><div class=bd>
<div class=msg style="align-self:flex-end;background:#1d4fa8;border-radius:24px 24px 6px 24px" data-d=.6 data-m=pop>Segue o orçamento. Qualquer dúvida, estou aqui! ✓✓</div>
<span class="tag t-co" data-d=1.6 data-m=pop>VISUALIZOU · 10 DIAS SEM RESPOSTA</span></div></div>'''
EPS={
 16:dict(ep=('voz/2027-og-oqvf-ep16','Situação real · liderança','Seu melhor vendedor <i class=g>quer virar gerente.</i>',V_EP16,['Teste de 60 dias, com critério combinado','Promove na hora: ele merece','Nega, para não perder o vendedor']),
        resp=('voz/2027-og-oqvf-ep16-resposta',[('COMBINE','O critério antes de começar','O que ele precisa mostrar em 60 dias.'),('DÊ DUAS PESSOAS','Para ele desenvolver','Liderar é fazer o outro crescer.'),('DECIDA','Na data marcada','Deu certo, promova. Não deu, sem perder a moral.')],'Promover <i class=g>como prêmio.</i>',['Perde o vendedor','Ganha chefe despreparado'],1)),
 17:dict(ep=('voz/2027-og-oqvf-ep17','Situação real · vendas','O cliente viu o orçamento <i class=g>e sumiu.</i>',V_EP17,['Manda um desconto para reanimar','Liga, pergunta o motivo e combina uma data','Espera ele responder']),
        resp=('voz/2027-og-oqvf-ep17-resposta',[('LIGUE','Não mande outra mensagem','Pela voz você descobre em um minuto.'),('PERGUNTE','O motivo, sem pressionar','Preço, prazo ou outra pessoa decide?'),('COMBINE','Uma data para a resposta','Sim ou não, com dia marcado.')],'Baixar o preço <i class=g>antes da hora.</i>',['Desconto no escuro','Nem sempre é preço'],2)),
 14:dict(ep=('voz/2026-og-oqvf-ep14','Situação real · gestão de pessoas','Primeiro dia útil. <i class=g>Vendedor atrasado, sem avisar.</i>',V_EP14,['Advertência formal, na hora','Conversa em particular e combina a regra','Deixa passar: é começo de ano']),
        resp=('voz/2026-og-oqvf-ep14-resposta',[('CONVERSE','Em particular, no mesmo dia','Sem bronca na frente do time.'),('ENTENDA','Deslize ou padrão?','Uma vez acontece. Toda semana, não.'),('COMBINE','A regra que vale para todos','Atrasou, avisa antes. Por escrito.')],'Deixar passar <i class=g>no primeiro dia.</i>',['O primeiro dia ensina','O time inteiro viu'],2)),
 15:dict(ep=('voz/2026-og-oqvf-ep15','Situação real · compras','Fornecedor avisa: <i class=g>reajuste de 18%.</i>',V_EP15,['Repassa tudo para o cliente','Absorve: não dá para perder cliente','Negocia, cota outro e repassa só uma parte']),
        resp=('voz/2027-og-oqvf-ep15-resposta',[('NEGOCIE','Antes de aceitar','Motivo, prazo e condição por volume ou à vista.'),('COTE','Pelo menos mais dois','Negocie com número na mão.'),('REPASSE','Só uma parte','E avise o cliente antes de o preço mudar.')],'Aceitar <i class=g>calado.</i>',['Não negociar','A margem some'],3)),
 7:dict(ep=('voz/2026-og-oqvf-ep07','Situação real · time comercial','Seu melhor vendedor recebeu <i class=g>proposta do concorrente.</i>',V_EP7,['Cobre a proposta na hora','Deixa ir: ninguém é insubstituível','Senta, olha os números e decide com critério']),
        resp=('voz/2026-og-oqvf-ep07-resposta-b',[('SEPARE','Emoção de um lado, números do outro','Venda, margem e custo de repor.'),('CONVERSE','Sobre futuro, não só salário','Carreira, metas e o que ele quer construir.'),('DECIDA COM REGRA','Uma regra que vale para o time','Aumento por resultado, não por ameaça.')],'Cobrir <i class=g>no desespero.</i>',['Ceder à ameaça','O time aprende o caminho'],3)),
 8:dict(ep=('voz/2026-og-oqvf-ep08','Situação real · negociação','O cliente pede <i class=g>20% para fechar hoje.</i>',V_EP8,['Troca o desconto por uma contrapartida','Dá o desconto: venda é venda','Segura o preço, mesmo arriscando perder']),
        resp=('voz/2026-og-oqvf-ep08-resposta-b',[('PERGUNTE','O que ele oferece em troca','Desconto nunca sai de graça.'),('TROQUE','Por algo que vale para você','À vista, contrato maior ou indicação.'),('REGISTRE','Condição deste fechamento','Não é o novo preço.')],'Dar desconto <i class=g>sem pedir nada.</i>',['Desconto de graça','No mês seguinte, de novo'],1)),
 9:dict(ep=('voz/2026-og-oqvf-ep09-b','Situação real · metas','Bateu a meta no dia 15 <i class=g>e tirou o pé.</i>',V_EP9,['Deixa: a meta foi batida','Cria uma meta de superação, com prêmio','Aumenta a meta dele']),
        resp=('voz/2026-og-oqvf-ep09-resposta',[('RECONHEÇA','Na frente do time','Meta no dia 15 merece aplauso.'),('FAIXA EXTRA','Prêmio claro até o fim do mês','Superar também é meta.'),('MULTIPLIQUE','Tempo livre ajudando quem está atrás','O time sobe junto.')],'Punir com <i class=g>meta maior.</i>',['Aumentar a meta dele','Ele segura venda'],2)),
 12:dict(ep=('voz/2026-og-oqvf-ep12','Situação real · operação','Pedido grande para o dia 2. <i class=g>Equipe de recesso.</i>',V_EP12,['Aceita e chama a equipe de volta','Recusa: recesso é recesso','Entende a urgência real e entrega uma parte agora']),
        resp=('voz/2026-og-oqvf-ep12-resposta',[('ENTENDA','O que é urgente de verdade','Quase sempre é só uma parte.'),('ENTREGUE','Essa parte agora','Com quem topa, pagando o combinado.'),('COMBINE','A data do restante','Por escrito.')],'Quebrar o recesso <i class=g>de todo mundo.</i>',['Aceitar tudo','Janeiro começa pior'],3)),
 13:dict(ep=('voz/2026-og-oqvf-ep13','Situação real · time comercial','Desconto acima do permitido <i class=g>para bater a meta.</i>',V_EP13,['Cancela a venda','Mantém, conversa e ajusta a regra','Deixa passar: a meta foi batida']),
        resp=('voz/2026-og-oqvf-ep13-resposta',[('MANTENHA','A venda','A palavra da empresa foi dada.'),('CONVERSE','Em particular, sem humilhar','Entenda por que ele precisou.'),('AJUSTE A REGRA','Limite claro para janeiro','E quem aprova acima dele.')],'Deixar passar <i class=g>calado.</i>',['Fingir que não viu','O desconto vira preço'],2)),
 10:dict(ep=('voz/2026-og-oqvf-ep10','Situação real · gestão de pessoas','Seu melhor atendente pede férias <i class=g>na semana mais cheia.</i>',V_EP10,['Nega: é a semana mais cheia','Aprova: ele merece descanso','Conversa, olha a escala e combina com contrapartida']),
        resp=('voz/2026-og-oqvf-ep10-resposta',[('ESCUTE','O motivo antes de responder','Às vezes não dá para adiar.'),('OLHE A ESCALA','Junto com ele','Uma data que funcione para os dois.'),('COMBINE','A contrapartida por escrito','Folga garantida logo depois.')],'Negar <i class=g>no automático.</i>',['Não sem conversar','Ele vai embora'],3)),
 11:dict(ep=('voz/2026-og-oqvf-ep11','Situação real · financeiro','Cliente antigo pede <i class=g>mais prazo para pagar.</i>',V_EP11,['Analisa o histórico e concede com condição','Concede sem perguntar: é cliente antigo','Nega: regra é regra']),
        resp=('voz/2026-og-oqvf-ep11-resposta',[('HISTÓRICO','Sempre pagou em dia?','Ou já atrasou antes?'),('CONDIÇÃO','Parcelas, datas e entrada','Prazo maior com regra clara.'),('REGISTRE','Por escrito','E acompanhe o primeiro vencimento.')],'Conceder <i class=g>no improviso.</i>',['Sem condição','Vira inadimplência'],1)),
 2:dict(ep=('voz/2026-og-oqvf-ep02-v2','Situação real · financeiro','Seu maior cliente está <i class=g>60 dias atrasado</i> e pede mais um pedido.',V_EP2,['Liga, negocia o atraso e condiciona o novo pedido','Entrega normal: é o seu maior cliente','Bloqueia tudo até ele pagar']),
        resp=('voz/2026-og-oqvf-ep02-resposta-v2',[('LIGUE VOCÊ','Ligue e entenda a causa do atraso','O dono liga, não o financeiro.'),('FORMALIZE','Acordo por escrito, com parcelas e datas','Combinado de boca some.'),('CONDICIONE','O novo pedido sai com condição','À vista, ou parcela do acordo em dia.')],'Ficar <i class=g>calado.</i>',['Medo de perder','Atraso vira hábito'],1)),
 3:dict(ep=('voz/2026-og-oqvf-ep03-v2','Situação real · metas','Dia 20. A meta do mês <i class=g>já furou.</i>',V_EP3,['Reunião de cobrança com todo mundo','Olha o funil de cada vendedor e faz um plano de 10 dias','Aceita e foca no mês que vem']),
        resp=('voz/2026-og-oqvf-ep03-resposta-v2',[('SEPARE','O que ainda dá para fechar','As propostas abertas deste mês.'),('PERSONALIZE','Um plano por vendedor','Três ações claras para cada um.'),('ACOMPANHE','15 minutos por dia','Até o último dia do mês.')],'Cobrar <i class=g>todo mundo igual.</i>',['Bronca geral','Mudar a meta'],2)),
 4:dict(ep=('voz/2026-og-oqvf-ep04-v2','Situação real · time comercial','Dois vendedores brigaram pelo <i class=g>mesmo cliente.</i>',V_EP4,['Escuta os dois e cria a regra da carteira','A venda é de quem fechou','Divide a comissão no meio']),
        resp=('voz/2026-og-oqvf-ep04-resposta-v2',[('DECIDA O CASO','Use o que já estava combinado','Se nada estava, divida só desta vez.'),('ESCREVA A REGRA','Quem cadastrou primeiro e por quanto tempo','O cliente tem dono, com prazo.'),('COMUNIQUE','Para o time todo, no mesmo dia','Regra que ninguém sabe não vale.')],'Decidir <i class=g>por afinidade.</i>',['Quem você gosta mais','Sem regra escrita'],1)),
 5:dict(ep=('voz/2026-og-oqvf-ep05-v2','Situação real · gestão de pessoas','O funcionário mais antigo <i class=g>trava as mudanças.</i>',V_EP5,['Desliga: a empresa precisa andar','Conversa franca, com prazo e apoio','Deixa como está: ele é de confiança']),
        resp=('voz/2026-og-oqvf-ep05-resposta-v2',[('FATO E IMPACTO','Fale do fato, não da pessoa','Sem ataque, com exemplo concreto.'),('COMBINE','O que muda e em quanto tempo','E ofereça treinamento.'),('ACOMPANHE','De perto, com datas','Se não mudar, decisão com respeito.')],'Empurrar <i class=g>por gratidão.</i>',['Deixar para depois','O time paga a conta'],2)),
 6:dict(ep=('voz/2026-og-oqvf-ep06','Situação real · reputação','Um cliente reclamou nas redes. <i class=g>Em parte, com razão.</i>',V_EP6,['Apaga ou ignora','Responde se defendendo','Responde em público, curto, e resolve no privado']),
        resp=('voz/2026-og-oqvf-ep06-resposta',[('RESPONDA','Em público, no mesmo dia','Curto: agradeça e reconheça o que falhou.'),('LEVE PRO PRIVADO','Resolva de verdade','Telefone ou direct, com nome e prazo.'),('FECHE O CICLO','Volte no comentário','Conte o que mudou depois de resolver.')],'Apagar ou <i class=g>brigar.</i>',['Apagar','Brigar em público'],3)),
}
if __name__=='__main__':
    modo=sys.argv[1]; alvos=sys.argv[2:]
    for a in alvos:
        n=int(a.rstrip('r')); d=EPS[n]
        if a.endswith("r"): r=resp(n,*d["resp"],previa=(modo=="previa"))
        else: r=ep(n,*d["ep"],previa=(modo=="previa"))
