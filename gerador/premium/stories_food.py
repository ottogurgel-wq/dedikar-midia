"""Stories do lançamento do Dedikar Food (04-08/01/2027). Uso: python3 stories_food.py [previa] [chave ...]"""
import sys
import stories_2901 as B
from food_base import *
from reel_premium import html as _h
B.CSS = CSS + '.larg .mini{height:300px}.larg .mini img{width:100%}.ctab{position:absolute;left:0;right:0;text-align:center}'
B.html = lambda c, l, d, css, js, tp: _h(c, l, d, css, JS, tp.replace('Dedikar <b>IA</b>', 'Dedikar <b>Food</b>'))
P = '2027-01-stories-food'
def pill(t, d=.8): return f'<div style="text-align:center;margin-top:70px"><div class=pill data-d={d} data-m=pop>{t}</div></div>'
def T(k, h, c=''): return f'<div style="padding-top:120px"><div class="k {c}">[ {k} ]</div><div class=h data-d=.1>{h}</div>'
def fim(k, h, p, s=''): return T(k, h, 'gr').replace('padding-top:120px', 'padding-top:300px;text-align:center') + (f'<div class="h md" style="margin-top:34px;color:#c6cee0" data-d=.45>{s}</div>' if s else '') + pill(p) + '</div>'
FEED = 'Veja no perfil · @dedikar.ia'; AG = 'Agende a sua · link na bio'
def dor(k, h, *l): return T(k, h, 'co') + '<div style="margin-top:56px">' + ''.join(lug(e, b, s, .7+.55*i) for i, (e, b, s) in enumerate(l)) + '</div></div>'
def tl(k, h, *a, **kw): return tela(k, h, *a, **kw)
A = '255,181,71'; C = '56,217,236'; V = '255,122,107'; G = '61,220,151'
S = {
 '04-10h': ('LANÇAMENTO', A, dor('Lançamento hoje', 'Hoje sua loja <i class=g>muda de lugar.</i>', ('📓', 'Sai do caderno', 'o estoque'), ('📊', 'Sai da planilha', 'as contas'), ('🧾', 'Sai do papel', 'a comanda')), MARCA + pill('Hoje, 11h30 · no feed', 1.0)),
 '04-16h': ('POR DENTRO', C, tl('Já viu por dentro?', 'O dia da loja <i class=g>ao vivo.</i>', 'inicio', 880, 95, 95), fim('Demonstrações abertas', 'Sua loja inteira. <i class=g>Um só lugar.</i>', AG, 'Na sua loja ou online.')),
 '05-10h': ('LUCRO', V, dor('Bom dia, dono', 'Vendeu muito ontem. <i class=g>Sobrou quanto?</i>', ('💰', 'Faturou', 'isso você sabe'), ('❓', 'Sobrou', 'e isso?')), fim('Hoje, 11h30', 'Loja cheia <i class=g>não é lucro.</i>', FEED)),
 '05-16h': ('RELATÓRIOS', C, tl('Sem planilha', 'O mês inteiro <i class=g>em movimento.</i>', 'relatorios', 880, 60, 760, .9, 3.2), fim('Hoje, 18h30', 'O Dedikar Food por dentro, <i class=g>em 1 minuto.</i>', FEED)),
 '06-10h': ('ESTOQUE', V, dor('Hoje é quarta', 'O que vai faltar <i class=g>na sexta?</i>', ('🍔', 'O pão?', ''), ('🧀', 'O queijo?', ''), ('🥤', 'O refrigerante?', '')), fim('Hoje, 11h30', 'Dá para saber <i class=g>antes.</i>', FEED)),
 '06-16h': ('CAIXA', A, tl('Fim do dia', 'Bateu <i class=g>ou não bateu?</i>', 'caixa', 760, 440, 440, ring=(334, 560, 80, 150, 1.6)), fim('Hoje, 18h30', 'O caixa não bateu. <i class=g>E agora?</i>', FEED)),
 '07-10h': ('CONTADOR', V, dor('O contador perguntou', 'Cadê a nota <i class=g>daquele fornecedor?</i>', ('🗄️', 'Na gaveta?', ''), ('📱', 'No celular de alguém?', ''), ('🤷', 'Ninguém sabe', '')), fim('Hoje, 11h30', 'Chega de <i class=g>caçar papel.</i>', FEED)),
 '07-16h': ('OPERAÇÃO', C, tit('Quinta à tarde', 'Salão, cozinha e entrega <i class=g>na mesma tela.</i>') + '<div class=larg style="margin-top:44px;display:flex;flex-direction:column;gap:20px">' + ''.join(mini(i, n, .5+.6*j, y) for j, (i, n, y) in enumerate([('mesas', 'Salão', 455), ('cozinha', 'Cozinha', 95), ('acerto', 'Entrega', 655)])) + '</div>', fim('Hoje, 18h30', 'Uma sexta à noite, <i class=g>hora a hora.</i>', FEED)),
 '08-10h': ('PARA O DONO', V, dor('Sexta-feira', 'Hoje dá para sair <i class=g>do balcão?</i>', ('🏷️', 'Quem autoriza o desconto?', ''), ('💵', 'Quem confere o caixa?', ''), ('📦', 'Quem vê o que falta?', '')), fim('Hoje, 11h30', 'O dono que <i class=g>saiu do balcão.</i>', FEED)),
 '08-16h': ('DEMONSTRAÇÕES ABERTAS', G, T('Você viu a semana', 'Agora veja <i class=g>a sua loja.</i>') + '<div style="margin-top:56px">' + lug('🏪', 'Na sua loja', 'a gente combina o dia', .7) + lug('💻', 'Online', 'de onde você estiver', 1.3) + '</div></div>', fim('Demonstrações abertas', 'Escolha <i class=g>o seu horário.</i>', AG, 'Você vê o sistema funcionando.')),
}
B.S = {k: (P, f'Story_Food_2027-01-{k.replace("-", "_")}', *v) for k, v in S.items()}
ENT = ['entrada_boom', 'entrada_glitch', 'entrada_tambor', 'entrada_reveal']
B.EV = {k: [(ENT[i % 4], 0, .4)] + ([('pop_card', .7+.55*j, .3) for j in range(2)] if i % 2 == 0 else [('meio_scanner', .9, .3)]) + [('meio_swish', 4.8, .3), ('chime_cta' if k in ('04-16h', '08-16h') else 'fecho_sucesso', 5.6, .4)] for i, k in enumerate(S)}
if __name__ == '__main__':
    a = sys.argv[1:]; pv = 'previa' in a
    for k in [x for x in a if x != 'previa'] or S: print(B.job(k, previa=pv), flush=True)
