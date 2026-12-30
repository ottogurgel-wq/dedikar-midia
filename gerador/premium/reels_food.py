"""Reels do lançamento do Dedikar Food (04-08/01/2027). Uso: python3 reels_food.py <nome> [previa]"""
import sys,os
sys.path.insert(0,'/home/claude/dedikar-midia/gerador')
os.environ.setdefault('SFXDIR','/home/claude/dedikar-midia/sfx2027n/')
from reel_premium import fazer
from food_base import *
R={}
R['FoodLancamento']=dict(voz='voz/2027-01-04_food_lancamento',topo=topo('LANÇAMENTO','255,181,71'),trilha='pulse',cenas=[
 dict(t=0,html=tit('Onde está a sua loja?','Sua loja roda <i class=g>em quantos lugares?</i>','am')+'<div style="margin-top:46px">'+lug('💬','WhatsApp','os pedidos',.1)+lug('📓','Caderno','o estoque',1.7)+lug('📊','Planilha','as contas',3.2)+lug('🧾','Papel','a comanda',4.7)+lug('📁','Contador','cobrando nota',6.4)+'</div>'),
 dict(t='A sua loja roda',tr='zoom',sfx='impacto_titulo',html='<div style="text-align:center;padding-top:90px"><div class="k co">[ A conta ]</div><div class=clk style="font-size:430px" data-d=.1 data-m=pop>5</div><div class=h data-d=.4>lugares. E quem corre <i class=g>é você.</i></div></div>'),
 dict(t='Chegou o Dedikar',tr='flash',sfx='entrada_boom',html=MARCA),
 dict(t='Pedido cozinha',tr='push',sfx='entrada_glitch',html=tit('Tudo na mesma tela','A loja inteira <i class=g>conversando.</i>')+'<div class=gr6 style="margin-top:40px">'+mini('conversas','Pedido',.1,150)+mini('cozinha','Cozinha',.5,60)+mini('mesas','Mesas',1.0,80)+mini('delivery','Entrega',1.5,60)+mini('caixa','Caixa',2.0,60)+mini('estoque','Estoque',2.6,70)+'</div>'),
 dict(t='A venda entra',tr='wipe',sfx='meio_scanner',html=tela('Do pedido ao resultado','Você acompanha <i class=g>a loja inteira.</i>','relatorios',740,0,520,1.0,3.2)),
 dict(t='Sua loja inteira',tr='zoom',sfx='impacto_titulo',html=frase('Dedikar Food','Sua loja inteira. <i class=g>Um só lugar.</i>')),
 dict(t='Demonstrações abertas',tr='flash',sfx='entrada_reveal',html=cta()),
],ev=[(0,'pop_card',.1,.4),(0,'pop_card',1.7,.4),(0,'pop_card',3.2,.4),(0,'pop_card',4.7,.4),(0,'pop_card',6.4,.4),(3,'meio_tecla',.5,.3),(3,'meio_tecla',1.0,.3),(3,'meio_tecla',1.5,.3),(3,'meio_tecla',2.0,.3),(3,'meio_tecla',2.6,.3),(6,'chime_cta',.8,.5)])
R['FoodPorDentro']=dict(voz='voz/2027-01-05_food_por_dentro',topo=topo('POR DENTRO · 1 MIN'),trilha='glitch',cenas=[
 dict(t=0,html=MARCA),
 dict(t='O cliente pede no',tr='wipe',sfx='entrada_glitch',html=tit('Pedidos','O agente de IA <i class=g>monta o pedido.</i>')+'<div style="margin-top:44px">'+phone('Horizonte Burger',[('ele','Quero 2 Horizonte Bacon sem tomate e uma batata frita','19:42',.6),('me','Anotado! Entrega no Centro, taxa de R$ 5,00. Posso confirmar?','19:42',1.8),('ele','Pode sim 👍','19:43',2.9),('me','Pedido #1041 confirmado. Já está na cozinha! 🍔','19:43',3.6)],.2)+'<div class=nota style="text-align:center" data-d=.8>simulação · loja e números fictícios</div></div>'),
 dict(t='Se precisar de',tr='push',sfx='fecho_mensagem',html=tela('Precisa de você','Vira conversa <i class=g>com a equipe.</i>','conversas',740,0,80,1.0,1.8)),
 dict(t='O pedido cai',tr='push',sfx='meio_swish',html=tela('Cozinha','Na fila, <i class=g>com o tempo contando.</i>','cozinha',740,ring=(390,60,64,34,1.4))),
 dict(t='No salão',tr='zoom',sfx='meio_bolha',html=tela('Salão · garçom','O garçom lança <i class=g>pelo celular.</i>','garcom',740,ring=(338,97,118,102,1.0))),
 dict(t='e o cliente pede pelo',tr='push',sfx='meio_camera',html=tela('Salão · QR da mesa','O cliente pede <i class=g>da mesa.</i>','cliente',740,0,240,.8,2.0)),
 dict(t='Na entrega',tr='wipe',sfx='meio_swish',html=tela('Entrega','Acerto <i class=g>por entregador.</i>','acerto',740,0,280,.8,2.2)),
 dict(t='No caixa',tr='iris',sfx='meio_scanner',html=tela('Caixa','Fecha sem ver <i class=g>o esperado.</i>','caixa',740,0,440,1.2,2.6,ring=(240,162,222,112,.7))),
 dict(t='O estoque avisa',tr='push',sfx='meio_tecla',html=tela('Estoque','Avisa <i class=g>antes de faltar.</i>','estoque',740,0,760,.8,2.6)),
 dict(t='As contas do dia',tr='wipe',sfx='meio_swish',html=tela('Financeiro','O dia inteiro <i class=g>numa tela.</i>','findia',740,0,380,.8,2.0)),
 dict(t='O sistema mostra',tr='zoom',sfx='meio_scanner',html=tela('Mix de produtos','O que dá lucro. <i class=g>O que sai.</i>','mix',740,0,560,.9,3.0)),
 dict(t='E no fim',tr='push',sfx='meio_camera',html=tela('Contador','Documentação <i class=g>organizada.</i>','contador',740,0,230,.8,2.2)),
 dict(t='Dedikar Food sua',tr='flash',sfx='impacto_titulo',html=cta(pill='Demonstrações abertas',s='Marque na sua loja ou online.').replace('[ Demonstrações abertas ]','[ Dedikar Food ]')),
],ev=[(0,'impacto_titulo',.1,.45),(12,'chime_cta',.8,.5)])
R['FoodPao']=dict(voz='voz/2027-01-06_food_faltou_pao',topo=topo('ESTOQUE','255,122,107'),trilha='pulse',cenas=[
 dict(t=0,html='<div style="text-align:center;padding-top:60px"><div class="k co">[ Sexta-feira ]</div><div class=hr data-d=0>20:00</div><div class=h data-d=1.0>Loja cheia. <i class=g>E acaba o pão.</i></div><div class=lug style="margin-top:80px;text-align:left" data-d=2.3 data-m=pop><div class=e>🍔</div><div><b>Pão brioche</b><small>estoque: 0 unidades</small></div></div></div>'),
 dict(t='Você perde a venda',tr='wipe',sfx='entrada_boom',html=tit('O prejuízo vem três vezes','Uma falta. <i class=g>Três perdas.</i>','co')+'<div style="margin-top:50px">'+lug('💸','A venda','que estava na mão',.3)+lug('🚪','O cliente','que pede em outro lugar',1.3)+lug('🏃','A compra','às pressas e mais cara',2.4)+'</div>'),
 dict(t='Não foi azar',tr='zoom',sfx='impacto_titulo',html=frase('Não foi azar','Ninguém avisou <i class=g>que ia faltar.</i>','am')),
 dict(t='No Dedikar Food',tr='push',sfx='entrada_glitch',html=tela('Ponto de pedido','Cada insumo <i class=g>com o seu limite.</i>','estoque',740,0,430,.8,2.4)),
 dict(t='O sistema calcula',tr='wipe',sfx='meio_scanner',html=tela('Quantos dias dura','Você vê a falta <i class=g>chegando.</i>','estoque',740,560,900,.8,2.6)),
 dict(t='e monta a lista',tr='push',sfx='meio_tecla',html=tela('Lista de compras','Pronta, <i class=g>por fornecedor.</i>','compras',740,0,380,.9,2.6)),
 dict(t='Estoque compras',tr='iris',sfx='meio_bolha',html=tit('Um sistema só','Tudo <i class=g>conversando.</i>')+'<div class=gr6 style="margin-top:44px">'+mini('estoque','Estoque',.1,70)+mini('compras','Compras',.6,60)+mini('relatorios','Vendas',1.1,100)+mini('caixa','Caixa',1.6,60)+'</div>'),
 dict(t='Sua loja inteira',tr='flash',sfx='impacto_titulo',html=cta(pill='Agende a sua · link na bio')),
],ev=[(0,'impacto_titulo',.1,.45),(0,'pop_card',2.3,.45),(1,'pop_card',.3,.4),(1,'pop_card',1.3,.4),(1,'pop_card',2.4,.4),(7,'chime_cta',.8,.5)])
def hora(h,t,img,*a,**k): return f'<div class=hr style="font-size:118px" data-d=0 data-m=left>{h}</div><div class="h md" style="font-size:80px" data-d=.15>{t}</div><div style="margin-top:36px">'+cam(img,740,*a,**k)+'</div>'
R['FoodSexta']=dict(voz='voz/2027-01-07_food_sexta_a_noite',topo=topo('SEXTA À NOITE','255,181,71'),trilha='glitch',cenas=[
 dict(t=0,html=hora('18:00','A loja abre. <i class=g>Caixa contado.</i>','caixa',0,130,1.4,2.2)),
 dict(t='Sete e meia',tr='push',sfx='meio_relogio',html=hora('19:30','O salão <i class=g>enche.</i>','mesas',ring=(3,231,152,142,2.2))),
 dict(t='Oito e quinze',tr='push',sfx='meio_relogio',html=hora('20:15','Tudo <i class=g>na mesma fila.</i>','cozinha',ring=(390,60,64,34,2.4))),
 dict(t='Nove da noite',tr='push',sfx='meio_relogio',html=hora('21:00','Cada pedido <i class=g>tem dono.</i>','acerto',0,260,1.2,2.4)),
 dict(t='Onze e meia',tr='push',sfx='meio_relogio',html=hora('23:30','A diferença <i class=g>aparece.</i>','caixa',440,440,ring=(334,560,80,150,1.6))),
 dict(t='Meia-noite',tr='push',sfx='meio_relogio',html=hora('00:00','Você já sabe <i class=g>quanto vendeu.</i>','relatorios',0,500,.9,2.4)),
 dict(t='Assim é uma',tr='flash',sfx='impacto_titulo',html=cta('Uma sexta com o <i class=g>Dedikar Food.</i>','Agende a sua · link na bio')),
],ev=[(0,'impacto_titulo',.1,.45),(6,'chime_cta',.8,.5)])
R['FoodDono']=dict(voz='voz/2027-01-08_food_dono_balcao',topo=topo('PARA O DONO','255,122,107'),trilha='ambient',cenas=[
 dict(t=0,html=frase('Pergunta honesta','Há quanto tempo você <i class=g>não sai do balcão?</i>','co')),
 dict(t='Se você não está',tr='wipe',sfx='entrada_glitch',html=tit('Quando você sai','Ninguém <i class=g>sabe.</i>','co')+'<div style="margin-top:50px">'+lug('🏷️','O desconto','até onde pode dar?',.8)+lug('💵','O caixa','quem conferiu?',3.0)+lug('📦','O estoque','o que está faltando?',4.6)+'</div>'),
 dict(t='A loja não tem',tr='zoom',sfx='entrada_boom',html=frase('A verdade','A loja não tem dono. <i class=g>Tem refém.</i>','am')),
 dict(t='Com o Dedikar',tr='flash',sfx='entrada_reveal',html=tela('A loja no celular','Você abre <i class=g>e vê.</i>','inicio',740,97,97,ring=(8,171,222,112,2.6))),
 dict(t='Os pedidos atrasados',tr='push',sfx='meio_tecla',html=tela('Agora','O que está <i class=g>atrasado.</i>','inicio',740,300,300,ring=(8,432,222,110,.4))),
 dict(t='O que tem para pagar',tr='push',sfx='meio_tecla',html=tela('Hoje','O que tem <i class=g>para pagar.</i>','findia',740,120,440,.6,1.2)),
 dict(t='Desconto e cancelamento',tr='wipe',sfx='meio_scanner',html=frase('Com regra','Desconto e cancelamento, <i class=g>só com senha.</i>','gr')),
 dict(t='E quando alguma',tr='push',sfx='fecho_mensagem',html=tela('Precisa de você','O sistema <i class=g>avisa.</i>','conversas',740,0,0,ring=(6,142,458,120,.9))),
 dict(t='Saia do balcão',tr='flash',sfx='impacto_titulo',html=cta('Saia do balcão. <i class=g>Não da loja.</i>','Agende a sua · link na bio')),
],ev=[(0,'impacto_titulo',.1,.45),(1,'pop_card',.8,.4),(1,'pop_card',3.0,.4),(1,'pop_card',4.6,.4),(8,'chime_cta',.8,.5)])
TR='/home/claude/dedikar-midia/trilhas/2027/loop_{}.mp3'
if __name__=='__main__':
    n=sys.argv[1];c=R[n];kw=dict(extra_css=CSS,js=JS,topo=c['topo'])
    if sys.argv[2:]==['previa']:
        N=len(c['cenas']);_,cs=fazer(n,c['voz'],c['cenas'],previa=[(k,.7) for k in range(N)],**kw)
        ts=[x['t'] for x in cs]+[cs[-1]['t']+5]
        fs,_=fazer(n,c['voz'],c['cenas'],previa=[(k,max(.7,ts[k+1]-ts[k]-.15)) for k in range(N)],**kw)
        from PIL import Image
        s=Image.new('RGB',(288*6,512*((N+5)//6)))
        for i,f in enumerate(fs): s.paste(Image.open(f).resize((288,512)),((i%6)*288,(i//6)*512))
        s.save(f'/home/claude/work/food/prev_{n}.jpg',quality=82);print([round(x,1) for x in ts])
    else: fazer(n,c['voz'],c['cenas'],ev_extra=c['ev'],trilha=TR.format(c['trilha']),**kw)
