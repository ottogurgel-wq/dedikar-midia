"""Prévia do lançamento do Dedikar Food (02 e 03/01/2027): "a peça que falta". Não revela nome nem telas.
Uso: python3 teaser_food.py [previa] | python3 teaser_food.py stories [previa]"""
import sys, math, os
sys.path.insert(0, '/home/claude/dedikar-midia/gerador')
os.environ.setdefault('SFXDIR', '/home/claude/dedikar-midia/sfx2027n/')
from food_base import CSS, JS, lug, frase, tit, TEL
from reel_premium import fazer
from reels_1521 import topo
from simbolos import svg, COR, KEYS
CSS += """.roda{position:relative;width:936px;height:900px}.roda .c{position:absolute;left:468px;top:440px;margin:-100px 0 0 -100px;width:200px;height:200px;border-radius:52px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 140px rgba(56,217,236,.6)}.roda .c img{width:160px}
.roda .p{position:absolute;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.2),#0a1428 75%);border:2px solid var(--c);box-shadow:0 0 50px color-mix(in srgb,var(--c) 40%,transparent)}
.roda .q{width:210px;height:210px;margin:-105px 0 0 -105px;border:5px dashed #FF8A4C;background:rgba(255,138,76,.10);box-shadow:0 0 110px rgba(255,138,76,.6);font:700 120px 'DM Sans';color:#FF8A4C}
.borr{border-radius:26px;overflow:hidden;height:640px;position:relative;border:1px solid rgba(255,138,76,.4)}.borr img{width:100%;filter:blur(17px) saturate(1.3);margin-top:-150px;display:block}.borr b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:700 200px 'DM Sans';color:#FF8A4C;text-shadow:0 0 80px #000}
.dia{font:700 250px/1 'JetBrains Mono';letter-spacing:-14px;color:#ffb547}"""
def roda():
    o = ''
    for j, k in enumerate(['q'] + KEYS):
        a = math.radians(90 + j*360/7); x, y = 468+350*math.cos(a), 440+340*math.sin(a)
        o += f'<div class="p q" style="left:{x:.0f}px;top:{y:.0f}px" data-d=1.0 data-m=pop>?</div>' if k == 'q' else f'<div class=p style="left:{x:.0f}px;top:{y:.0f}px;--c:{COR[k]}" data-d={.1*j:.1f} data-m=pop>{svg(k, "escuro", 78)}</div>'
    return f'<div class=roda><div class=c><img src="logo.png"></div>{o}</div>'
def data(k): return f'<div style="text-align:center;padding-top:150px"><div class="k am">[ {k} ]</div><div class=dia data-d=0 data-m=pop>04/01</div><div class=h style="margin-top:34px" data-d=.5>A peça que falta <i class=g>chega na segunda.</i></div><div class=pill data-d=1.1 data-m=pop style="font-size:36px;margin-top:50px">Siga e acompanhe · @dedikar.ia</div></div>'
TP = topo('SEGUNDA, 04/01', '255,138,76')
BORR = f'<div class=borr data-d=.3 style="margin-top:44px"><img src="{TEL}inicio.jpg"><b data-d=.8 data-m=pop>?</b></div>'
CENAS = [
 dict(t=0, html=tit('A sua loja hoje', 'Cada coisa <i class=g>num canto.</i>', 'co') + '<div style="margin-top:50px">' + lug('💬', 'Pedido', 'num lugar', .05) + lug('📦', 'Estoque', 'em outro', 1.2) + lug('🗄️', 'Conta', 'na gaveta', 2.2) + '</div>'),
 dict(t='A sua loja virou', tr='zoom', sfx='impacto_titulo', html=frase('Dono de loja', 'Isso virou um<br><i class=g style="white-space:nowrap">quebra-cabeça.</i>', 'co')),
 dict(t='E tem uma', tr='wipe', sfx='entrada_glitch', html='<div class="k am">[ Falta uma ]</div>' + roda()),
 dict(t='Ela chega na', tr='push', sfx='meio_scanner', html=tit('Vem aí', 'A peça que <i class=g>falta.</i>', 'am') + BORR),
 dict(t='Se você tem', tr='push', sfx='meio_swish', html=tit('É com você', 'Para quem <i class=g>vive de cozinha.</i>', 'am') + '<div style="margin-top:40px">' + lug('🍔', 'Hamburgueria', '', .1) + lug('🍕', 'Pizzaria', '', .8) + lug('🌭', 'Lanchonete', '', 1.4) + lug('🍽️', 'Restaurante', '', 2.0) + '</div>'),
 dict(t='Segunda quatro', tr='flash', sfx='entrada_reveal', html=data('Segunda-feira')),
]
KW = dict(extra_css=CSS, js=JS, topo=TP)
if __name__ == '__main__':
    V = 'voz/2027-01-02_food_peca_que_falta'
    if 'stories' in sys.argv:
        import stories_food as SF; B = SF.B; P = '2027-01-stories-food'
        B.S = {'02-16h': (P, 'Story_Food_2027-01-02_16h', 'SEGUNDA, 04/01', '255,138,76', '<div class="k am">[ O nosso Hub tem 6 soluções ]</div><div class="h md" data-d=.1>Falta <i class=g>uma.</i></div>' + roda(), data('Guarde a data')),
               '03-18h': (P, 'Story_Food_2027-01-03_19h', 'É AMANHÃ', '255,138,76', tit('É amanhã', 'Quem tem loja de comida <i class=g>vai querer ver.</i>', 'am') + BORR, '<div style="text-align:center;padding-top:230px"><div class="k am">[ Amanhã ]</div><div class=dia data-d=0 data-m=pop>11:30</div><div class=h style="margin-top:34px" data-d=.5>Aqui, no <i class=g>@dedikar.ia</i></div></div>')}
        B.html = lambda c, l, d, css, js, tp: SF._h(c, l, d, CSS, JS, tp)
        B.EV = {k: [('entrada_glitch', 0, .4), ('pop_card', 1.0, .4), ('meio_swish', 4.8, .3), ('impacto_titulo', 5.0, .4)] for k in B.S}
        for k in B.S: print(B.job(k, previa='previa' in sys.argv))
    elif 'previa' in sys.argv:
        N = len(CENAS); _, cs = fazer('FoodTeaser', V, CENAS, previa=[(k, .7) for k in range(N)], **KW)
        ts = [x['t'] for x in cs] + [cs[-1]['t']+4]; fs, _ = fazer('FoodTeaser', V, CENAS, previa=[(k, ts[k+1]-ts[k]-.15) for k in range(N)], **KW)
        from PIL import Image
        s = Image.new('RGB', (300*N, 533)); [s.paste(Image.open(f).resize((300, 533)), (i*300, 0)) for i, f in enumerate(fs)]; s.save('/tmp/tz.jpg'); print(ts)
    else: fazer('FoodTeaser', V, CENAS, ev_extra=[(0, 'pop_card', 1.2, .4), (0, 'pop_card', 2.2, .4), (2, 'chime_cta', 1.0, .45), (5, 'impacto_titulo', .1, .4)], trilha='/home/claude/dedikar-midia/trilhas/2027/loop_pulse.mp3', **KW)
