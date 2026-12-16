"""Carrosséis e posts · lote 2 (22–27/12/2026). @dedikar.ia sem Reativa; @ottogurgel.ofc sem Dedikar.
Uso: python3 car_2227.py [Nome ...]"""
import json, pathlib, sys
from base import slide, num, chk
from semana import T, bloco
from semana3 import tela, tela_html, TCSS
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
from car_1720 import cta_diag
import base_og as O

D = {}
D['Pronto2027'] = ('dedikar/2026-12-22-pronto-2027', [
 slide(1, T, '''<div class=k>— Transformação Inteligente</div><h1 style="font-size:96px">Sua empresa está<br><i>pronta para 2027?</i></h1>
<p>Sete perguntas para responder <b>antes de 1º de janeiro.</b> Conte quantos "sim" você tem.</p>''', capa=True),
 slide(2, T, bloco('Números', 'Você sabe<br><i>sem abrir planilha?</i>', [
   num(1, 'Quanto entrou em dezembro', 'e quanto sobrou de verdade'),
   num(2, 'Qual é a sua meta de janeiro', 'por vendedor, não só no total')])),
 slide(3, T, bloco('Clientes', 'Quem compra<br><i>e quem sumiu?</i>', [
   num(3, 'Os 20 clientes que mais compram', 'você sabe quem são'),
   num(4, 'Quem não volta há 6 meses', 'tem alguém cuidando disso')])),
 slide(4, T, bloco('Equipe', 'A empresa anda<br><i>sem você?</i>', [
   num(5, 'As tarefas críticas estão escritas', 'cobrança, pedidos, atendimento'),
   num(6, 'Você consegue tirar uma semana', 'sem o telefone tocar o tempo todo')])),
 slide(5, T, bloco('Tecnologia', 'A IA trabalha<br><i>a seu favor?</i>', [
   num(7, 'Existe regra para o uso de IA', 'quem usa, para quê e com quais dados'),
   chk('Menos de 4 "sim"?', 'janeiro é o mês para corrigir, não para descobrir')])),
 cta_diag('Responda as sete<br><i>com a gente.</i>', 'No diagnóstico, a gente olha cada uma dessas perguntas na sua empresa e entrega as prioridades em ordem.', 'Envie para o seu sócio'),
])

D['Agente'] = ('dedikar/2026-12-23-agente-faz', [
 slide(1, T, '''<div class=k>— Dedikar Intelligence</div><h1 style="font-size:94px">O que um agente de IA<br><i>faz na sua empresa.</i></h1>
<p>E o que ele <b>não</b> faz. Sem promessa mágica.</p>''', capa=True),
 slide(2, T, bloco('O que ele faz', 'Trabalho repetitivo,<br><i>sem cansar.</i>', [
   chk('Responde a primeira mensagem', 'na hora, inclusive à noite'),
   chk('Organiza e-mails e agenda', 'separa o urgente do resto'),
   chk('Lembra prazos e cobranças', 'para a pessoa certa, no dia certo')])),
 slide(3, T, bloco('O que ele não faz', 'Decisão continua<br><i>sendo sua.</i>', [
   num('✕', 'Não fecha negócio sozinho', 'proposta e preço passam por você'),
   num('✕', 'Não inventa informação', 'só responde com o que a empresa ensinou'),
   num('✕', 'Não substitui a equipe', 'tira dela o que é repetitivo')])),
 slide(4, T, tela('Na prática', 'Automações<br><i>que você aprova.</i>', 'crm-dedikar-automacoes', 'crm · automações', 'Gatilho, condição e ação. Cada regra é aprovada antes de rodar. Dados de demonstração.')),
 slide(5, T, bloco('Antes de ligar um agente', 'Três perguntas<br><i>obrigatórias.</i>', [
   num(1, 'Qual tarefa ele vai tirar da equipe', 'uma de cada vez'),
   num(2, 'Com quais dados ele trabalha', 'e o que nunca pode ver'),
   num(3, 'Quem confere o que ele faz', 'todo agente tem um responsável')])),
 cta_diag('Qual tarefa da sua equipe<br><i>vira agente primeiro?</i>', 'No diagnóstico, a gente encontra a tarefa que mais rouba tempo e mostra como automatizar com segurança.', 'Envie para quem vive no WhatsApp'),
])

D['Retro2026'] = ('dedikar/2026-12-27-retrospectiva-2026', [
 slide(1, T, TCSS + '''<div class=k>— Retrospectiva 2026</div><h1 style="font-size:96px">O que a Dedikar<br><i>entregou em 2026.</i></h1>
<p>Projetos reais, rodando hoje. <b>Nomes e números protegidos.</b></p>''' + tela_html('portal-inicio', 'portal de gestão · dados protegidos', 400), capa=True),
 slide(2, T, tela('Gestão', 'Um portal com<br><i>financeiro e frota.</i>', 'portal-financeiro', 'portal de gestão · locadora', 'Financeiro, frota e manutenção no mesmo lugar, rodando no servidor do próprio cliente.')),
 slide(3, T, tela('Site', 'Um site que<br><i>gera contato.</i>', 'site-locadora', 'site · locadora', 'Site novo, com formulário que cai direto no atendimento.')),
 slide(4, T, tela('Hospedagem', 'O CRM de<br><i>uma pousada.</i>', 'pousada', 'crm · pousada', 'Reservas, hóspedes e retorno organizados, com dados protegidos.')),
 slide(5, T, tela('Comercial', 'O nosso<br><i>próprio CRM.</i>', 'crm-dedikar', 'crm · dados de demonstração', 'Funil, tarefas e automações: o sistema que usamos para vender e que entregamos para clientes.')),
 cta_diag('Em 2027, o próximo<br><i>pode ser o seu.</i>', 'Obrigado a cada empresa que confiou na Dedikar em 2026.', 'Obrigado, 2026'),
])

# ---------------- @ottogurgel.ofc ----------------
def frase(txt, sub): return O.slide(1, 1, f'''<div class=quote>“</div><h2 style="font-size:82px;line-height:1.12">{txt}</h2><div class=bar></div><p>{sub}</p>''')
def obloco(k, h2, itens): return f'<div class=k>{k}</div><h2>{h2}</h2><div style="display:flex;flex-direction:column;gap:14px">{"".join(itens)}</div>'
OT = 6
D['OG_Equipe'] = ('ottogurgel/2026-12-23-frase-equipe', [
 frase('Equipe cansada não precisa de discurso. <i>Precisa de prioridade clara.</i>', 'Em dezembro, <b>menos tarefas e mais foco</b> rendem mais do que motivação.')])
D['OG_Decisoes'] = ('ottogurgel/2026-12-26-decisoes-janeiro', [
 O.slide(1, OT, '''<div class=k>Gestão</div><h1>5 decisões<br><i>antes de janeiro.</i></h1><div class=bar></div><p>Quem decide em dezembro <b>começa o ano andando.</b></p>''', capa=True),
 O.slide(2, OT, obloco('Decisão 1', 'A meta de janeiro,<br><i>por pessoa.</i>', [O.num(1, 'Número por vendedor', 'não só o total da empresa'), O.num(2, 'Combinada olhando no olho', 'antes do recesso')])),
 O.slide(3, OT, obloco('Decisão 2', 'O que <i>parar</i><br>de fazer.', [O.num(1, 'Uma tarefa que não dá resultado', 'e que todo mundo faz por hábito'), O.num(2, 'Um cliente que só dá prejuízo', 'e você ainda atende igual')])),
 O.slide(4, OT, obloco('Decisões 3 e 4', 'Caixa e <i>pessoas.</i>', [O.num(3, 'O caixa das 4 primeiras semanas', 'o que vence e o que entra, com data'), O.num(4, 'Quem precisa de conversa', 'promoção, ajuste ou desligamento')])),
 O.slide(5, OT, obloco('Decisão 5', 'A sua <i>agenda.</i>', [O.chk('Um horário fixo para pensar', 'sem telefone, toda semana'), O.chk('Uma reunião curta com o time', 'mesmo dia, mesmo horário')])),
 O.slide(6, OT, '''<div class=k>Resumo</div><h2>Janeiro começa<br><i>em dezembro.</i></h2><div class=bar></div><p>Meta por pessoa, o que parar, caixa, pessoas e <b>a sua agenda.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para o seu sócio ↗</span>'),
])
D['OG_Domingo27'] = ('ottogurgel/2026-12-27-domingo-descanso', [
 O.slide(1, 1, '''<div class=k>Domingo · fim de ano</div><h2 style="font-size:84px">Descansar também<br><i>é gestão.</i></h2><div class=bar></div>
<p>Dono esgotado decide mal. Esta semana, <b>desligue de verdade</b> por pelo menos um dia. Janeiro agradece.</p>''')])

PLANO = [('Pronto2027', 'tech', 1), ('Agente', 'leve', 2), ('Retro2026', 'cinema', 0), ('OG_Equipe', 'leve', 2), ('OG_Decisoes', 'ritmo', 0), ('OG_Domingo27', 'leve', 1)]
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
