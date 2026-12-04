"""@ottogurgel.ofc · série "O que você faria?" (padrão premium nos pantones do Otto)."""
import sys
from reel_premium import fazer
from personagens_og import otto, rafa
TRILHA='/home/claude/dedikar-midia/trilhas/trilha_tech_suave_01.mp3'
OG_CSS="""
body{background:#020a2c}
.h{font:800 92px/1.06 'Poppins';letter-spacing:-1px}.h.md{font-size:80px}
i.g{background:linear-gradient(100deg,#4fc3f7 0%,#2f8cff 35%,#8fb8ff 65%,#4fc3f7 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text}
.k{color:#4fc3f7}
.ogb{position:absolute;left:72px;top:138px;font:700 30px 'Poppins';letter-spacing:9px;z-index:5;display:flex;flex-direction:column}
.ogb small{font:600 20px 'JetBrains Mono';letter-spacing:5px;color:#4fc3f7;margin-top:6px}
.ser{position:absolute;right:72px;top:146px;font:700 22px 'JetBrains Mono';letter-spacing:3px;color:#cfe3ff;border:1px solid rgba(79,195,247,.35);border-radius:40px;padding:12px 20px;z-index:5;background:rgba(4,16,60,.75)}
.cap{font-family:'Poppins'}
.bub{position:relative;background:#fff;color:#0b1430;border-radius:34px;padding:30px 36px;font:700 50px/1.2 'Poppins';box-shadow:0 20px 60px rgba(0,0,0,.45)}
.bub:after{content:'';position:absolute;left:120px;bottom:-26px;border:18px solid transparent;border-top:26px solid #fff}
.op{display:flex;align-items:center;gap:28px;border-radius:28px;padding:42px 34px;background:rgba(10,24,72,.85);border:1px solid rgba(143,184,255,.22);margin-bottom:22px}
.op .n{width:96px;height:96px;border-radius:24px;display:flex;align-items:center;justify-content:center;font:800 60px 'Poppins';color:#020a2c;flex-shrink:0}
.op b{font:700 50px/1.2 'Poppins'}
.n1{background:#ffb547}.n2{background:#ff7a6b}.n3{background:#3ddc97}
.chips{display:flex;gap:26px;justify-content:center;margin-top:30px}
.chips span{width:150px;height:150px;border-radius:40px;display:flex;align-items:center;justify-content:center;font:800 90px 'Poppins';color:#020a2c}
.card2{padding:36px 40px;border-radius:30px}
.card2 b{font:700 44px/1.25 'Poppins'}
"""
TOPO='<div class=ogb>OTTO GURGEL<small>GESTÃO · VENDAS · LIDERANÇA</small></div><div class=ser>O QUE VOCÊ FARIA? · EP. 01</div>'
JS="""const PTS=[];{let sd=7;const r=()=>{sd=(sd*9301+49297)%233280;return sd/233280};for(let i=0;i<78;i++)PTS.push([r()*1080,r()*1920,(r()-.5)*38,(r()-.5)*38,1.6+r()*2.6,r()*6.28])}
function drawBg(t){cx.clearRect(0,0,1080,1920);
 const gs=[[880+Math.cos(t*.3)*80,320+Math.sin(t*.25)*60,760,'10,58,168',.6],[140+Math.sin(t*.2)*70,1560+Math.cos(t*.3)*80,820,'6,48,126',.6],[620,1000+Math.sin(t*.4)*90,560,'79,195,247',.12]];
 for(const [x,y,r,c,o] of gs){const gr=cx.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(${c},${o})`);gr.addColorStop(1,`rgba(${c},0)`);cx.fillStyle=gr;cx.fillRect(0,0,1080,1920)}
 const P=PTS.map(([x,y,vx,vy,rr,ph])=>[((x+vx*t)%1080+1080)%1080,((y+vy*t)%1920+1920)%1920,rr,ph]);
 cx.lineWidth=1.2;
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const dx=P[i][0]-P[j][0],dy=P[i][1]-P[j][1],d=Math.hypot(dx,dy);if(d<190){cx.strokeStyle=`rgba(120,180,255,${(1-d/190)*.42})`;cx.beginPath();cx.moveTo(P[i][0],P[i][1]);cx.lineTo(P[j][0],P[j][1]);cx.stroke()}}
 cx.shadowColor='#4fa8ff';cx.shadowBlur=12;
 for(const [x,y,rr,ph] of P){cx.fillStyle=`rgba(150,205,255,${.55+.35*Math.sin(t*2+ph)})`;cx.beginPath();cx.arc(x,y,rr,0,7);cx.fill()}
 cx.shadowBlur=0}
function anim(t){
 document.querySelectorAll('.gb').forEach(el=>{const ang=(t*140)%360;el.style.background=`linear-gradient(#081a52,#081a52) padding-box,conic-gradient(from ${ang}deg,#4fc3f7,#2f8cff,#8fb8ff,#ffb547,#4fc3f7) border-box`});
 const r=document.getElementById('s0rafa');if(r)r.style.transform=`translateY(${Math.sin(t*2.2)*6}px)`;
 const o=document.getElementById('s2otto');if(o){o.style.transform=`translateY(${Math.sin(t*2)*6}px) rotate(${Math.sin(t*1.3)*1.5}deg)`;
   const b=document.getElementById('s2braco');if(b)b.style.transform=`rotate(${Math.sin(t*5)*4}deg)`;b&&(b.style.transformOrigin='352px 476px')}
 const s1=document.getElementById('s1rafa');if(s1)s1.style.transform=`translateY(${Math.sin(t*2.6)*5}px)`;
}"""
S0=f"""<div class=k>[ Situação real · gestão de time ]</div>
<div class="h md" data-d=.1>Seu melhor vendedor entra na sala e <i class=g>diz:</i></div>
<div style="margin-top:60px;margin-left:40px" data-d=2.6 data-m=pop><div class=bub>Ou eu ganho aumento,<br>ou eu vou embora.</div></div>
<div style="display:flex;justify-content:center;margin-top:50px" data-d=.5 data-m=up>{rafa('s0','firme',460)}</div>"""
S1=f"""<div style="display:flex;align-items:center;gap:30px"><div data-d=.0 data-m=left>{rafa('s1','firme',230)}</div>
<div class=h data-d=.1>E agora? <i class=g>3 caminhos.</i></div></div>
<div style="margin-top:70px">
<div class=op data-d=2.2 data-m=right><span class="n n1">1</span><b>Dá o aumento na hora, para não perder</b></div>
<div class=op data-d=4.5 data-m=right><span class="n n2">2</span><b>Diz não: regra é regra</b></div>
<div class="op" data-d=7.1 data-m=right><span class="n n3">3</span><b>Pede 2 dias e marca uma conversa de verdade</b></div></div>"""
S2=f"""<div class=k>[ Sua vez ]</div>
<div class=h data-d=.1>O que <i class=g>você</i> faria?</div>
<div class=chips data-d=.8 data-m=pop><span class=n1>1</span><span class=n2>2</span><span class=n3>3</span></div>
<div style="display:flex;align-items:flex-end;gap:10px;margin-top:40px">
<div data-d=.4 data-m=up>{otto('s2','sorriso','explica',520)}</div>
<div class="gb card2" style="flex:1;margin-bottom:60px" data-d=2.4 data-m=pop><div class=k style="margin-bottom:14px">Amanhã</div><b>O que eu faria e o erro que quase todo gestor comete.</b></div></div>"""
CENAS=[dict(t=0,html=S0,tr='fade'),dict(t='E agora',html=S1,tr='push',sfx='entrada_glitch'),dict(t='O que você faria',html=S2,tr='iris',sfx='entrada_reveal')]
EV=[(0,'meio_bolha',2.7,.5),(1,'pop_card',2.2,.45),(1,'pop_card',4.5,.45),(1,'pop_card',7.1,.5),(2,'contador',.8,.3),(2,'chime_cta',2.4,.5)]
if __name__=='__main__':
    kw=dict(extra_css=OG_CSS,js=JS,topo=TOPO,fim_extra=2.8)
    if len(sys.argv)>1 and sys.argv[1]=='previa':
        fs,c=fazer('OG_OQVF_01','voz/2026-og-oqvf-ep01',CENAS,previa=[(0,3.6),(1,8.0),(2,4.0)],**kw);print([str(f) for f in fs],[round(x['t'],2) for x in c])
    else:
        fazer('OG_OQVF_01','voz/2026-og-oqvf-ep01',CENAS,ev_extra=EV,trilha=TRILHA,trilha_vol=.13,**kw)
