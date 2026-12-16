import json, pathlib, subprocess, sys
sys.path.insert(0, '/home/claude/dedikar-midia/gerador')
import sfx2
sfx2.N = '/home/claude/sfx2027_norm/'
from sfx2 import KITS, plano_slide, mix
import car_2831 as c
G = pathlib.Path('/home/claude/dedikar-midia/gerador'); O = pathlib.Path('/home/claude/work/out')
T = '/home/claude/dedikar-midia/trilhas/2027/loop_'
TR = {'Diag197': 'pulse', 'Comercial4': 'glitch', 'OG_Meta2027': 'ambient', 'OG_Segunda': 'ambient'}
for n, kit, var in c.PLANO:
    pasta, S = c.D[n]; anim = O/'anim'/pasta; tot = len(S); out = G.parent/pasta
    for i in range(1, tot+1):
        cut = f'/home/claude/work/_tr_{n}_{i}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str((i-1)*9 % 70), '-i', T+TR[n]+'.mp3', '-t', '9', '-af', 'afade=t=in:st=0:d=0.6,afade=t=out:st=8.2:d=0.8', cut], check=True)
        ev = json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
        mix(str(anim/f'{n}_slide_{i}.mp4'), str(out/f'{n}_slide_{i}.mp4'), plano_slide(ev, i, tot, KITS[kit], var, None), dur=9.0, voz=cut, voz_vol=0.35)
    print('ok', n, flush=True)
