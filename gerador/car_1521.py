"""Carrosséis @dedikar.ia e @ottogurgel.ofc · semana 16–21/12/2026 (lançamento Reativa ao vivo, vendas de fundador)."""
import base, base_og
from base import slide, num, chk
from semana import T, bloco
from semana3 import tela, tela_html, TCSS
from aovivo_carrosseis import cta_live

def cta_vendas(h2, texto, foot):
    return slide(6, T, f'''<div class=k>— Reativa · Clientes Fundadores</div><h2>{h2}</h2>
<p>{texto}</p>
<div class=pill style="font-size:40px;padding:22px 40px;letter-spacing:3px">Vagas de fundador · link na bio</div>
<p style="font-size:30px;color:#9a9ca8">Fecha domingo, 20/12, às 23h59 · 50 vagas reais</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))

def hora(h, t, s):
    return f'<div class=card><div class=n style="width:118px;font-size:26px">{h}</div><div><b>{t}</b><small>{s}</small></div></div>'

D = {}
D['Amanha'] = ('dedikar/2026-12-16-amanha-ao-vivo', [
 slide(1, T, '''<div class=k>— Reativa ao vivo · amanhã · 19h30</div><h1 style="font-size:92px">Amanhã.<br><i>O que você vai ver.</i></h1>
<p>A programação da apresentação, <b>minuto a minuto.</b> Online, pelo Google Meet.</p>''' + TCSS + tela_html('crm-dedikar', 'crm · dados de demonstração', 360), capa=True),
 slide(2, T, bloco('A programação', 'Uma hora,<br><i>bem dividida.</i>', [
   hora('19h30', 'Abertura e o problema', 'a receita que fica parada na carteira'),
   hora('19h45', 'A Reativa funcionando', 'com telas reais, do começo ao fim'),
   hora('20h05', 'Segmentos e perguntas', 'o seu caso, respondido ao vivo'),
   hora('20h15', 'Condições de fundador', 'apresentadas no final, com vagas reais')])),
 slide(3, T, bloco('19h45 · O sistema', 'Do começo<br><i>ao fim.</i>', [
   num(1, 'A planilha entra', 'a carteira de clientes, sem trocar de sistema'),
   num(2, 'As oportunidades aparecem', 'quem está vencendo, parado ou esquecido'),
   num(3, 'A campanha é aprovada', 'nada sai sem o seu ok'),
   num(4, 'O agente conversa no WhatsApp', 'e o painel mostra o que voltou')])),
 slide(4, T, bloco('20h05 · Para quem é', 'Climatização<br><i>em destaque.</i>', [
   chk('Climatização', 'manutenção, higienização e contrato anual'),
   chk('Oficinas e estética', 'revisão, retorno e pacote parado'),
   chk('Pousadas e energia solar', 'hóspede que não voltou e limpeza das placas')])),
 slide(5, T, bloco('Antes de entrar', 'Chegue com<br><i>a sua pergunta.</i>', [
   num(1, 'Quantos clientes você tem na carteira?', 'um número aproximado já ajuda'),
   num(2, 'Quando foi o último contato com eles?', 'a resposta costuma surpreender'),
   num(3, 'Quem cuida do retorno hoje?', 'se a resposta for "ninguém", venha')])),
 cta_live('Envie para o seu sócio'),
])

D['Hoje'] = ('dedikar/2026-12-17-hoje-1930', [
 slide(1, T, '''<div class=k>— Reativa ao vivo · hoje</div><h1 style="font-size:110px">Hoje,<br><i>às 19h30.</i></h1>
<div class=big><div class=v><span class=g>19h30</span></div><div class=l>Online, pelo Google Meet · <b style="color:#fff">uma hora</b></div></div>''', capa=True),
 slide(2, T, bloco('Como entrar', 'Três passos,<br><i>sem instalar nada.</i>', [
   num(1, 'Abra o link da sala', 'no seu e-mail, no grupo do WhatsApp ou na bio'),
   num(2, 'Entre 5 minutos antes', 'a apresentação começa no horário'),
   num(3, 'Computador ou celular', 'pelo navegador ou pelo app do Meet')])),
 slide(3, T, bloco('Ainda não se inscreveu?', 'Dá tempo<br><i>até 19h15.</i>', [
   chk('Inscrição pelo link da bio', 'nome, WhatsApp e segmento'),
   chk('O link da sala chega na hora', 'por e-mail e no WhatsApp'),
   chk('Sem custo', 'é uma apresentação aberta')])),
 slide(4, T, bloco('Traga a sua dúvida', 'As perguntas<br><i>são respondidas ao vivo.</i>', [
   num(1, '"Funciona com a minha planilha?"', ''),
   num(2, '"Quem manda a mensagem para o cliente?"', ''),
   num(3, '"E se o cliente responder à noite?"', '')])),
 slide(5, T, bloco('Quem deve assistir', 'Chame quem<br><i>cuida da agenda.</i>', [
   chk('O dono', 'que decide'),
   chk('Quem atende o cliente', 'que sabe quem sumiu'),
   chk('O sócio', 'que vai querer ver os números')])),
 cta_live('Envie para quem vai assistir com você'),
])

D['Condicoes'] = ('dedikar/2026-12-18-fundadores-condicoes', [
 slide(1, T, '''<div class=k>— Reativa · Clientes Fundadores</div><h1 style="font-size:96px">Vagas de fundador<br><i>abertas.</i></h1>
<p>As condições completas, <b>sem letra miúda.</b></p>''' + '<div class=big><div class=v><span class=g>50</span> vagas</div><div class=l>reais, com contador na página · fecha domingo, 23h59</div></div>', capa=True),
 slide(2, T, '''<div class=k>— O valor</div><h2>Quanto custa<br><i>ser fundador.</i></h2>
<div class=big><div class=v>R$ <span class=g data-count=197 data-at=1.4>197</span></div><div class=l>no 1º mês · depois <b style="color:#fff">R$ 297 por mês</b></div></div>
<p>O preço de fundador vale para quem entrar até domingo, 20/12, às 23h59.</p>'''),
 slide(3, T, bloco('As condições', 'Sem risco<br><i>para começar.</i>', [
   chk('Implantação padrão isenta', 'carteira por planilha + configuração'),
   chk('Paga só quando a conta for liberada', 'nada antes de funcionar'),
   chk('Cancelamento sem multa', 'fica porque funciona')])),
 slide(4, T, bloco('O que está incluído', 'A Reativa<br><i>completa.</i>', [
   num(1, 'Leitura da carteira', 'vencendo, parado ou esquecido'),
   num(2, 'Mensagens preparadas', 'você aprova antes de sair'),
   num(3, 'Conversa no WhatsApp', 'e aviso quando o cliente responde'),
   num(4, 'Painel do que voltou', 'cliente por cliente')])),
 slide(5, T, bloco('Para ficar claro', 'O que é<br><i>da sua empresa.</i>', [
   chk('O WhatsApp', 'é contratado e pago pela sua empresa'),
   chk('Fora do padrão', 'integração especial é orçada à parte'),
   chk('As vagas', 'quando acabarem, a oferta fecha')])),
 cta_vendas('Garanta a sua<br><i>vaga de fundador.</i>', 'Preencha o formulário pelo link da bio. A gente chama você no WhatsApp para a implantação.', 'Envie para o seu sócio'),
])

D['Perguntas'] = ('dedikar/2026-12-19-perguntas-respondidas', [
 slide(1, T, '''<div class=k>— Reativa · perguntas e respostas</div><h1 style="font-size:96px">As perguntas<br><i>sobre a Reativa.</i></h1>
<p>As dúvidas mais comuns de quem quer entrar como fundador, <b>respondidas.</b></p>''', capa=True),
 slide(2, T, bloco('Sistema e dados', 'Preciso trocar<br><i>de sistema?</i>', [
   chk('Não.', 'a carteira entra por planilha'),
   chk('Serve qualquer planilha?', 'nome, contato e a data do último serviço já bastam')])),
 slide(3, T, bloco('As mensagens', 'Quem fala<br><i>com o cliente?</i>', [
   chk('A Reativa prepara', 'cada mensagem, cliente por cliente'),
   chk('Você aprova', 'nada sai sem o seu ok'),
   chk('Sai pelo WhatsApp da sua empresa', 'contratado e pago pela sua empresa')])),
 slide(4, T, bloco('Pagamento', 'Quando eu<br><i>começo a pagar?</i>', [
   chk('Só quando a conta for liberada', 'implantação padrão isenta'),
   chk('R$ 197 no 1º mês', 'depois R$ 297 por mês'),
   chk('E se eu quiser sair?', 'cancelamento sem multa')])),
 slide(5, T, bloco('Segmentos', 'Serve para<br><i>o meu negócio?</i>', [
   chk('Climatização', 'manutenção, higienização e contrato'),
   chk('Oficinas, estética, pousadas, energia solar', 'e todo serviço em que o cliente volta'),
   chk('Ficou em dúvida?', 'mande o seu segmento no direct')])),
 cta_vendas('Ficou alguma<br><i>dúvida?</i>', 'Mande no direct ou preencha pelo link da bio. A gente responde no WhatsApp.', 'Envie para quem perguntou'),
])

D['FechaHoje'] = ('dedikar/2026-12-20-fecha-hoje', [
 slide(1, T, '''<div class=k>— Reativa · Clientes Fundadores</div><h1 style="font-size:104px">Fecha hoje,<br><i>às 23h59.</i></h1>
<div class=big><div class=v><span class=g>23h59</span></div><div class=l>domingo, 20/12 · <b style="color:#fff">últimas horas</b> da condição de fundador</div></div>''', capa=True),
 slide(2, T, bloco('O que muda à meia-noite', 'Hoje ou<br><i>preço de tabela.</i>', [
   chk('Até 23h59: R$ 197 no 1º mês', 'implantação padrão isenta'),
   num('→', 'A partir de segunda: preço de tabela', 'R$ 297 por mês desde o início')])),
 slide(3, T, bloco('Faz sentido para você se', 'Três sinais<br><i>de que é hora.</i>', [
   num(1, 'Você tem clientes antigos parados', 'que já compraram e sumiram'),
   num(2, 'Ninguém cuida do retorno', 'porque a equipe está no operacional'),
   num(3, 'O cliente só volta quando quebra', 'ou quando lembra sozinho')])),
 slide(4, T, bloco('Como garantir', 'Três passos<br><i>até 23h59.</i>', [
   num(1, 'Preencha pelo link da bio', 'leva poucos minutos'),
   num(2, 'A gente chama no WhatsApp', 'para combinar a implantação'),
   num(3, 'Você paga quando a conta for liberada', 'e cancela sem multa se não servir')])),
 slide(5, T, bloco('As vagas', 'Contador<br><i>real.</i>', [
   chk('50 vagas de fundador', 'o número restante está na página'),
   chk('Quando acabar, fecha', 'mesmo antes de 23h59')])),
 cta_vendas('Últimas<br><i>horas.</i>', 'Depois de hoje, a Reativa segue só no preço de tabela.', 'Envie para quem estava esperando'),
])

# ---------------- @ottogurgel.ofc ----------------
O = base_og
def oslide(i, tot, body, **k): return O.slide(i, tot, body, **k)
def frase(txt, sub, foto):
    return O.slide(1, 1, f'''<div class=quote>“</div><h2 style="font-size:82px;line-height:1.12">{txt}</h2><div class=bar></div><p>{sub}</p>''')
def obloco(k, h2, itens): return f'<div class=k>{k}</div><h2>{h2}</h2><div style="display:flex;flex-direction:column;gap:14px">{"".join(itens)}</div>'
OT = 6
D['OG_Fiscaliza'] = ('ottogurgel/2026-12-16-frase-fiscaliza', [
 frase('Quem só aparece para cobrar <i>não lidera.</i><br>Fiscaliza.', 'Liderar é estar perto antes do resultado: <b>combinar, acompanhar e ajudar a destravar.</b>', None)])
D['OG_Dezembro'] = ('ottogurgel/2026-12-19-frase-dezembro', [
 frase('Dezembro não constrói o ano.<br><i>Dezembro mostra</i> quem construiu.', 'O resultado de agora é a soma das <b>semanas comuns</b> de março, de junho, de setembro.', None)])
D['OG_Licao'] = ('ottogurgel/2026-12-20-licao-2026', [
 O.slide(1, 1, '''<div class=k>Domingo · a lição de 2026</div><h2 style="font-size:84px">O que a gente mede,<br>a gente melhora.<br><i>O que só a gente lembra,<br>a gente esquece.</i></h2><div class=bar></div>
<p>Este ano eu aprendi que <b>constância vence intensidade.</b> Qual foi a sua lição de 2026?</p>''')])
D['OG_Contratar'] = ('ottogurgel/2026-12-18-contratar-janeiro', [
 O.slide(1, OT, '''<div class=k>Gestão de pessoas</div><h1>Vai contratar<br><i>para janeiro?</i></h1><div class=bar></div><p>Quem deixa para o dia 2 começa fevereiro <b>com a vaga ainda aberta.</b></p>''', capa=True),
 O.slide(2, OT, obloco('Passo 1', 'Descreva a <i>entrega</i>,<br>não o cargo.', [O.num(1, 'O que a pessoa entrega', 'em 90 dias, com número'), O.num(2, 'O que ela não pode errar', 'o que custa caro se sair errado')])),
 O.slide(3, OT, obloco('Passo 2', 'Abra a vaga<br><i>agora.</i>', [O.num(1, 'Dezembro tem gente olhando', 'quem quer mudar pensa nisso no fim do ano'), O.num(2, 'Entrevista antes do recesso', 'decisão tomada até o Natal')])),
 O.slide(4, OT, obloco('Passo 3', 'Entrevista com<br><i>caso real.</i>', [O.num(1, 'Uma situação do seu dia a dia', 'e pergunte o que ela faria'), O.num(2, 'Ouça o raciocínio', 'mais do que a resposta pronta')])),
 O.slide(5, OT, obloco('Passo 4', 'O primeiro dia<br><i>pronto antes.</i>', [O.chk('Acessos e equipamento', 'liberados antes de ela chegar'), O.chk('Quem recebe', 'uma pessoa responsável pela primeira semana'), O.chk('A agenda da semana', 'escrita e entregue no primeiro dia')])),
 O.slide(6, OT, '''<div class=k>Resumo</div><h2>Contratação boa<br><i>começa em dezembro.</i></h2><div class=bar></div><p>Entrega clara, vaga aberta agora, caso real na entrevista e <b>primeiro dia preparado.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para quem vai contratar ↗</span>'),
])
D['OG_Ferias'] = ('ottogurgel/2026-12-21-ferias-equipe', [
 O.slide(1, OT, '''<div class=k>Gestão</div><h1>Férias da equipe<br><i>sem a empresa parar.</i></h1><div class=bar></div><p>O fim de ano é quando mais gente sai. <b>E quando o cliente mais precisa.</b></p>''', capa=True),
 O.slide(2, OT, obloco('1 · A escala', 'Publicada<br><i>com antecedência.</i>', [O.num(1, 'Todo mundo sabe quem sai e quando', 'num lugar só, visível para o time'), O.num(2, 'Sem duas pessoas-chave fora juntas', 'na mesma função, na mesma semana')])),
 O.slide(3, OT, obloco('2 · A cobertura', 'Cada um tem<br><i>um par.</i>', [O.num(1, 'Quem cobre quem', 'combinado antes, não no dia'), O.num(2, 'Uma conversa de passagem', '30 minutos antes de sair')])),
 O.slide(4, OT, obloco('3 · O que não pode esperar', 'Está <i>escrito.</i>', [O.chk('Passo a passo das tarefas críticas', 'cobrança, pedidos, atendimento'), O.chk('Senhas e acessos no lugar certo', 'sem depender de quem viajou')])),
 O.slide(5, OT, obloco('4 · O cliente', 'Sabe o horário<br><i>de fim de ano.</i>', [O.chk('Mensagem com o horário especial', 'no WhatsApp, no site e no Instagram'), O.chk('Resposta automática fora do horário', 'dizendo quando alguém retorna')])),
 O.slide(6, OT, '''<div class=k>Resumo</div><h2>Férias bem planejadas<br><i>descansam a equipe e o dono.</i></h2><div class=bar></div><p>Escala publicada, pares de cobertura, o crítico escrito e <b>o cliente avisado.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para quem monta a escala ↗</span>'),
])
