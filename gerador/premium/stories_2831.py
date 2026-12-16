"""Stories @dedikar.ia 17–20/12 (10h e 16h): provocação + chamada para o post do dia. Sem Reativa.
Uso: python3 stories_1720.py previa | python3 stories_1720.py <k>"""
import sys, asyncio, subprocess, shutil
from reel_premium import html, frames, R, SFX
from stories_1521 import CSS, pill
from reels_1521 import topo

S = {
 (28, '10h'): ('ALERTA AO EMPRESÁRIO', 'Qual IA a sua empresa <i class=g>usa sem você saber?</i>', 'Hoje, 11h30', 'A IA <i class=g>invisível.</i>'),
 (28, '16h'): ('DEDIKAR EDUCAÇÃO', 'A família pesquisa a escola <i class=g>antes de visitar.</i>', 'Hoje, 17h', 'O que ela <i class=g>encontra?</i>'),
 (29, '10h'): ('DIAGNÓSTICO · 45 MIN', 'Por onde começar <i class=g>2027?</i>', 'Hoje, 11h30', 'R$ 197 <i class=g>até 31/12.</i>'),
 (29, '16h'): ('HUB DE SOLUÇÕES', 'Seis soluções. <i class=g>Um parceiro.</i>', 'Hoje, 18h30', 'Qual é <i class=g>a sua?</i>'),
 (30, '10h'): ('DEDIKAR COMERCIAL', 'Você sabe o seu <i class=g>tempo de resposta?</i>', 'Hoje, 11h30', 'A meta de 2027 <i class=g>em 4 números.</i>'),
 (30, '16h'): ('DEDIKAR GESTÃO', 'E se a empresa inteira <i class=g>coubesse numa tela?</i>', 'Hoje, 18h30', 'Um portal <i class=g>que já roda.</i>'),
 (31, '10h'): ('DIAGNÓSTICO · ÚLTIMO DIA', 'Hoje é o último dia <i class=g>do preço de R$ 197.</i>', 'Hoje, até 23h59', 'A partir de amanhã, <i class=g>R$ 597.</i>'),
 (31, '16h'): ('FELIZ 2027', 'Obrigado por <i class=g>2026.</i>', 'Hoje', 'Feliz 2027, <i class=g>da equipe Dedikar.</i>'),
}

def cenas(d, h):
    tp, perg, quando, gancho = S[(d, h)]
    A = f'<div class=k>[ {tp.title() if tp.isupper() and len(tp) < 0 else tp} ]</div><div class=h data-d=.1>{perg}</div>'
    suf = '' if quando in ('Hoje', 'Amanhã') else ' · no feed'
    B = f'<div class="k gr">[ {quando}{suf} ]</div><div class=h data-d=.1>{gancho}</div>' + (pill('Veja no perfil · dedikaria.com.br', .7) if quando.startswith('Hoje,') and 'até' not in quando else '<div class=nota data-d=.8>dedikaria.com.br</div>')
    return tp, [dict(t=0, html=A), dict(t=4.8, tr='flip', html=B)], [('entrada_reveal', 0, .4), ('meio_swish', 4.8, .3), ('fecho_sucesso', 5.6, .4)]

def job(d, h, dur=9.5, previa=False):
    tp, cs, ev = cenas(d, h)
    hh = html(cs, [], dur, CSS, '', topo(tp, '56,217,236'))
    nome = f'Story_2026-12-{d}_{h}'
    fr = R / f'_frx_{nome}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(hh, dur, fr, [3.8, 8.8])); return [str(x) for x in sorted(fr.glob('*.jpg'))]
    asyncio.run(frames(hh, dur, fr))
    out = R.parent.parent / 'dedikar' / '2026-12-stories-2831'; out.mkdir(parents=True, exist_ok=True)
    v = str(fr / '_v.mp4')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], check=True)
    a = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', v]
    for nm, _, _ in ev: a += ['-i', SFX + nm + '.mp3']
    f = [f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j, (nm, t, vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final = str(out / f'{nome}.mp4')
    a += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', final]
    subprocess.run(a, check=True); shutil.rmtree(fr); return final

if __name__ == '__main__':
    if sys.argv[1] == 'previa':
        print(job(31, '10h', previa=True))
    else:
        for d, h in S: print(job(d, h), flush=True)
