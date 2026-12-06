"""Programa Clientes Fundadores · lançamento (08/12) e Reativa climatização (09/12)."""
from base import slide, num, chk
from semana import T, bloco
from semana3 import capa_inst, tela

def cta(h2, texto, foot):
    return slide(6, T, f'''<div class=k>— Programa Clientes Fundadores</div><h2>{h2}</h2>
<p>{texto}</p>
<div class=pill style="font-size:42px;padding:22px 40px;letter-spacing:3px">dedikaria.com.br/fundadores</div>
<p style="font-size:30px;color:#9a9ca8">Link na bio · vagas contadas pelo sistema, sem prazo inventado</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))

D = {}
D['Fundadores'] = ('dedikar/2026-12-08-programa-fundadores', [
 slide(1, T, capa_inst('Programa Clientes Fundadores', 'As primeiras empresas<br><i>caminham com a gente.</i>',
       'Duas condições de fundador. <b>Vagas reais, contadas pelo sistema.</b>', 'portal-inicio', 'gestão · plataforma dedikar', maxh=380), capa=True),
 slide(2, T, bloco('Por que agora', 'Menos operacional<br><i>em 2027.</i>', [
   num(1, 'Você entende onde perde tempo', 'antes de gastar com qualquer sistema'),
   num(2, 'A gente implanta junto', 'no jeito que a sua empresa já trabalha'),
   num(3, 'Quem entra primeiro paga menos', 'e ajuda a construir o que vem depois')])),
 slide(3, T, bloco('Oferta 1 · consultoria', 'Diagnóstico Transformação<br><i>Inteligente.</i>', [
   chk('Reunião de 45 min sobre a sua rotina', 'vendas, atendimento e financeiro'),
   chk('Relatório com 3 a 5 oportunidades', 'priorizadas, com o custo de cada uma'),
   chk('R$ 197 · 20 vagas', 'abatido do projeto fechado em até 30 dias')])),
 slide(4, T, bloco('Oferta 2 · sistema', 'Reativa:<br><i>clientes de volta.</i>', [
   chk('Acha na carteira quem precisa voltar', 'manutenção, retorno, contrato, orçamento'),
   chk('Conversa no WhatsApp com a sua aprovação', 'e passa para a equipe o que precisa de gente'),
   chk('R$ 197/mês por 12 meses · 50 vagas', 'depois R$ 297/mês; paga só quando liberar')])),
 slide(5, T, bloco('Sem letra miúda', 'O que é<br><i>cobrado à parte.</i>', [
   num(1, 'WhatsApp oficial, se você quiser', 'a Meta cobra direto da sua empresa'),
   num(2, 'Implantação fora do padrão', 'orçada antes, se for o caso'),
   num(3, 'Nada de resultado garantido', 'a gente mostra no painel o que aconteceu')])),
 cta('Quer uma das <i>vagas de fundador?</i>', 'Escolha a oferta, reserve a vaga e escolha o dia da reunião. Tudo na mesma página.', 'Envie para o seu sócio'),
])
D['ReativaClima'] = ('dedikar/2026-12-09-reativa-climatizacao', [
 slide(1, T, capa_inst('Climatização · alta temporada', 'Quem cuida da sua carteira<br><i>enquanto a equipe está no telhado?</i>',
       'Dezembro a março lota a agenda. <b>E o cliente antigo fica esperando ninguém.</b>', 'portal-frota-manut', 'painel · manutenção (valores ocultos)', maxh=380), capa=True),
 slide(2, T, bloco('O que fica para trás', 'Receita que<br><i>já é sua.</i>', [
   num(1, 'Manutenção semestral que ninguém lembrou', 'o cliente só liga quando quebra'),
   num(2, 'Higienização e PMOC vencendo', 'sem aviso, sem agenda, sem serviço'),
   num(3, 'Contrato que acabou e não renovou', 'e o cliente foi para o concorrente')])),
 slide(3, T, bloco('Como a Reativa trabalha', 'Todo dia,<br><i>sem você pedir.</i>', [
   chk('Lê a carteira e os aparelhos', 'e mostra quem está vencendo'),
   chk('Você aprova a campanha', 'nada sai sem o seu ok'),
   chk('O agente conversa e agenda', 'nos horários que você cadastrou')])),
 slide(4, T, bloco('No dia a dia', 'O técnico fecha<br><i>e já marca o próximo.</i>', [
   num(1, 'Conclui o serviço no celular', 'com o prazo do próximo lembrete'),
   num(2, 'O cliente recebe o aviso na hora certa', 'sem ninguém precisar lembrar'),
   num(3, 'O painel mostra o que voltou', 'separando confirmado de estimativa')])),
 slide(5, T, bloco('Fundadores', 'Condição para as<br><i>50 primeiras empresas.</i>', [
   chk('R$ 197/mês nos 12 primeiros meses', 'depois R$ 297/mês, preço de tabela'),
   chk('Ativação padrão incluída', 'sem taxa: carteira por planilha + configuração'),
   chk('Só paga quando a conta for liberada', 'cancelamento sem multa')])),
 cta('Sua carteira <i>pode trabalhar por você.</i>', 'Escolha o dia da demonstração e veja a Reativa com a realidade da sua empresa.', 'Envie para quem cuida da agenda'),
])
