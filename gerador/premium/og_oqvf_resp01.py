import sys
from reel_premium import fazer
from personagens_og import otto, rafa
from og_oqvf import OG_CSS, JS, TRILHA
TOPO='<div class=ogb>OTTO GURGEL<small>GESTÃO · VENDAS · LIDERANÇA</small></div><div class=ser>RESPOSTA · EP. 01</div>'
CSS2=OG_CSS+"""
.st{display:flex;gap:26px;align-items:flex-start;border-radius:28px;padding:32px 32px;background:rgba(10,24,72,.85);border:1px solid rgba(143,184,255,.22);margin-bottom:22px}
.st .k2{font:700 22px 'JetBrains Mono';letter-spacing:3px;color:#4fc3f7;display:block;margin-bottom:8px}
.st b{font:700 46px/1.2 'Poppins'}.st small{display:block;font:500 32px/1.35 'Poppins';color:#b9c6ee;margin-top:8px}
.x{display:flex;gap:20px;margin-top:40px}
.x div{flex:1;border-radius:26px;padding:30px 24px;text-align:center;font:700 44px 'Poppins';background:rgba(255,122,107,.12);border:2px solid rgba(255,122,107,.6);color:#ffb0a6;position:relative}
.x div:after{content:'';position:absolute;left:10%;right:10%;top:50%;height:6px;border-radius:4px;background:#ff7a6b;transform:scaleX(var(--s,0));transform-origin:left}
"""
JS2=JS+"""
const _a=anim;anim=function(t){_a(t);document.querySelectorAll('.x div').forEach((el,i)=>{const L=t-(window.TX||0)-1.2-i*.5;el.style.setProperty('--s',Math.max(0,Math.min(1,L/.4)))})};
"""
S0=f"""<div class="k gr" style="color:#3ddc97">[ Resposta do ep. 01 · aumento ou saída ]</div>
<div class=h data-d=.1>Eu ficaria com o <span style="color:#3ddc97">3</span>. <i class=g>Mas com método.</i></div>
<div style="display:flex;justify-content:center;margin-top:60px" data-d=.4 data-m=up>{otto('s0','sorriso','explica',560)}</div>"""
S1="""<div class=k>[ O método em 3 passos ]</div>
<div class="st" data-d=.0 data-m=right><span class="n n1" style="width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 50px Poppins;color:#020a2c;flex-shrink:0">1</span><div><span class=k2>OUÇA</span><b>Agradeça e escute o motivo real</b><small>Nem sempre é só dinheiro.</small></div></div>
<div class="st" data-d=4.7 data-m=right><span class="n n2" style="width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 50px Poppins;color:#020a2c;flex-shrink:0">2</span><div><span class=k2>MEÇA</span><b>Olhe os números</b><small>O que ele entrega e quanto o mercado paga.</small></div></div>
<div class="st gb" data-d=9.8 data-m=right><span class="n n3" style="width:84px;height:84px;border-radius:22px;display:flex;align-items:center;justify-content:center;font:800 50px Poppins;color:#020a2c;flex-shrink:0">3</span><div><span class=k2>VOLTE COM UM PLANO</span><b>Aumento atrelado a meta e prazo</b><small>Ou outro tipo de reconhecimento.</small></div></div>"""
S2=f"""<div class=k style="color:#ff7a6b">[ O erro mais comum ]</div>
<div class=h data-d=.1>Decidir <i class=g>no calor.</i></div>
<div class=x data-d=.6><div>Sim por medo</div><div>Não por orgulho</div></div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:40px">
<div data-d=.5 data-m=up>{otto('s2','serio','aberto',420)}</div>
<div class="gb card2" style="flex:1;margin-bottom:70px" data-d=3.8 data-m=pop><div class=k style="margin-bottom:12px">📌 Salva</div><b>Para quando acontecer com você.</b></div></div>"""
CENAS=[dict(t=0,html=S0,tr='fade'),dict(t='Primeiro agradeça',html=S1,tr='wipe',sfx='entrada_reveal'),dict(t='E o erro',html=S2,tr='zoom',sfx='entrada_glitch')]
EV=[(0,'impacto_titulo',.2,.4),(1,'pop_card',0.1,.45),(1,'pop_card',4.7,.45),(1,'pop_card',9.8,.5),(2,'fecho_sucesso',1.3,.3),(2,'chime_cta',3.8,.5)]
JS2=JS2.replace('window.TX||0','TS[2]')
if __name__=='__main__':
    kw=dict(extra_css=CSS2,js=JS2,topo=TOPO,fim_extra=2.6)
    if len(sys.argv)>1 and sys.argv[1]=='previa':
        fs,c=fazer('OG_OQVF_01R','voz/2026-og-oqvf-ep01-resposta',CENAS,previa=[(0,2.6),(1,11.5),(2,4.6)],**kw);print([str(f) for f in fs],[round(x['t'],2) for x in c])
    else:
        fazer('OG_OQVF_01R','voz/2026-og-oqvf-ep01-resposta',CENAS,ev_extra=EV,trilha=TRILHA,trilha_vol=.13,**kw)
