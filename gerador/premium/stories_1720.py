"""Stories @dedikar.ia 17–20/12 (10h e 16h): provocação + chamada para o post do dia. Sem Reativa.
Uso: python3 stories_1720.py previa | python3 stories_1720.py <k>"""
import sys, asyncio, subprocess, shutil
from reel_premium import html, frames, R, SFX
from stories_1521 import CSS, pill
from reels_1521 import topo

S = {
 (17, '10h'): ('GOVERNANÇA DE IA', 'Quem na sua empresa usa IA? <i class=g>E com quais dados?</i>', 'Hoje, 11h30', 'A conta que quase <i class=g>ninguém faz.</i>'),
 (17, '16h'): ('SEU ZÉ · EP. 04', 'Dezembro, 35 graus. <i class=g>Todo mundo liga ao mesmo tempo.</i>', 'Hoje, 18h30', 'O episódio <i class=g>do ar-condicionado.</i>'),
 (18, '10h'): ('DEDIKAR COMERCIAL', 'Quantos orçamentos saíram essa semana <i class=g>e ninguém cobrou?</i>', 'Hoje, 11h30', 'Onde a venda <i class=g>escapa.</i>'),
 (18, '16h'): ('DEDIKAR INTELLIGENCE', 'Ela começa às 6h30 <i class=g>e não toma café.</i>', 'Hoje, 18h30', 'Um dia <i class=g>com a Olga.</i>'),
 (19, '10h'): ('ALERTA AO EMPRESÁRIO', 'O que a sua equipe <i class=g>cola no ChatGPT?</i>', 'Hoje, 11h30', 'IA sem regra <i class=g>vira risco.</i>'),
 (19, '16h'): ('DIAGNÓSTICO · 45 MIN', 'Onde a sua empresa perde <i class=g>tempo e dinheiro?</i>', 'Hoje, 18h30', 'O que você <i class=g>recebe.</i>'),
 (20, '10h'): ('DEDIKAR GESTÃO', '31/12, 18h. <i class=g>Você sabe quanto sobrou?</i>', 'Hoje, 11h30', 'Dezembro <i class=g>em uma tela.</i>'),
 (20, '16h'): ('DEDIKAR EDUCAÇÃO', 'Quantas famílias da sua escola <i class=g>ainda não rematricularam?</i>', 'Hoje, 18h30', 'A lista que <i class=g>ninguém tem.</i>'),
}

def cenas(d, h):
    tp, perg, quando, gancho = S[(d, h)]
    A = f'<div class=k>[ {tp.title() if tp.isupper() and len(tp) < 0 else tp} ]</div><div class=h data-d=.1>{perg}</div>'
    B = f'<div class="k gr">[ {quando} · no feed ]</div><div class=h data-d=.1>{gancho}</div>' + pill('Veja no perfil · dedikaria.com.br', .7)
    return tp, [dict(t=0, html=A), dict(t=4.8, tr='flip', html=B)], [('entrada_reveal', 0, .4), ('meio_swish', 4.8, .3), ('fecho_sucesso', 5.6, .4)]

def job(d, h, dur=9.5, previa=False):
    tp, cs, ev = cenas(d, h)
    hh = html(cs, [], dur, CSS, '', topo(tp, '56,217,236'))
    nome = f'Story_2026-12-{d}_{h}'
    fr = R / f'_frx_{nome}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(hh, dur, fr, [3.8, 8.8])); return [str(x) for x in sorted(fr.glob('*.jpg'))]
    asyncio.run(frames(hh, dur, fr))
    out = R.parent.parent / 'dedikar' / '2026-12-stories-1720'; out.mkdir(parents=True, exist_ok=True)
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
        print(job(17, '10h', previa=True)); print(job(20, '16h', previa=True))
    else:
        for d, h in S: print(job(d, h), flush=True)
