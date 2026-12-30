"""Carrosséis do lançamento do Dedikar Food (04-08/01/2027). Uso: python3 car_food.py [previa] [Nome ...]
Sem preço, sem cidade/região, sem cliente. Loja e números das telas são de demonstração."""
import json, pathlib, subprocess, sys
from base import slide as _s, num, chk, render
from semana import T, bloco
from semana2_telas import TCSS
from anim import render_anim
import sfx2
sfx2.N = '/home/claude/sfx2027_norm/'
from sfx2 import KITS, plano_slide, mix
TEL = '/home/claude/dedikar-midia/marca/telas/food/'
def slide(*a, **k):
    return _s(*a, **k).replace('Dedikar <span>IA</span>', 'Dedikar <span>Food</span>').replace('Sistemas inteligentes para empresas', 'O sistema da sua loja inteira')
def tela(k, h2, img, y, leg, h=590):
    """y = topo do recorte em px da tela (470 de largura)."""
    return f'''{TCSS}<div class=k>— {k}</div><h2>{h2}</h2><div class=tela><div class=bar><b></b><b></b><b></b><span>dedikar food · loja de demonstração</span></div>
<div class=im style="height:{h}px"><img src="{TEL}{img}.jpg" style="margin-top:{-y*928/470:.0f}px;animation:none"></div></div><p class=leg style="font-size:30px!important;color:#c9cad2!important">{leg}</p>'''
def cta(h2, texto, foot):
    return slide(T, T, f'''<div class=k>— Demonstrações abertas</div><h2>{h2}</h2><p>{texto}</p>
<div class=pill style="font-size:40px;padding:22px 40px;letter-spacing:2px">Agende a sua · link na bio</div>
<p style="font-size:30px;color:#9a9ca8">Na sua loja ou online. Você vê o sistema funcionando.</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))
def capa(k, h, p, s=100): return slide(1, T, f'<div class=k style="color:#ffb547">— {k}</div><h1 style="font-size:{s}px">{h}</h1><p>{p}</p>', capa=True)
D = {}
D['QuantosLugares'] = ('dedikar/2027-01-04-food-quantos-lugares', [
 capa('Conte nos dedos', 'Sua loja roda<br><i>em quantos lugares?</i>', 'WhatsApp, caderno, planilha, papel… <b>E quem corre entre eles é você.</b>', 110),
 slide(2, T, bloco('Reconhece?', 'Cada coisa <i>num canto.</i>', [num(1, 'Pedido', 'no WhatsApp'), num(2, 'Estoque', 'no caderno'), num(3, 'Contas', 'na planilha'), num(4, 'Comanda', 'no papel'), num(5, 'Nota do fornecedor', 'numa pasta, em algum lugar')])),
 slide(3, T, bloco('O preço disso', 'Nenhum deles<br><i>conversa com o outro.</i>', [num('✕', 'Vendeu e não baixou do estoque', 'você descobre na hora de montar'), num('✕', 'Pagou e não anotou', 'o caixa fecha errado'), num('✕', 'Só você sabe juntar tudo', 'por isso não consegue sair')])),
 slide(4, T, tela('Chegou o Dedikar Food', 'O dia da loja<br><i>numa tela.</i>', 'inicio', 105, 'Vendas, pedidos, tempo médio e o que precisa de você agora.')),
 slide(5, T, bloco('Tudo conversando', 'Do pedido<br><i>ao resultado.</i>', [chk('Atendimento, salão e entrega', 'todos caem na mesma cozinha'), chk('Caixa, estoque e compras', 'a venda atualiza o resto'), chk('Contas, relatórios e contador', 'o mês fecha com documento')])),
 cta('Sua loja inteira.<br><i>Um só lugar.</i>', 'O Dedikar Food foi lançado hoje. <b>Veja por dentro.</b>', 'Envie para o seu sócio')])
D['VendeuSobrou'] = ('dedikar/2027-01-05-food-sobrou-quanto', [
 capa('Pergunta que dói', 'Vendeu muito.<br><i>Sobrou quanto?</i>', 'Loja cheia não é lucro. <b>Se você não sabe a resposta, o balcão está te enganando.</b>', 124),
 slide(2, T, bloco('Onde o dinheiro some', 'O faturamento sobe.<br><i>A sobra, não.</i>', [num(1, 'O campeão de vendas', 'pode ser o que menos deixa dinheiro'), num(2, 'O desconto dado no balcão', 'ninguém soma no fim do mês'), num(3, 'O insumo que subiu', 'e o preço do cardápio não acompanhou')])),
 slide(3, T, tela('Por produto', 'O que mais vende.<br><i>E o que encalha.</i>', 'mix', 325, 'Cada item com a sua saída. Você decide com número, não com impressão.', 560)),
 slide(4, T, tela('Por item', 'Quanto sobra<br><i>em cada venda.</i>', 'mix', 45, 'Preço menos o custo da ficha técnica. E os candidatos a sair do cardápio.', 555)),
 slide(5, T, tela('Por período', 'O mês inteiro,<br><i>sem planilha.</i>', 'relatorios', 80, 'Faturamento, ticket, descontos e cancelamentos, comparados ao período anterior.')),
 cta('Pare de adivinhar<br><i>o seu lucro.</i>', 'Veja no Dedikar Food quais produtos sustentam a loja e <b>quais só ocupam o cardápio.</b>', 'Envie para quem faz as compras')])
D['CaixaNaoBateu'] = ('dedikar/2027-01-06-food-caixa', [
 capa('Fim do expediente', 'O caixa não bateu.<br><i>E agora?</i>', 'Faltou dinheiro na gaveta. <b>Ninguém sabe quando, quanto nem por quê.</b>', 116),
 slide(2, T, bloco('O que costuma acontecer', 'Três frases<br><i>de todo dia.</i>', [num(1, '“Deve ter sido o troco.”', 'e ninguém confere'), num(2, '“Tirei para pagar o gás.”', 'e ninguém anotou'), num(3, '“Amanhã a gente vê.”', 'e amanhã falta de novo')])),
 slide(3, T, bloco('Como deveria ser', 'O operador conta<br><i>sem ver o esperado.</i>', [chk('Ele informa o que tem na gaveta', 'sem saber quanto deveria ter'), chk('O sistema compara', 'só depois de fechar'), chk('Deu diferença?', 'fica registrada, com justificativa')])),
 slide(4, T, tela('No Dedikar Food', 'A diferença<br><i>tem data e nome.</i>', 'caixa', 440, 'Cada fechamento com o esperado, o contado e a diferença.', 570)),
 slide(5, T, bloco('Dinheiro que sai', 'Tirou da gaveta?<br><i>Fica escrito.</i>', [chk('Sangria com motivo', 'obrigatório, sempre'), chk('Acima do limite, senha do gerente', 'o limite é você quem define'), chk('Entregador com acerto próprio', 'no fim do turno')])),
 cta('Caixa que fecha.<br><i>Sem discussão.</i>', 'Conheça o fechamento do Dedikar Food e <b>pare de procurar dinheiro à meia-noite.</b>', 'Envie para o seu gerente')])
D['ContadorPapel'] = ('dedikar/2027-01-07-food-contador', [
 capa('Dia 5 chegando', 'O contador cobrou<br><i>papel de novo?</i>', 'E lá vai você revirar gaveta, foto no celular e <b>grupo de WhatsApp atrás de nota.</b>', 116),
 slide(2, T, bloco('A caça ao papel', 'Todo mês<br><i>é a mesma busca.</i>', [num(1, 'A nota do fornecedor', 'ficou com quem recebeu a mercadoria'), num(2, 'O recibo do entregador', 'ninguém guardou'), num(3, 'O comprovante da conta', 'está em algum celular')])),
 slide(3, T, bloco('Vira rotina', 'O documento entra<br><i>no dia em que nasce.</i>', [chk('Chegou a conta', 'você lança digitando, pelo arquivo da nota ou por foto'), chk('Fechou o caixa', 'o movimento já fica guardado'), chk('Faltou algo', 'aparece como pendência antes do fim do mês')])),
 slide(4, T, tela('No Dedikar Food', 'Cada mês com<br><i>a sua situação.</i>', 'contador', 318, 'Aberto, com pendências, pronto, enviado e baixado pelo contador.', 570)),
 slide(5, T, bloco('O que muda', 'Menos cobrança.<br><i>Mais conversa útil.</i>', [chk('O contador baixa o pacote do mês', 'em vez de pedir item por item'), chk('Você vê o que falta', 'antes que ele pergunte'), chk('O papel deixa de ser urgência', 'e a loja segue funcionando')])),
 cta('Entregue o mês<br><i>sem revirar gaveta.</i>', 'Veja como o Dedikar Food <b>organiza a documentação da loja</b> para o seu contador.', 'Envie para o seu contador')])
D['Demonstracao'] = ('dedikar/2027-01-08-food-demonstracao', [
 capa('Demonstrações abertas', 'Você viu a semana.<br><i>Agora veja a sua loja.</i>', 'Traga o seu problema real. <b>A gente mostra na tela.</b>', 104),
 slide(2, T, bloco('Escolha o que mais dói', 'Por onde<br><i>a gente começa?</i>', [num(1, 'O caixa que não fecha'), num(2, 'O estoque que falta na sexta'), num(3, 'O lucro que você não enxerga'), num(4, 'O papel que o contador cobra'), num(5, 'O balcão que não te deixa sair')])),
 slide(3, T, bloco('Como funciona', 'Sem palestra.<br><i>Sistema aberto.</i>', [num(1, 'Você agenda', 'pelo link da bio'), num(2, 'A gente mostra', 'na sua loja ou online, com o sistema rodando'), num(3, 'Você decide', 'se faz sentido, montamos o próximo passo')])),
 slide(4, T, tela('O que você vai ver', 'A loja funcionando<br><i>de verdade.</i>', 'mesas', 78, 'Salão, cozinha, entrega, caixa, estoque e contas no mesmo lugar.')),
 slide(5, T, bloco('Para quem é', 'Hamburgueria, pizzaria,<br><i>lanchonete, restaurante.</i>', [chk('Atende no salão e na entrega', 'e quer tudo na mesma fila'), chk('Já cresceu além do caderno', 'e sente isso toda sexta'), chk('Quer sair do balcão', 'sem perder a loja de vista')])),
 cta('Sua loja inteira.<br><i>Um só lugar.</i>', 'Escolha o horário e <b>veja o Dedikar Food por dentro.</b>', 'Envie para quem tem loja')])
PLANO = [('QuantosLugares','tech',0,'pulse'),('VendeuSobrou','cinema',1,'glitch'),('CaixaNaoBateu','ritmo',1,'pulse'),('ContadorPapel','leve',1,'ambient'),('Demonstracao','classico',0,'glitch')]
G = pathlib.Path(__file__).parent; OUT = pathlib.Path('/home/claude/work/out'); TR = '/home/claude/dedikar-midia/trilhas/2027/loop_'
if __name__ == '__main__':
    a = sys.argv[1:]; pv = 'previa' in a; so = [x for x in a if x != 'previa']
    for n, kit, var, trilha in PLANO:
        if so and n not in so: continue
        pasta, S = D[n]
        if pv: render(n, S, '/home/claude/work/food/car'); continue
        anim = OUT/'anim'/pasta; render_anim(n, S, anim); K = KITS[kit]; out = G.parent/pasta; out.mkdir(parents=True, exist_ok=True)
        for i in range(1, len(S)+1):
            cut = f'/home/claude/work/_tr_{n}_{i}.wav'
            subprocess.run(['ffmpeg','-v','error','-y','-ss',str((i-1)*9 % 70),'-i',TR+trilha+'.mp3','-t','9','-af','afade=t=in:st=0:d=0.6,afade=t=out:st=8.2:d=0.8',cut], check=True)
            ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
            mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, len(S), K, var, None), dur=9.0, voz=cut, voz_vol=0.35)
        print('ok', n, flush=True)
