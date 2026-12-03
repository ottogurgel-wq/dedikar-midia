import json, pathlib
import fund as s
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
G=pathlib.Path(__file__).parent; O=pathlib.Path('/home/claude/work/out')
for n,(pasta,S),kit,var in [('Fundadores',s.D['Fundadores'],'cinema',1),('ReativaClima',s.D['ReativaClima'],'tech',0)]:
    anim=O/'anim'/pasta; render_anim(n,S,anim)
    K=KITS[kit]; tot=len(S); out=O/'final'/pasta; out.mkdir(parents=True,exist_ok=True)
    for i in range(1,tot+1):
        ev=json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
        mix(str(anim/f'{n}_slide_{i}.mp4'),str(out/f'{n}_slide_{i}.mp4'),plano_slide(ev,i,tot,K,var,None),dur=9.0)
    print('ok',n,flush=True)
