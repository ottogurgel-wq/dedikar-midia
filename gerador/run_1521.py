import json, pathlib, sys
import car_1521 as c
from anim import render_anim
from sfx2 import KITS, plano_slide, mix
G=pathlib.Path(__file__).parent; O=pathlib.Path('/home/claude/work/out')
PLANO=[('Amanha','tech',0),('Hoje','ritmo',1),('Condicoes','cinema',2),('Perguntas','leve',0),('FechaHoje','classico',1),
       ('OG_Fiscaliza','leve',0),('OG_Contratar','ritmo',2),('OG_Dezembro','cinema',0),('OG_Licao','leve',1),('OG_Ferias','tech',1)]
so=sys.argv[1:]
for n,kit,var in PLANO:
    if so and n not in so: continue
    pasta,S=c.D[n]; anim=O/'anim'/pasta; render_anim(n,S,anim)
    K=KITS[kit]; tot=len(S); out=G.parent/pasta; out.mkdir(parents=True,exist_ok=True)
    for i in range(1,tot+1):
        ev=json.loads((G/f'_{n}_anim_{i}.ev.json').read_text())
        mix(str(anim/f'{n}_slide_{i}.mp4'),str(out/f'{n}_slide_{i}.mp4'),plano_slide(ev,i,tot,K,var,None),dur=9.0)
    print('ok',n,flush=True)
