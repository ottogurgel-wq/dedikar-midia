"""@ottogurgel.ofc · 05 a 08/01/2027 · 2 frases e 1 carrossel. Uso: python3 car_og_0508.py [previa]"""
import json, pathlib, subprocess, sys
import car_2901 as C
from car_2831 import frase, obloco
import base_og as O
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
T = 6
D = {
 'OG_Frase0501': ('ottogurgel/2027-01-05-frase-imprevisto', [frase('Problema que aparece toda semana não é imprevisto. <i>É processo faltando.</i>', 'Qual foi o de hoje? <b>Anote. Se ele voltar, você já sabe o que consertar.</b>')], 'ritmo', 1, 'glitch'),
 'OG_Ocupado': ('ottogurgel/2027-01-06-ocupado-produtivo', [
  O.slide(1, T, '''<div class=k>Gestão comercial</div><h1>Vendedor ocupado<br><i>não é vendedor produtivo.</i></h1><div class=bar></div><p>Os dois terminam o dia cansados. <b>Só um termina com venda encaminhada.</b></p>''', capa=True),
  O.slide(2, T, obloco('O ocupado', 'Trabalha muito.<br><i>Avança pouco.</i>', [O.num('✕', 'Responde tudo na hora', 'e não procura ninguém'), O.num('✕', 'Manda orçamento e espera', 'sem data para voltar'), O.num('✕', 'Começa o dia pela caixa de entrada', 'o cliente dos outros decide a agenda dele')])),
  O.slide(3, T, obloco('O produtivo', 'Escolhe onde<br><i>gastar a energia.</i>', [O.chk('Começa por quem está perto de fechar', 'antes de abrir as mensagens'), O.chk('Todo orçamento tem data de retorno', 'combinada com o cliente'), O.chk('Separa horário para prospectar', 'mesmo em dia cheio')])),
  O.slide(4, T, obloco('Como descobrir', 'Três perguntas<br><i>no fim do dia.</i>', [O.num(1, 'Quem você procurou hoje?', 'e não só quem procurou você'), O.num(2, 'O que avançou de etapa?', 'proposta, visita ou fechamento'), O.num(3, 'Qual é o próximo passo de cada um?', 'com dia marcado')])),
  O.slide(5, T, '''<div class=k>O erro do gestor</div><h2>Elogiar a correria<br><i>e não olhar o avanço.</i></h2><div class=bar></div><p>O time repete o que você valoriza. <b>Se você elogia o cansaço, vai receber cansaço.</b></p>'''),
  O.slide(6, T, '''<div class=k>Para amanhã cedo</div><h2>Antes de abrir o WhatsApp,<br><i>escolha três clientes.</i></h2><div class=bar></div><p>Os três mais perto de fechar. <b>Fale com eles primeiro.</b></p>''', foot='<span>@ottogurgel.ofc</span><span>Envie para o seu time ↗</span>')], 'tech', 2, 'pulse'),
 'OG_Frase0801': ('ottogurgel/2027-01-08-frase-elogio', [frase('Elogio atrasado perde o valor. <i>Correção atrasada vira bronca.</i>', 'As duas têm prazo: <b>o mesmo dia.</b>')], 'leve', 1, 'ambient')}
G = pathlib.Path(__file__).parent; OUT = C.OUT
if __name__ == '__main__':
    for n, (pasta, S, kit, var, tr) in D.items():
        if 'previa' in sys.argv: O.render(n, S, '/home/claude/work/food/og'); continue
        anim = OUT/'anim'/pasta; render_anim(n, S, anim); out = G.parent/pasta; out.mkdir(parents=True, exist_ok=True)
        for i in range(1, len(S)+1):
            cut = f'/home/claude/work/_tr_{n}_{i}.wav'
            subprocess.run(['ffmpeg','-v','error','-y','-ss',str((i-1)*9 % 70),'-i',C.TR+tr+'.mp3','-t','9','-af','afade=t=in:st=0:d=0.6,afade=t=out:st=8.2:d=0.8',cut], check=True)
            ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
            mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, len(S), KITS[kit], var, None), dur=9.0, voz=cut, voz_vol=0.35)
        print('ok', n, flush=True)
