"""Base visual do Dedikar Food (lançamento 04-08/01/2027). Telas: marca/telas/food (loja fictícia, dados de demonstração).
Regras do Otto (30/12): sem preço, sem citar cidade/região, sem cliente; conceito "Sua loja inteira. Um só lugar."
A tela de DRE fica de fora: traz a linha "Sistema" com o valor do plano."""
from PIL import Image
from reels_1521 import CSS as C0, D3, row, phone
TEL='/home/claude/dedikar-midia/marca/telas/food/'
CSS=C0+"""
.vp{overflow:hidden;position:relative;background:#0b0f1b}.vp .mv{position:relative;will-change:transform}.vp img{width:100%;display:block}
.ring{position:absolute;border:5px solid #ffb547;border-radius:20px;box-shadow:0 0 0 9px rgba(255,181,71,.18),0 0 50px rgba(255,181,71,.45)}
.lug{display:flex;align-items:center;gap:28px;padding:26px 30px;border-radius:26px;background:#121623;border:1px solid rgba(255,255,255,.1);margin-bottom:20px}
.lug .e{width:92px;height:92px;border-radius:24px;background:#1b2132;display:flex;align-items:center;justify-content:center;font-size:52px;flex-shrink:0}
.lug b{display:block;font:700 46px 'DM Sans'}.lug small{font:500 31px 'DM Sans';color:#aab2c5}
.gr6{display:grid;grid-template-columns:1fr 1fr;gap:20px}.mini{border-radius:24px;overflow:hidden;border:1px solid rgba(56,217,236,.35);background:#0b0f1b;height:282px;position:relative}
.mini img{width:150%;display:block}.mini span{position:absolute;left:0;right:0;bottom:0;padding:44px 22px 16px;background:linear-gradient(transparent,#070a12 55%);font:700 34px 'DM Sans'}
.food{text-align:center}.food .tl{width:210px;height:210px;border-radius:52px;background:#fff;margin:0 auto 50px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 140px rgba(56,217,236,.55)}.food .tl img{width:170px}
.food .nm{font:600 168px/1 'Cormorant Garamond';letter-spacing:-3px}
.hr{font:700 150px/1 'JetBrains Mono';letter-spacing:-6px;color:#ffb547;margin-bottom:22px}
"""
JS="""window.anim=t=>{document.querySelectorAll('[data-pan]').forEach(el=>{const L=t-TS[+el.closest('.sc').id.slice(1)];const [a,b,t0,du]=el.dataset.pan.split(',').map(Number);el.style.transform=`translateY(${-(a+(b-a)*eio((L-t0)/du))}px)`})}"""
Z=936/470
def topo(txt,cor='56,217,236'):
    return f'''<div class=brand><div class=tile><img src="logo.png"></div>Dedikar <b>Food</b></div>
<div class=live><u class=pulse data-rgb="{cor}" style="background:rgb({cor})"></u>{txt}</div>'''
def cam(img,h=740,a=0,b=None,t0=1.2,du=2.6,lab='loja de demonstração',ring=None,d=.3):
    """a/b em px da tela original (470 de largura), já dentro do recorte. ring=(x,y,w,h,delay)."""
    im=Image.open(TEL+img+'.jpg');H=im.height*936/im.width;h=min(h,H-a*Z)
    b=a if b is None else b;lim=max(0,H-h);A,B=min(a*Z,lim),min(b*Z,lim)
    rg=''
    if ring: x,y,w,hh,dl=ring;rg=f'<div class=ring data-d={dl} data-m=pop style="left:{x*Z}px;top:{y*Z}px;width:{w*Z}px;height:{hh*Z}px"></div>'
    return f'<div class="win" data-d={d}><div class=bar>{D3}&nbsp;dedikar food<span class=sp></span>{lab}</div><div class=vp style="height:{h}px"><div class=mv data-pan="{A},{B},{t0},{du}"><img src="{TEL}{img}.jpg">{rg}</div></div></div>'
def mini(img,nome,d,y=0): return f'<div class=mini data-d={d} data-m=pop><img src="{TEL}{img}.jpg" style="margin-top:{-y}px"><span>{nome}</span></div>'
def lug(e,b,s,d): return f'<div class=lug data-d={d} data-m=left data-v=.35><div class=e>{e}</div><div><b>{b}</b><small>{s}</small></div></div>'
def tit(k,h,c=''): return f'<div class="k {c}">[ {k} ]</div><div class="h md" data-d=.1>{h}</div>'
def tela(k,h,*a,c='',**kw): return tit(k,h,c)+'<div style="margin-top:44px">'+cam(*a,**kw)+'</div>'
def frase(k,h,c='',s=''): return f'<div style="text-align:center;padding-top:300px"><div class="k {c}">[ {k} ]</div><div class=h data-d=.1>{h}</div>{s}</div>'
def cta(h='Sua loja inteira. <i class=g>Um só lugar.</i>',pill='Agende a sua · toque no link',s='Na sua loja ou online.'):
    return f"""<div style="padding-top:230px"><div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of style="text-align:center">
<div class="k gr">[ Demonstrações abertas ]</div><div class=h style="margin-bottom:34px">{h}</div>
<div class=dp data-d=.3>{s}</div><div class=pill data-d=.8 data-m=pop style="font-size:36px">{pill}</div></div></div></div>"""
MARCA='<div class=food style="padding-top:200px"><div class=tl data-d=0 data-m=pop><img src="logo.png"></div><div class=nm data-d=.25>Dedikar <i class=g>Food</i></div><div class="h md" style="font-size:62px;color:#c6cee0;margin-top:26px" data-d=.7>O sistema da sua loja inteira.</div></div>'
