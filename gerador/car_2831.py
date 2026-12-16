"""Carrosséis e posts · lote 3 (28–31/12/2026). Uso: python3 car_2831.py [Nome ...]"""
import json, pathlib, sys
from base import slide, num, chk
from semana import T, bloco
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
from car_1720 import cta_diag
import base_og as O

D = {}
D['Diag197'] = ('dedikar/2026-12-29-diagnostico-197', [
 slide(1, T, '''<div class=k>— Diagnóstico Transformação Inteligente</div><h1 style="font-size:96px">45 minutos para saber<br><i>por onde começar 2027.</i></h1>
<div class=big><div class=v>R$ <span class=g>197</span></div><div class=l>até 31/12 · a partir de janeiro, <b style="color:#fff">R$ 597</b></div></div>''', capa=True),
 slide(2, T, bloco('O que você recebe', 'Quatro entregas,<br><i>sem enrolação.</i>', [
   num(1, 'Pré-diagnóstico', 'perguntas rápidas sobre a operação'),
   num(2, 'Reunião de 45 minutos', 'onde a empresa perde tempo e dinheiro'),
   num(3, 'Relatório com 3 a 5 oportunidades', 'em ordem de prioridade, com custo estimado'),
   num(4, 'Devolutiva de 30 minutos', 'o relatório explicado, item por item')])),
 slide(3, T, bloco('Para quem é', 'Faz sentido<br><i>se você…</i>', [
   chk('Sente que trabalha muito e sobra pouco', 'e não sabe exatamente onde vaza'),
   chk('Quer usar IA, mas com critério', 'e não por moda'),
   chk('Vai planejar 2027 agora', 'e quer prioridade clara')])),
 slide(4, T, bloco('Depois do diagnóstico', 'Você decide<br><i>o próximo passo.</i>', [
   chk('Sem obrigação de contratar', 'o relatório é seu'),
   chk('Se fechar projeto em até 30 dias', 'os R$ 197 são abatidos do valor')])),
 slide(5, T, '''<div class=k>— O valor</div><h2>O preço muda<br><i>em 1º de janeiro.</i></h2>
<div class=big><div class=v>R$ <span class=g>197</span></div><div class=l>até 31/12 · depois, <b style="color:#fff">R$ 597</b> pelo mesmo diagnóstico</div></div>'''),
 cta_diag('Comece 2027<br><i>com prioridade clara.</i>', 'Agende pelo link da bio. A gente chama você no WhatsApp para combinar o horário.', 'Envie para o seu sócio'),
])

D['Comercial4'] = ('dedikar/2026-12-30-comercial-4-numeros', [
 slide(1, T, '''<div class=k>— Dedikar Comercial</div><h1 style="font-size:94px">A meta comercial de 2027<br><i>em 4 números.</i></h1>
<p>Faturamento é resultado. <b>Estes quatro são o que você controla.</b></p>''', capa=True),
 slide(2, T, bloco('Número 1', 'Tempo de resposta<br><i>ao contato novo.</i>', [
   num('⏱', 'Quanto demora a primeira resposta', 'quem responde primeiro costuma levar'),
   chk('Meta sugerida', 'minutos, não horas')])),
 slide(3, T, bloco('Número 2', 'Taxa de conversão<br><i>do orçamento.</i>', [
   num('%', 'De cada 10 orçamentos, quantos fecham', 'por vendedor, todo mês'),
   chk('Onde melhora', 'follow-up com data marcada')])),
 slide(4, T, bloco('Número 3', 'Ticket<br><i>médio.</i>', [
   num('R$', 'Quanto vale cada venda, em média', 'e se está subindo ou caindo'),
   chk('Onde melhora', 'oferta complementar na hora certa')])),
 slide(5, T, bloco('Número 4', 'Cliente que<br><i>volta.</i>', [
   num('↺', 'Quantos clientes compraram de novo', 'nos últimos 6 meses'),
   chk('Onde melhora', 'lembrete de recompra no dia certo')])),
 cta_diag('Você sabe esses<br><i>quatro números hoje?</i>', 'No diagnóstico, a gente levanta os seus números e mostra qual deles mexer primeiro.', 'Envie para quem vende'),
])

def frase(txt, sub): return O.slide(1, 1, f'''<div class=quote>“</div><h2 style="font-size:82px;line-height:1.12">{txt}</h2><div class=bar></div><p>{sub}</p>''')
def obloco(k, h2, itens): return f'<div class=k>{k}</div><h2>{h2}</h2><div style="display:flex;flex-direction:column;gap:14px">{"".join(itens)}</div>'
OT = 6
D['OG_Meta2027'] = ('ottogurgel/2026-12-29-meta-2027', [
 O.slide(1, OT, '''<div class=k>Gestão comercial</div><h1>Meta 2027:<br><i>divida para cumprir.</i></h1><div class=bar></div><p>Meta anual sozinha não diz <b>o que fazer na segunda-feira.</b></p>''', capa=True),
 O.slide(2, OT, obloco('Passo 1', 'Do ano para<br><i>o mês.</i>', [O.num(1, 'Respeite a sazonalidade', 'janeiro não é igual a novembro'), O.num(2, 'Use o histórico', 'quanto cada mês vendeu em 2026')])),
 O.slide(3, OT, obloco('Passo 2', 'Do mês para<br><i>a semana.</i>', [O.num(1, 'Quatro números por mês', 'um por semana, acompanhado toda segunda'), O.num(2, 'Semana ruim aparece cedo', 'dá tempo de corrigir')])),
 O.slide(4, OT, obloco('Passo 3', 'Da equipe para<br><i>o vendedor.</i>', [O.num(1, 'Cada um com o seu número', 'combinado olhando no olho'), O.num(2, 'Meta de atividade também', 'contatos, visitas e propostas')])),
 O.slide(5, OT, obloco('Passo 4', 'Acompanhe<br><i>toda semana.</i>', [O.chk('15 minutos na segunda', 'onde estamos e o que muda'), O.chk('Sem bronca geral', 'conversa individual com quem está atrás')])),
 O.slide(6, OT, '''<div class=k>Resumo</div><h2>Meta boa<br><i>cabe numa semana.</i></h2><div class=bar></div><p>Ano, mês, semana e vendedor, com <b>acompanhamento toda segunda.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para o gestor comercial ↗</span>'),
])
D['OG_Segunda'] = ('ottogurgel/2026-12-30-frase-segunda', [
 frase('O ano não muda no dia 1º. <i>Muda na primeira segunda-feira</i> em que você faz diferente.', 'Promessa de réveillon é intenção. <b>Rotina nova é decisão.</b>')])

PLANO = [('Diag197', 'tech', 2), ('Comercial4', 'ritmo', 1), ('OG_Meta2027', 'leve', 0), ('OG_Segunda', 'cinema', 1)]
G = pathlib.Path(__file__).parent; OUT = pathlib.Path('/home/claude/work/out')
if __name__ == '__main__':
    so = sys.argv[1:]
    for n, kit, var in PLANO:
        if so and n not in so: continue
        pasta, S = D[n]; anim = OUT/'anim'/pasta; render_anim(n, S, anim)
        K = KITS[kit]; tot = len(S); out = G.parent/pasta; out.mkdir(parents=True, exist_ok=True)
        for i in range(1, tot+1):
            ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
            mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, tot, K, var, None), dur=9.0)
        print('ok', n, flush=True)
