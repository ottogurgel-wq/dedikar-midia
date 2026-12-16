"""Carrosséis @dedikar.ia · lote 1 (17–20/12/2026): Hub de Soluções, sem Reativa, CTA no diagnóstico.
Uso: python3 car_1720.py [Nome ...]  → MP4 animados com som em dedikar/<pasta>/"""
import json, pathlib, sys
from base import slide, num, chk
from semana import T, bloco
from semana3 import tela, tela_html, TCSS
from anim import render_anim
from sfx2 import KITS, plano_slide, mix

FONTE = '<p class=note style="font-size:20px">{}</p>'

def cta_diag(h2, texto, foot, k='Diagnóstico · 45 min'):
    return slide(6, T, f'''<div class=k>— {k}</div><h2>{h2}</h2>
<p>{texto}</p>
<div class=pill style="font-size:40px;padding:22px 40px;letter-spacing:3px">Link na bio · dedikaria.com.br</div>
<p style="font-size:30px;color:#9a9ca8">R$ 197 até 31/12 · a partir de janeiro, R$ 597</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))

D = {}
D['Governanca'] = ('dedikar/2026-12-17-governanca-ia', [
 slide(1, T, '''<div class=k>— Dedikar Intelligence · Governança de IA</div><h1 style="font-size:94px">A sua empresa já usa IA.<br><i>Quem decide como?</i></h1>
<div class=big><div class=v><span class=g data-count=86 data-at=1.2>86</span>%</div><div class=l>dos brasileiros ouvidos dizem que a empresa onde trabalham <b style="color:#fff">já usa IA</b></div></div>''' + FONTE.format('KPMG · Confiança, atitudes e uso de IA · 2025'), capa=True),
 slide(2, T, '''<div class=k>— O outro número</div><h2>Regra, quase<br><i>ninguém tem.</i></h2>
<div class=big style="border-color:#ff7a6b;box-shadow:0 0 70px rgba(255,122,107,.2);background:linear-gradient(90deg,rgba(255,122,107,.14),rgba(255,122,107,.03))"><div class=v><span data-count=11 data-at=1.2>11</span>%</div><div class=l>das empresas brasileiras pesquisadas atingem o critério de <b style="color:#fff">governança de IA</b></div></div>''' + FONTE.format('Leega · Raio-X da IA no Brasil · out/2026')),
 slide(3, T, bloco('O que acontece sem regra', 'IA sem dono<br><i>vira risco.</i>', [
   num(1, 'Dado de cliente colado no chat', 'planilha, contrato, CPF, sem ninguém saber'),
   num(2, 'Resposta inventada indo para o cliente', 'porque ninguém confere antes de enviar'),
   num(3, 'Cada um com uma ferramenta', 'e ninguém sabe quanto a empresa gasta')])),
 slide(4, T, bloco('Governança, sem burocracia', 'Quatro perguntas<br><i>respondidas.</i>', [
   num(1, 'Quem pode usar', 'e com qual ferramenta'),
   num(2, 'Para quê', 'o que está liberado e o que é proibido'),
   num(3, 'Com quais dados', 'o que nunca sai da empresa'),
   num(4, 'Quem responde', 'quando alguma coisa dá errado')])),
 slide(5, T, bloco('O que a Dedikar Intelligence entrega', 'Regra clara,<br><i>equipe tranquila.</i>', [
   chk('Política de uso de IA', 'escrita com a sua equipe, em linguagem simples'),
   chk('Ferramentas aprovadas', 'e quanto custa cada uma por mês'),
   chk('Registro de incidentes', 'o que deu errado e o que mudou depois')])),
 cta_diag('Antes de usar mais IA,<br><i>organize a que já usa.</i>', 'No diagnóstico, a gente mapeia onde a IA já entra na sua empresa e o que precisa de regra.', 'Envie para o seu sócio'),
])

D['FollowUp'] = ('dedikar/2026-12-18-follow-up', [
 slide(1, T, '''<div class=k>— Dedikar Comercial</div><h1 style="font-size:96px">Você não perdeu a venda.<br><i>Perdeu o follow-up.</i></h1>
<p>O orçamento foi enviado. <b>E depois, quem lembrou?</b></p>''', capa=True),
 slide(2, T, bloco('A cena', 'Sexta, 17h.<br><i>Orçamento enviado.</i>', [
   num('SEX', 'Proposta enviada', 'o cliente disse "vou ver e te falo"'),
   num('SEG', 'Ninguém lembrou', 'a equipe foi para o próximo atendimento'),
   num('QUA', 'O cliente fechou', 'com o concorrente que ligou de volta')])),
 slide(3, T, bloco('Onde a venda escapa', 'Três vazamentos<br><i>comuns.</i>', [
   chk('Orçamento sem data de retorno', 'ninguém sabe quando cobrar'),
   chk('Follow-up na cabeça do vendedor', 'se ele sai, a carteira vai junto'),
   chk('Funil numa lista de WhatsApp', 'sem saber quanto está em negociação')])),
 slide(4, T, tela('Como fica no sistema', 'Cada orçamento<br><i>com próximo passo.</i>', 'crm-dedikar-negocios', 'crm · dados de demonstração', 'Etapa, prazo e responsável em cada negócio. Nomes e valores fictícios.')),
 slide(5, T, bloco('O que muda', 'Ninguém depende<br><i>de lembrar.</i>', [
   num(1, 'Lembrete no dia certo', 'para o vendedor certo'),
   num(2, 'Mensagem pronta', 'o vendedor revisa e envia'),
   num(3, 'Painel do funil', 'quanto está em negociação, por etapa')])),
 cta_diag('Quantos orçamentos<br><i>estão parados hoje?</i>', 'No diagnóstico, a gente olha o seu processo comercial e mostra onde a venda está escapando.', 'Envie para quem vende'),
])

D['Fechamento'] = ('dedikar/2026-12-20-fechamento-dezembro', [
 slide(1, T, TCSS + '''<div class=k>— Dedikar Gestão</div><h1 style="font-size:92px">Dezembro fechado<br><i>em uma tela.</i></h1>
<p>Quanto entrou, quanto saiu e <b>quanto sobrou</b>, sem montar planilha.</p>''' + tela_html('portal-financeiro', 'portal de gestão · dados protegidos', 420), capa=True),
 slide(2, T, bloco('A cena', '31/12, 18h.<br><i>Quanto sobrou?</i>', [
   num(1, 'O extrato do banco', 'numa aba'),
   num(2, 'A planilha de contas', 'em outra'),
   num(3, 'As notas no WhatsApp', 'e a resposta só chega em fevereiro')])),
 slide(3, T, tela('Fluxo de caixa', 'Entrou, saiu,<br><i>sobrou.</i>', 'portal-fluxo', 'portal de gestão · dados protegidos', 'O mês inteiro, dia a dia, num projeto real da Dedikar. Valores protegidos.')),
 slide(4, T, tela('Custo por operação', 'Onde o dinheiro<br><i>realmente vai.</i>', 'portal-frota-mes', 'portal de gestão · dados protegidos', 'Custo do mês por item da operação, sem conferir nota por nota.')),
 slide(5, T, bloco('Para começar 2027', 'Três números<br><i>que você precisa.</i>', [
   chk('Quanto entra por mês', 'a média real dos últimos meses'),
   chk('Quanto custa manter a porta aberta', 'o custo fixo, sem chute'),
   chk('Quanto sobra', 'o que dá para investir ou retirar')])),
 cta_diag('Comece janeiro<br><i>sabendo os números.</i>', 'No diagnóstico, a gente mostra como o seu financeiro pode caber em uma tela.', 'Envie para o seu sócio'),
])

PLANO = [('Governanca', 'tech', 0), ('FollowUp', 'leve', 1), ('Fechamento', 'cinema', 2)]
G = pathlib.Path(__file__).parent; O = pathlib.Path('/home/claude/work/out')
if __name__ == '__main__':
    so = sys.argv[1:]
    for n, kit, var in PLANO:
        if so and n not in so: continue
        pasta, S = D[n]; anim = O/'anim'/pasta; render_anim(n, S, anim)
        K = KITS[kit]; tot = len(S); out = G.parent/pasta; out.mkdir(parents=True, exist_ok=True)
        for i in range(1, tot+1):
            ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
            mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, tot, K, var, None), dur=9.0)
        print('ok', n, flush=True)
