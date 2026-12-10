"""Stories extras 11–17/12 (8h, 10h, 15h e 21h): reta final da inscrição do Reativa ao vivo. Pedido do Otto em 10/12 (16h20)."""
import sys, asyncio, subprocess, shutil
from concurrent.futures import ProcessPoolExecutor
from reel_premium import html, frames, R, SFX
from stories_1521 import CSS, pill
from reels_1521 import win, row, topo

FALTAM = {11: 6, 12: 5, 13: 4, 14: 3, 15: 2, 16: 1, 17: 0}
def faltam(d): n = FALTAM[d]; return 'É HOJE' if n == 0 else ('É AMANHÃ' if n == 1 else f'FALTAM {n} DIAS')
QUANDO = lambda d: 'Hoje, 19h30' if d == 17 else ('Amanhã, 19h30' if d == 16 else 'Quinta, 17/12, 19h30')
PERG = {11: 'Quantos clientes compraram uma vez e <i class=g>nunca mais voltaram?</i>',
        12: 'Quem lembra o cliente da manutenção <i class=g>na sua empresa?</i>',
        13: 'O seu cliente volta sozinho ou <i class=g>só quando quebra?</i>',
        14: 'Há quanto tempo você não fala com a <i class=g>carteira antiga?</i>',
        15: 'Você sabe quem está com a revisão <i class=g>vencida hoje?</i>',
        16: 'E se o sistema <i class=g>lembrasse por você?</i>',
        17: 'Pronto para chamar os clientes <i class=g>de volta?</i>'}
SEG = {11: ('Climatização', 'manutenção semestral', [('Split 12k · residencial', 'última visita em março', 'VENCIDA', 'b-co'), ('Clínica · 4 aparelhos', 'higienização', 'VENCE EM 6 DIAS', 'b-am'), ('Escritório · cassete', 'orçamento de troca', 'PARADO', 'b-li')]),
       12: ('Oficina', 'revisão por km e data', [('Hatch 2019', 'revisão dos 50 mil', 'ATRASADA', 'b-co'), ('SUV 2021', 'troca de óleo', 'VENCE ESTA SEMANA', 'b-am'), ('Picape 2018', 'orçamento de freio', 'PARADO', 'b-li')]),
       13: ('Estética', 'pacotes e retornos', [('Pacote de 8 sessões', 'parou na sessão 5', 'SEM RETORNO', 'b-co'), ('Limpeza de pele', 'última há 4 meses', 'RETORNO', 'b-am'), ('Avaliação feita', 'não fechou', 'PARADO', 'b-li')]),
       14: ('Pousadas', 'hóspedes que já vieram', [('Casal · julho', 'aniversário de casamento', 'DATA CHEGANDO', 'b-am'), ('Família · janeiro', 'férias escolares', 'VOLTAR EM JAN', 'b-gr'), ('Grupo · feriado', 'pediu orçamento', 'PARADO', 'b-li')]),
       15: ('Energia solar', 'manutenção das placas', [('Residência · 12 placas', 'limpeza anual', 'VENCIDA', 'b-co'), ('Comércio · 40 placas', 'inspeção', 'VENCE EM 15 DIAS', 'b-am'), ('Indicação recebida', 'orçamento enviado', 'PARADO', 'b-li')]),
       16: ('Climatização', 'PMOC e contratos', [('Clínica · PMOC', 'plano de manutenção', 'VENCE EM 12 DIAS', 'b-am'), ('Loja · contrato anual', 'renovação', 'VENCEU', 'b-co'), ('Restaurante · 3 splits', 'higienização', 'VENCIDA', 'b-co')])}

def st_8h(d):
    A = f"""<div style="text-align:center"><div class="k am">[ Bom dia ]</div><div class=big2 style="font-size:{150 if FALTAM[d] > 1 else 190}px" data-d=.1 data-m=pop>{faltam(d)}</div>
<div class=h style="margin-top:30px" data-d=.4>Reativa <i class=g>ao vivo.</i></div><div class=sub data-d=.7>{QUANDO(d)} · Google Meet · sem custo</div></div>"""
    B = """<div class=k>[ Inscrição ]</div><div class=h data-d=.1>Garanta o seu <i class=g>lugar.</i></div>
<div class=sub data-d=.4>O link da sala chega no seu e-mail e no WhatsApp.</div>""" + pill('Inscreva-se · link na bio →', .9)
    return [dict(t=0, html=A), dict(t=4.6, tr='zoom', html=B)], [('entrada_boom', 0, .45), ('contador', .3, .3), ('entrada_reveal', 4.6, .35), ('chime_cta', 5.6, .45)]
def st_10h(d):
    A = f"""<div class=k>[ Pergunta do dia ]</div><div class=h data-d=.1>{PERG[d]}</div>"""
    B = f"""<div class="k gr">[ {QUANDO(d)} ]</div><div class=h data-d=.1>A gente mostra <i class=g>como resolver.</i></div>
<div class=sub data-d=.4>Ao vivo, com a Reativa funcionando.</div>""" + pill('Inscreva-se · link na bio →', .9)
    return [dict(t=0, html=A), dict(t=4.4, tr='push', html=B)], [('entrada_glitch', 0, .45), ('meio_swish', 4.4, .35), ('fecho_mensagem', 5.4, .4)]
def st_15h(d):
    if d == 17:
        A = """<div style="text-align:center"><div class="k co">[ Hoje ]</div><div class=big2 style="font-size:190px" data-d=.1 data-m=pop>FALTAM</div>
<div class=clk style="font-size:220px" data-d=.4 data-m=pop>4H30</div><div class="h md" data-d=.8>para a Reativa <i class=g>ao vivo.</i></div></div>"""
    else:
        s, sub, rs = SEG[d]
        A = f"""<div class=k>[ {s} · {sub} ]</div><div class="h md" data-d=.1>O que a Reativa <i class=g>encontra.</i></div><div style="margin-top:44px">""" + \
            win('reativa · carteira', '<span class=ok>● LENDO</span>', ''.join(row(f'0{i+1}', a, b, c, e, 0.8 + i * .6) for i, (a, b, c, e) in enumerate(rs)), d=.4) + \
            '<div class=nota data-d=2.4>simulação · dados fictícios</div></div>'
    B = f"""<div class=k>[ {QUANDO(d)} ]</div><div class=h data-d=.1>Veja <i class=g>funcionando.</i></div>""" + pill('Inscreva-se · link na bio →', .7)
    return [dict(t=0, html=A), dict(t=5.0, tr='iris', html=B)], [('entrada_tambor', 0, .45), ('meio_scanner', .8, .3), ('meio_tecla', 1.4, .3), ('meio_tecla', 2.0, .3), ('entrada_reveal', 5.0, .35), ('chime_cta', 5.8, .45)]
def st_21h(d):
    if d == 17:
        A = """<div class="k gr">[ Reativa · Clientes Fundadores ]</div><div class=h data-d=.1>Vagas de fundador <i class=g>abertas.</i></div>
<div class="gb" data-bg="#0d1018" style="border-radius:34px;margin-top:40px" data-d=.5><div class=of style="padding:34px 40px">
<div class=li2 data-d=.8 data-m=left><u>✓</u>R$ 197 no 1º mês, depois R$ 297/mês</div>
<div class=li2 data-d=1.3 data-m=left><u>✓</u>Implantação padrão isenta</div>
<div class=li2 data-d=1.8 data-m=left><u>✓</u>Cancelamento sem multa</div></div></div>"""
        B = """<div class=k>[ 50 vagas reais ]</div><div class=h data-d=.1>Fecha domingo, <i class=g>23h59.</i></div>""" + pill('Garanta a sua · link na bio →', .7)
    else:
        A = f"""<div class=k>[ Lembrete ]</div><div class=h data-d=.1>Já garantiu o <i class=g>seu lugar?</i></div>
<div class=step data-d=.6 data-m=left><div class=nn>01</div><div><b>Online</b><small>pelo Google Meet, do computador ou do celular</small></div></div>
<div class=step data-d=1.0 data-m=left><div class=nn>02</div><div><b>Uma hora</b><small>{QUANDO(d)}</small></div></div>
<div class=step data-d=1.4 data-m=left><div class=nn>03</div><div><b>Sem custo</b><small>e no final, as condições de fundador</small></div></div>"""
        B = """<div class="k gr">[ Inscrição ]</div><div class=h data-d=.1>Envie para quem <i class=g>precisa ver.</i></div>""" + pill('Inscreva-se · link na bio →', .7)
    return [dict(t=0, html=A), dict(t=4.8, tr='flip', html=B)], [('entrada_reveal', 0, .4), ('meio_bolha', .7, .3), ('meio_bolha', 1.2, .3), ('meio_swish', 4.8, .3), ('fecho_sucesso', 5.6, .4)]

HORAS = {'08h': (st_8h, 'REATIVA AO VIVO · 17/12'), '10h': (st_10h, 'PERGUNTA DO DIA'), '15h': (st_15h, 'BASTIDOR · REATIVA'), '21h': (st_21h, 'REATIVA AO VIVO · 17/12')}
def job(d, h, dur=9.5, previa=False):
    fn, tp = HORAS[h]; cenas, ev = fn(d)
    if d == 17 and h == '21h': tp = 'VAGAS DE FUNDADOR ABERTAS'
    hh = html(cenas, [], dur, CSS, '', topo(tp, '61,220,151' if 'VAGAS' in tp else '255,93,93'))
    nome = f'Extra_2026-12-{d}_{h}'
    fr = R / f'_frx_{nome}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(hh, dur, fr, [3.8, 8.8])); return [str(x) for x in sorted(fr.glob('*.jpg'))]
    asyncio.run(frames(hh, dur, fr))
    out = R.parent.parent / 'dedikar' / '2026-12-stories-reta-final'; out.mkdir(parents=True, exist_ok=True)
    v = str(fr / '_v.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], check=True)
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v]
    for nm, _, _ in ev: a += ['-i', SFX + nm + '.mp3']
    f = [f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j, (nm, t, vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final = str(out / f'Story_{nome}.mp4')
    a += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', final]
    subprocess.run(a, check=True); shutil.rmtree(fr); return final
TODOS = [(d, h) for d in range(11, 18) for h in HORAS]
if __name__ == '__main__':
    if sys.argv[1] == 'previa':
        for d, h in [(11, '08h'), (11, '10h'), (12, '15h'), (17, '15h'), (13, '21h'), (17, '21h')]: print(job(d, h, previa=True))
    else:
        k = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        for i, (d, h) in enumerate(TODOS):
            if i % 2 == k: print(job(d, h), flush=True)
