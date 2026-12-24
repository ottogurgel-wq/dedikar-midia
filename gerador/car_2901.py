"""Carrosséis e posts sem preço · 29/12/2026 a 04/01/2027 (decisão do Otto em 24/12).
Uso: python3 car_2901.py [Nome ...]   (som: pacote 2027)"""
import json, pathlib, subprocess, sys
from base import slide, num, chk
from semana import T, bloco
from semana2_telas import tela
from anim import render_anim
import sfx2
sfx2.N = '/home/claude/sfx2027_norm/'
from sfx2 import KITS, plano_slide, mix
from cta2027 import cta_car
import base_og as O
import car_2227, car_2831

D = {}
# ---------- 29/12 · substitui o Diag197 (linha 442) ----------
D['Reuniao2027'] = ('dedikar/2026-12-29-reuniao-2027', [
 slide(1, T, '''<div class=k>— Dedikar · Consultoria</div><h1 style="font-size:96px">45 minutos para saber<br><i>por onde começar 2027.</i></h1>
<p>Ou você vai repetir em 2027 <b>os mesmos problemas de 2026?</b></p>''', capa=True),
 slide(2, T, bloco('Traga o que trava', 'O que tira o seu sono<br><i>na empresa?</i>', [
   num(1, 'O caixa que aperta todo mês', 'e você só descobre no fim'),
   num(2, 'A equipe que depende de você', 'para decidir qualquer coisa'),
   num(3, 'A IA que cada um usa do seu jeito', 'sem regra e sem ninguém saber')])),
 slide(3, T, bloco('Na reunião', 'O que acontece<br><i>em 45 minutos.</i>', [
   num(1, 'Você conta onde a empresa trava', 'a rotina real, sem enfeite'),
   num(2, 'A gente mostra o que já entregou', 'sistemas reais, rodando em empresas de Pernambuco'),
   num(3, 'Você sai com o primeiro passo', 'o que atacar primeiro em janeiro')])),
 slide(4, T, bloco('Para quem é', 'Faz sentido<br><i>se você…</i>', [
   chk('Trabalha muito e sobra pouco', 'e não sabe exatamente onde vaza'),
   chk('Quer usar IA com critério', 'e não por moda'),
   chk('Vai planejar 2027 agora', 'e quer prioridade clara')])),
 slide(5, T, bloco('Sem compromisso', 'Você decide<br><i>o próximo passo.</i>', [
   chk('Sem custo e sem obrigação', 'a reunião é para você conhecer'),
   chk('Se fizer sentido', 'a gente monta a proposta junto com você')])),
 cta_car('Comece 2027<br><i>com o primeiro passo claro.</i>', 'Agende uma reunião e entenda como a Dedikar pode ajudar a sua empresa.', 'Envie para o seu sócio'),
])

# ---------- 27/12 e 30/12 · só o último slide muda ----------
p, S = car_2227.D['Retro2026']
D['Retro2026'] = (p, S[:5] + [cta_car('Em 2027, o próximo<br><i>pode ser o seu.</i>', 'Obrigado a cada empresa que confiou na Dedikar em 2026. Agende uma reunião e conheça o que a gente faz.', 'Obrigado, 2026')])
p, S = car_2831.D['Comercial4']
D['Comercial4'] = (p, S[:5] + [cta_car('Você sabe esses<br><i>quatro números hoje?</i>', 'Agende uma reunião: a gente mostra como acompanhar os quatro sem montar planilha.', 'Envie para quem vende')])

# ---------- 02/01 · A planilha de 2026 não serve para 2027 ----------
D['Planilha2027'] = ('dedikar/2027-01-02-planilha-2027', [
 slide(1, T, '''<div class=k>— Dedikar Gestão</div><h1 style="font-size:96px">A planilha de 2026<br><i>não serve para 2027.</i></h1>
<p>Ela funcionou até aqui. <b>Agora ela é o motivo de você não saber o número na hora.</b></p>''', capa=True),
 slide(2, T, bloco('O custo escondido', 'Quem paga a conta<br><i>da planilha?</i>', [
   num(1, 'Você', 'espera o fechamento para saber se deu lucro'),
   num(2, 'O financeiro', 'digita o mesmo dado duas, três vezes'),
   num(3, 'A decisão', 'chega quando o problema já aconteceu')])),
 slide(3, T, tela('Leve para o sistema · 1', 'Contas a pagar<br><i>e a receber.</i>', 'portal-financeiro', 'portal de gestão · financeiro', 'Cada conta com data, categoria e responsável. Tela real, valores ocultos.')),
 slide(4, T, tela('Leve para o sistema · 2', 'O custo<br><i>da operação.</i>', 'portal-frota-mes', 'portal de gestão · operação mês a mês', 'O que cada mês custou, por tipo de gasto. Tela real, dados protegidos.')),
 slide(5, T, bloco('Deixe para trás', 'Isso não vai<br><i>para 2027.</i>', [
   chk('A aba duplicada', '"controle_final_v3_agora_vai"'),
   chk('A fórmula que só uma pessoa entende', 'e que quebra quando ela sai de férias'),
   chk('O fechamento que leva uma semana', 'para mostrar o mês que já passou')])),
 cta_car('Janeiro é o mês<br><i>de virar a chave.</i>', 'Agende uma reunião e veja o que a Dedikar já colocou em sistema para outras empresas.', 'Envie para o financeiro'),
])

# ---------- 03/01 · Intelligence: o núcleo de IA da sua empresa ----------
def lin(nome, st, cor, d):
    return (f'<div style="display:flex;align-items:center;gap:20px;padding:20px 24px;border-top:1px solid rgba(255,255,255,.07)">'
            f'<b style="font:600 32px DM Sans;flex:1">{nome}</b><span style="font:700 20px JetBrains Mono;letter-spacing:2px;padding:9px 14px;border-radius:10px;'
            f'border:1px solid {cor};color:{cor}">{st}</span></div>')
CENTRAL = ('<div style="border:2px solid rgba(178,154,255,.5);border-radius:22px;overflow:hidden;background:#0d0f16;box-shadow:0 0 70px rgba(178,154,255,.2)">'
           '<div style="height:38px;background:#141722;display:flex;align-items:center;padding:0 18px;font:500 18px JetBrains Mono;color:#9a9ca8;letter-spacing:1px">'
           '● ● ●&nbsp;&nbsp;central de governança · inventário de IA</div>'
           + lin('Assistente de texto · comercial', 'APROVADA', '#3ddc97', 0) + lin('Resumo de conversas · atendimento', 'EM ANÁLISE', '#ffb547', 0)
           + lin('App gratuito com dado de cliente', 'BLOQUEADO', '#ff7a6b', 0) + lin('Agente de cobrança', 'COM APROVAÇÃO HUMANA', '#38d9ec', 0) + '</div>'
           '<p style="font-size:26px;color:#9a9ca8;margin-top:4px">Protótipo da Central de Governança · empresa e dados fictícios.</p>')
D['Intelligence'] = ('dedikar/2027-01-03-nucleo-ia', [
 slide(1, T, '''<div class=k>— Dedikar Intelligence · Governança de IA</div><h1 style="font-size:94px">A sua empresa precisa<br><i>de um núcleo de IA.</i></h1>
<p>Não é um departamento caro. <b>É alguém responsável, com regras claras.</b></p>''', capa=True),
 slide(2, T, bloco('O que um núcleo faz', 'Quatro funções<br><i>que alguém precisa ter.</i>', [
   num(1, 'Decidir quais ferramentas entram', 'e com qual conta'),
   num(2, 'Definir o que nunca vai para a IA', 'dado de cliente, contrato, senha'),
   num(3, 'Acompanhar o uso e o custo', 'quem usa, para quê e quanto custa'),
   num(4, 'Responder quando algo dá errado', 'com registro do que foi feito')])),
 slide(3, T, bloco('Com quem fica', 'Empresa pequena não precisa<br><i>contratar cinco pessoas.</i>', [
   chk('Um responsável interno', 'que conhece o negócio e decide'),
   chk('Um núcleo externo', 'que traz as regras, as ferramentas e o acompanhamento')])),
 slide(4, T, '<div class=k>— Por dentro</div><h2>Cada IA da empresa<br><i>com dono e situação.</i></h2>' + CENTRAL),
 slide(5, T, bloco('O que muda', 'IA deixa de ser risco<br><i>e vira vantagem.</i>', [
   chk('Você sabe quem usa e para quê', 'sem depender de perguntar'),
   chk('O cliente confia no seu cuidado', 'com o dado dele'),
   chk('A equipe usa sem medo', 'porque a regra é clara')])),
 cta_car('IA com dono<br><i>e com regra.</i>', 'Agende uma reunião e conheça a Dedikar Intelligence, o núcleo de IA terceirizado da sua empresa.', 'Envie para o seu sócio', k='Agende uma reunião · Dedikar Intelligence'),
])

# ---------- 04/01 · Alerta: o funcionário saiu ----------
D['AlertaSaiu'] = ('dedikar/2027-01-04-alerta-funcionario-saiu', [
 slide(1, T, '''<div class=k style="color:#ffb547">— ⚠ Alerta ao empresário</div><h1 style="font-size:90px">Seu funcionário saiu.<br><i>As conversas dele com a IA ficaram com quem?</i></h1>''', capa=True),
 slide(2, T, bloco('O que pode estar lá', 'Na conta pessoal dele,<br><i>talvez esteja:</i>', [
   num(1, 'A lista de clientes', 'com nome e telefone'),
   num(2, 'A proposta com preço e margem', 'que ele pediu para a IA melhorar'),
   num(3, 'O contrato', 'que ele colou para revisar')])),
 slide(3, T, bloco('O problema', 'E você não tem<br><i>como pedir de volta.</i>', [
   num('✕', 'A conta é dele', 'não da empresa'),
   num('✕', 'Não existe registro', 'do que foi enviado, nem quando'),
   num('✕', 'Ele pode levar para o concorrente', 'sem você nunca saber')])),
 slide(4, T, '''<div class=k style="color:#ff7a6b">— A pergunta que ninguém faz</div><h2>Se esse dado vazar,<br><i>a pergunta vai para você.</i></h2>
<p>O dado do cliente é responsabilidade da empresa, <b>não do funcionário que já foi embora.</b></p>'''),
 slide(5, T, bloco('Empresa com governança de IA', 'Na saída,<br><i>nada vai junto.</i>', [
   chk('Usa conta da empresa', 'nunca a pessoal'),
   chk('Sabe quais dados nunca entram na IA', 'e a equipe também sabe'),
   chk('Fecha os acessos no dia da saída', 'como faz com o e-mail')])),
 cta_car('Governança de IA<br><i>antes do problema.</i>', 'Agende uma reunião e entenda como a Dedikar Intelligence organiza isso na sua empresa.', 'Envie para o RH', k='Agende uma reunião · Dedikar Intelligence'),
])

# ---------------- @ottogurgel.ofc ----------------
frase, obloco, OT = car_2831.frase, car_2831.obloco, 6
D['OG_Frase0101'] = ('ottogurgel/2027-01-01-frase-plano', [
 frase('Resolução de ano novo não é plano. <i>Plano tem dono e data.</i>', 'Escreva hoje: <b>o quê, quem e até quando.</b>')])
D['OG_Domingo03'] = ('ottogurgel/2027-01-03-domingo-rotina', [
 O.slide(1, 1, '''<div class=k>Domingo · começo de ano</div><h2 style="font-size:84px">Comece pequeno:<br><i>uma rotina nova por mês.</i></h2><div class=bar></div>
<p>Doze mudanças de uma vez não duram até fevereiro. <b>Uma por mês, bem feita, muda o ano inteiro.</b></p>''')])
D['OG_Delegar'] = ('ottogurgel/2027-01-04-delegar-2027', [
 O.slide(1, OT, '''<div class=k>Liderança</div><h1>Delegar em 2027:<br><i>o que só o dono pode decidir.</i></h1><div class=bar></div><p>Se tudo passa por você, <b>a empresa anda no seu ritmo.</b></p>''', capa=True),
 O.slide(2, OT, obloco('Fica com você', 'Só o dono<br><i>decide.</i>', [O.num(1, 'Para onde a empresa vai', 'a direção do ano'), O.num(2, 'Quem entra e quem sai', 'nas posições-chave'), O.num(3, 'Onde vai o dinheiro grande', 'investimento e dívida')])),
 O.slide(3, OT, obloco('Pode sair da sua mão', 'O dia a dia<br><i>tem dono também.</i>', [O.chk('Orçamento comum', 'com faixa de preço combinada'), O.chk('Atendimento', 'com roteiro e exemplos'), O.chk('Compra pequena', 'com limite de valor')])),
 O.slide(4, OT, obloco('Como delegar sem largar', 'Três<br><i>combinados.</i>', [O.num(1, 'Combine o resultado', 'não só a tarefa'), O.num(2, 'Dê o limite', 'até onde a pessoa decide sozinha'), O.num(3, 'Acompanhe por número', 'não por presença')])),
 O.slide(5, OT, '''<div class=k>O erro mais comum</div><h2>Delegar a tarefa<br><i>e continuar decidindo tudo.</i></h2><div class=bar></div><p>Se a pessoa precisa te perguntar a cada passo, <b>você não delegou. Só terceirizou o trabalho braçal.</b></p>'''),
 O.slide(6, OT, '''<div class=k>Resumo</div><h2>Dono decide a direção.<br><i>O time decide o caminho.</i></h2><div class=bar></div><p>Combine o resultado, dê o limite e <b>acompanhe por número.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para quem centraliza tudo ↗</span>'),
])

# nome, kit, variação, trilha 2027, slides a renderizar (None = todos)
PLANO = [('Reuniao2027', 'tech', 2, 'pulse', None), ('Retro2026', 'cinema', 0, 'ambient', [6]), ('Comercial4', 'ritmo', 1, 'glitch', [6]),
         ('Planilha2027', 'cinema', 1, 'glitch', None), ('Intelligence', 'leve', 0, 'ambient', None), ('AlertaSaiu', 'tech', 1, 'pulse', None),
         ('OG_Frase0101', 'ritmo', 0, 'ambient', None), ('OG_Domingo03', 'leve', 2, 'ambient', None), ('OG_Delegar', 'classico', 1, 'pulse', None)]
G = pathlib.Path(__file__).parent; OUT = pathlib.Path('/home/claude/work/out')
TR = '/home/claude/dedikar-midia/trilhas/2027/loop_'
if __name__ == '__main__':
    so = sys.argv[1:]
    for n, kit, var, trilha, only in PLANO:
        if so and n not in so: continue
        pasta, S = D[n]; anim = OUT/'anim'/pasta; render_anim(n, S, anim, only=only)
        K = KITS[kit]; tot = len(S); out = G.parent/pasta; out.mkdir(parents=True, exist_ok=True)
        # Retro2026 recebe o som 2027 em todos os slides (sai depois do Natal)
        refaz = range(1, tot+1) if (only is None or n == 'Retro2026') else only
        for i in refaz:
            cut = f'/home/claude/work/_tr_{n}_{i}.wav'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str((i-1)*9 % 70), '-i', TR+trilha+'.mp3', '-t', '9', '-af', 'afade=t=in:st=0:d=0.6,afade=t=out:st=8.2:d=0.8', cut], check=True)
            ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
            mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, tot, K, var, None), dur=9.0, voz=cut, voz_vol=0.35)
        print('ok', n, flush=True)
