import json, pathlib, dez03, fund
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
G=pathlib.Path(__file__).parent; O=pathlib.Path('/home/claude/work/out')
for n,(pasta,S),kit,var,i in [('Trabalha',dez03.D['Trabalha'],'ritmo',2,6),('Fundadores',fund.D['Fundadores'],'cinema',1,3)]:
    anim=O/'anim'/pasta; render_anim(n,S,anim,only=[i])
    ev=json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
    mix(str(anim/f'{n}_slide_{i}.mp4'),str(O/'final'/pasta/f'{n}_slide_{i}.mp4'),plano_slide(ev,i,len(S),KITS[kit],var,None),dur=9.0)
    print('ok',n,i,flush=True)
