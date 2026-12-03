"""03/12/2026 · Alerta ao Empresário · abertura da série Transformação Inteligente."""
from base import slide, num, chk
from semana import T, bloco
from semana3 import capa_inst, tela, cta_inst

D = {}
D['Trabalha'] = ('dedikar/2026-12-03-quem-trabalha-para-quem', [
 slide(1, T, capa_inst('Alerta ao empresário', 'Você trabalha<br>para a empresa<br><i>ou ela para você?</i>',
       'Se você demorou para responder, <b>este carrossel é para você.</b>', 'portal-inicio', 'gestão · visão do dono', maxh=400), capa=True),
 slide(2, T, bloco('O sintoma', 'O dono virou<br><i>o gargalo.</i>', [
   num(1, 'Tudo passa por você', 'preço, desconto, cobrança, escala, cliente bravo'),
   num(2, 'Primeiro a chegar, último a sair', 'e ainda leva coisa para resolver em casa'),
   num(3, 'Férias com o celular na mão', 'se você para, a empresa para')])),
 slide(3, T, bloco('Onde o seu dia vai', 'Trabalho de sistema<br><i>feito na mão.</i>', [
   num(1, 'A mesma pergunta, várias vezes ao dia', 'horário, valor, prazo, disponibilidade'),
   num(2, 'Conferir pagamento um por um', 'extrato de um lado, planilha do outro'),
   num(3, 'Relatório montado no domingo', 'copiando dados de três lugares')])),
 slide(4, T, bloco('O preço disso', 'A conta que<br><i>ninguém faz.</i>', [
   num(1, 'Cada hora no operacional', 'é uma hora a menos vendendo e planejando'),
   num(2, 'Decisão no escuro', 'sem número do dia, a decisão vira palpite'),
   num(3, 'Crescer vira sinônimo de cansar', 'a empresa só cresce até onde você aguenta')])),
 slide(5, T, tela('Na prática', 'A empresa trabalhando<br><i>no seu lugar.</i>', 'crm-dedikar-automacoes', 'crm · automações',
       'Atendimento, cobrança e lembretes rodando sozinhos. Você entra para decidir. Dados de demonstração.')),
 slide(6, T, """<div class=k>— Diagnóstico Transformação Inteligente</div><h2>Quer a empresa <i>trabalhando para você?</i></h2>
<p>A <b>Dedikar Transformação Inteligente</b> entende a sua rotina, encontra o que dá para automatizar e implanta. Começa com um diagnóstico de 45 minutos.</p>
<div class=pill style="font-size:42px;padding:22px 40px;letter-spacing:3px">dedikaria.com.br/fundadores</div>
<p style="font-size:30px;color:#9a9ca8">R$ 197 · 20 vagas de fundador · abatido do projeto fechado em até 30 dias</p>""", foot=('@dedikar.ia · dedikaria.com.br', 'Envie para o seu sócio')),
])
