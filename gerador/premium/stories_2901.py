"""Stories @dedikar.ia sem preço · 29/12/2026 a 04/01/2027 (decisão do Otto em 24/12). Som: pacote 2027.
Uso: python3 stories_2901.py previa <chave> | python3 stories_2901.py [chave ...]"""
import sys, asyncio, subprocess, shutil, pathlib
sys.path.insert(0, '/home/claude/dedikar-midia/gerador')
from reel_premium import html, frames, R
from stories_1521 import CSS, pill
from reels_1521 import topo, win, row, shot
SFX = '/home/claude/dedikar-midia/sfx2027n/'
PL = 'Agende uma reunião · link na bio'
NB = '<div class=nota data-d=.9>link na bio · dedikaria.com.br</div>'


def lin(n, t, d): return f'<div class=step data-d={d} data-m=left><div class=nn>{n}</div><div><b>{t}</b></div></div>'


GOV = win('central de governança · pedidos de uso', '<span class=am>● 2 AGUARDANDO</span>',
          row('AT', 'Atendimento', 'quer resumir conversas com IA', 'EM ANÁLISE', 'b-am', .6) +
          row('FI', 'Financeiro', 'app gratuito com planilha de cliente', 'BLOQUEADO', 'b-co', 1.2) +
          row('CO', 'Comercial', 'assistente de propostas · conta da empresa', 'APROVADO', 'b-gr', 1.8)) + \
      '<div class=nota data-d=2.2>protótipo · empresa e dados fictícios</div>'

# chave: (pasta, nome do arquivo, topo, cor, cena A, cena B, eventos)
S = {
 '29-10h': ('2026-12-stories-2831', 'Story_2026-12-29_10h_v2', 'DEDIKAR · CONSULTORIA', '56,217,236',
            '<div class=k>[ Dedikar · Consultoria ]</div><div class=h data-d=.1>Você vai repetir os problemas de 2026 <i class=g>em 2027?</i></div>',
            '<div class="k gr">[ Hoje, 11h30 · no feed ]</div><div class=h data-d=.1>45 minutos para saber <i class=g>por onde começar.</i></div>' + pill('Veja no perfil · dedikaria.com.br', .7)),
 '31-10h': ('2026-12-stories-2831', 'Story_2026-12-31_10h_v2', 'COMECE 2027', '61,220,151',
            '<div class=k>[ Último dia de 2026 ]</div><div class=h data-d=.1>Comece 2027 com <i class=g>uma conversa marcada.</i></div>',
            '<div class="k gr">[ Agende uma reunião ]</div><div class=h data-d=.1>Sem custo. <i class=g>45 minutos.</i></div><div class="h md" style="margin-top:30px;color:#aab2c5" data-d=.5>Conheça o que a Dedikar faz pela sua empresa.</div>' + pill(PL, .9)),
 '01-12h': ('2027-01-stories-0104', 'Story_2027-01-01_12h', 'BEM-VINDO, 2027', '56,217,236',
            '<div class=k>[ Bem-vindo, 2027 ]</div><div class=h data-d=.1>Ano novo. <i class=g>Mesma planilha?</i></div><div style="margin-top:50px">' + shot('portal-inicio', 'portal de gestão · tela real', .6) + '</div>',
            '<div class="k gr">[ Hoje, 18h30 · no feed ]</div><div class=h data-d=.1>3 tarefas que o sistema <i class=g>tira da sua mão.</i></div>' + pill('Veja no perfil · dedikaria.com.br', .7)),
 '02-12h': ('2027-01-stories-0104', 'Story_2027-01-02_12h', 'ENQUETE', '255,181,71',
            '<div class="k am">[ Responda ]</div><div class=h data-d=.1>Qual número você olha primeiro <i class=g>em janeiro?</i></div>' +
            lin('1', 'Caixa', .6) + lin('2', 'Vendas', 1.0) + lin('3', 'Clientes que não pagaram', 1.4),
            '<div class="k gr">[ Manda no direct ]</div><div class=h data-d=.1>Só o número: <i class=g>1, 2 ou 3.</i></div><div class="h md" style="margin-top:30px;color:#aab2c5" data-d=.5>O resultado sai nos stories.</div>' + NB),
 '03-12h': ('2027-01-stories-0104', 'Story_2027-01-03_12h', 'BASTIDOR', '178,154,255',
            '<div class=k>[ Bastidor ]</div><div class="h md" data-d=.1>Por dentro da <i class=g>Central de Governança.</i></div><div style="margin-top:44px">' + GOV + '</div>',
            '<div class="k gr">[ No feed ]</div><div class=h data-d=.1>O núcleo de IA <i class=g>da sua empresa.</i></div>' + pill('Veja no perfil · dedikaria.com.br', .7)),
 '04-12h': ('2027-01-stories-0104', 'Story_2027-01-04_12h', 'AGENDE UMA REUNIÃO', '61,220,151',
            '<div class=k>[ Comece pela conversa ]</div><div class=h data-d=.1>O que mais trava <i class=g>a sua empresa hoje?</i></div>',
            '<div class="k gr">[ Agende uma reunião ]</div><div class=h data-d=.1>Sem custo. <i class=g>45 minutos.</i></div><div class="h md" style="margin-top:30px;color:#aab2c5" data-d=.5>Você conta. A gente mostra por onde começar.</div>' + pill(PL, .9)),
}
EV = {'29-10h': [('entrada_glitch', 0, .4), ('meio_scanner', 4.8, .3), ('fecho_sucesso', 5.6, .4)],
      '31-10h': [('entrada_reveal', 0, .4), ('meio_swish', 4.8, .3), ('chime_cta', 5.7, .45)],
      '01-12h': [('entrada_boom', 0, .4), ('meio_camera', .6, .3), ('meio_swish', 4.8, .3)],
      '02-12h': [('entrada_tambor', 0, .4), ('pop_card', .6, .3), ('pop_card', 1.0, .3), ('pop_card', 1.4, .3), ('fecho_mensagem', 5.0, .4)],
      '03-12h': [('entrada_glitch', 0, .4), ('pop_card', .6, .3), ('pop_card', 1.2, .3), ('pop_card', 1.8, .3), ('meio_swish', 4.8, .3)],
      '04-12h': [('entrada_reveal', 0, .4), ('meio_bolha', 4.8, .3), ('chime_cta', 5.7, .45)]}
M = pathlib.Path('/home/claude/dedikar-midia/dedikar')


def job(k, dur=9.5, previa=False):
    pasta, nome, tp, cor, A, B = S[k]; ev = EV[k]
    hh = html([dict(t=0, html=A), dict(t=4.8, tr='flip', html=B)], [], dur, CSS, '', topo(tp, cor))
    fr = R / f'_frx_{nome}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(hh, dur, fr, [3.8, 8.8])); return [str(x) for x in sorted(fr.glob('*.jpg'))]
    asyncio.run(frames(hh, dur, fr))
    out = M / pasta; out.mkdir(parents=True, exist_ok=True); v = str(fr / '_v.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], check=True)
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v]
    for nm, _, _ in ev: a += ['-i', SFX + nm + '.mp3']
    f = [f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j, (nm, t, vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final = str(out / f'{nome}.mp4')
    a += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', final]
    subprocess.run(a, check=True); shutil.rmtree(fr); return final


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'previa':
        for k in sys.argv[2:]: print(job(k, previa=True))
    else:
        for k in (sys.argv[1:] or S): print(job(k), flush=True)
