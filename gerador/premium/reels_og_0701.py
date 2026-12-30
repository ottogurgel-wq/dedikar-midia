"""Reels narrado do @ottogurgel.ofc · 07/01/2027 · 3 sinais de que um bom funcionário já está indo embora."""
import sys, os
sys.path.insert(0, '/home/claude/dedikar-midia/gerador')
os.environ.setdefault('SFXDIR', '/home/claude/dedikar-midia/sfx2027n/')
from reel_premium import fazer
from reels_1521 import OGCSS, TOPO_OG, nb
def bl(n, h, a, b, c): return f"<div class=k>[ Sinal {n} ]</div><div class='h md' data-d=.1>{h}</div>" + nb(a, b, c)
C = [
 dict(t=0, html="<div class=k>[ Gestão de pessoas ]</div><div class=h data-d=.1>3 sinais de que um bom funcionário <i class=g>já está indo embora.</i></div>"),
 dict(t='Um ele', tr='wipe', sfx='entrada_reveal', html=bl(1, 'Parou de <i class=g>dar ideia.</i>', '💡', 'Antes sugeria e insistia', 'agora só concorda')),
 dict(t='Dois ele', tr='push', sfx='meio_swish', html=bl(2, 'Parou de <i class=g>reclamar.</i>', '🤐', 'O silêncio é pior', 'quem reclama ainda acredita')),
 dict(t='Três ele', tr='push', sfx='meio_swish', html=bl(3, 'Faz só <i class=g>o combinado.</i>', '✓', 'Exatamente o combinado', 'e nada além')),
 dict(t='Quando a carta', tr='zoom', sfx='impacto_titulo', html="<div class=k>[ A verdade ]</div><div class=h data-d=.1>Quando a carta chega, <i class=g>ele já saiu faz tempo.</i></div>"),
 dict(t='Converse esta', tr='flip', sfx='fecho_sucesso', html="<div class=k>[ Esta semana ]</div><div class=h data-d=.1>Converse com quem você <i class=g>não quer perder.</i></div><div class='h md' style='margin-top:80px;font-size:54px!important;color:#b9c6ee' data-d=2.4>Quem veio à sua cabeça agora?</div>"),
]
V = 'voz/2027-01-07_sinais_saida_otto'; KW = dict(extra_css=OGCSS, topo=TOPO_OG)
if 'previa' in sys.argv: print([str(f) for f in fazer('OG_Sinais', V, C, previa=[(k, 2.6) for k in range(6)], **KW)[0]])
else: fazer('OG_Sinais', V, C, ev_extra=[(0, 'impacto_titulo', .1, .45), (1, 'pop_card', .4, .4), (2, 'pop_card', .4, .4), (3, 'pop_card', .4, .4)], trilha='/home/claude/dedikar-midia/trilhas/2027/loop_ambient.mp3', **KW)
