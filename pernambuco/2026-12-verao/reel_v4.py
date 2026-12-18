#!/usr/bin/env python3
# Motor v4 da Pernambuco Rent a Car: mesmo padrão visual (branco, logo, faixas da marca, Poppins),
# com fotos próprias geradas no Gemini, narração ElevenLabs sincronizada às cenas, trilha e efeitos novos (pernambuco/som).
import sys, os, json, subprocess, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor
from pecas import *

REPO = '/home/claude/dedikar-midia/'
SOM = REPO + 'pernambuco/som/'
OUT = '/home/claude/pe_v4/'

def palavras_voz(voz):
    a = json.load(open(REPO + voz + '.json'))['alignment']
    ch, st = a['characters'], a['character_start_times_seconds']
    ws, cur, t0 = [], '', None
    for c, t in zip(ch, st):
        if c.isspace():
            if cur: ws.append((cur, t0)); cur = ''
        else:
            if not cur: t0 = t
            cur += c
    if cur: ws.append((cur, t0))
    return ws

def achar(ws, palavra, depois=0.0):
    p = palavra.lower().strip('.,?!…')
    for w, t in ws:
        if t >= depois and w.lower().strip('.,?!…') == p: return t
    raise KeyError(palavra)

def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def fazer(nome, voz, cenas, trilha='trilha_frevo_pop', sfx=(), fmt='916', legal='', fim=1.8, trilha_vol=.75, frames=None):
    """cenas: lista de (palavra_ancora|0, funcao_cena, foto, pos). sfx: lista de (som, palavra_ancora|segundos, dt, vol)."""
    # sem narração: cada cena tem duração fixa (número no lugar da palavra-âncora)
    ts, acc = [], 0.0
    for a, *_ in cenas: ts.append(acc); acc += float(a)
    D = acc; ws = []
    lst = []
    for i, (a, fn, ft, pos) in enumerate(cenas):
        t1 = ts[i+1] if i + 1 < len(cenas) else D
        lst.append((ts[i], t1, fn, (ft, pos) if ft else None))
    p = Peca(fmt)
    if fmt == '916': p.foto_y, p.foto_h = 900, 1020
    html = montar(p, lst, legal)
    os.makedirs(OUT, exist_ok=True)
    if frames:
        return renderizar(p, html, OUT + f'{nome}_{fmt}.mp4', D, [ts[k] + dt for k, dt in frames])
    tmp = OUT + f'_{nome}_{fmt}_mudo.mp4'
    renderizar(p, html, tmp, D)
    # áudio: trilha + efeitos nas trocas de cena (sem narração, decisão do Otto em 18/12)
    ev = [('whoosh_mar', t, .5) for t in ts[1:]] + [('abre_motor', 0.0, .55)]
    for s, a, dt, v in sfx:
        t = ts[a] if isinstance(a, int) else float(a)
        ev.append((s, t + dt, v))
    ins = ['-i', tmp, '-f', 'lavfi', '-t', '0.1', '-i', 'anullsrc=r=44100:cl=stereo', '-stream_loop', '-1', '-i', SOM + trilha + '.mp3']
    for s, _, _ in ev: ins += ['-i', SOM + s + '.mp3']
    f = [f'[2:a]atrim=0:{D},volume={trilha_vol},afade=t=in:d=0.4,afade=t=out:st={D-1.2:.2f}:d=1.2[tr]']
    f += [f'[{j+3}:a]adelay={int(t*1000)}|{int(t*1000)},volume={v}[e{j}]' for j, (_, t, v) in enumerate(ev)]
    f.append('[tr]' + ''.join(f'[e{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)+1}:normalize=0,alimiter=limit=0.92,atrim=0:{D}[o]')
    saida = OUT + f'{nome}_{fmt}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', f'{D:.2f}', '-movflags', '+faststart', saida], check=True)
    os.remove(tmp); print('ok', saida, round(D, 1)); return saida
