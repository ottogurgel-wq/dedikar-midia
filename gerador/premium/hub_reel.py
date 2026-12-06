"""Reel animado do Hub de soluções Dedikar (1080x1920), sem narração. setT(t) determinístico."""
import asyncio, pathlib, shutil, subprocess, sys, base64
from playwright.async_api import async_playwright
from reel_narrado import FONTS
R = pathlib.Path(__file__).parent; M = pathlib.Path('/home/claude/dedikar-midia')
FPS = 30; DUR = 31.0
import sys as _s; _s.path.insert(0, str(M/'gerador'))
from simbolos import corpo, COR, NAVY
LOGO = base64.b64encode((M/'marca'/'dedikar_logo_512.png').read_bytes()).decode()

# ícones em linha (stroke) — desenhados no tom marinho da logo com detalhe ciano
IC = {k: corpo(k, NAVY, {'com': '#13B5CB', 'tra': '#D9993F', 'edu': '#E0768E'}.get(k, COR[k])) for k in COR}
PRE = {'tra': 'TRANSFORMAÇÃO'}
FAM = [
 ('com', 'Comercial', 'vender', ['Prospecção · Orion', 'Atendimento no WhatsApp', 'CRM', 'Agendamento'], 'reunião confirmada · terça, 9h'),
 ('rea', 'Reativa', 'recuperar', ['Clientes inativos', 'Orçamentos esquecidos', 'Mensagem com sua aprovação'], 'em lançamento · ao vivo em 17/12'),
 ('ges', 'Gestão', 'controlar', ['Financeiro', 'Caixa', 'Indicadores', 'Painéis sob medida'], 'painel atualizado hoje'),
 ('int', 'Intelligence', 'automatizar', ['Atendimento', 'Comercial', 'Financeiro', 'Administrativo', 'Automação de processos'], 'agentes sob projeto · você aprova'),
 ('tra', 'Inteligente', 'evoluir', ['Entender', 'Planejar', 'Implantar', 'Acompanhar'], 'da estratégia à operação'),
 ('edu', 'Educação', 'desenvolver', ['Consultoria', 'Automação', 'Financeiro', 'Marketing'], 'para instituições de ensino'),
]
CX, CY, RAD = 540, 1000, 325
import math
POS = [(CX + RAD*math.cos(math.radians(a)), CY + RAD*math.sin(math.radians(a))) for a in (-90, -30, 30, 90, 150, 210)]
SE = []
for _x, _y in POS:
    _d = math.hypot(_x-CX, _y-CY); _ux, _uy = (_x-CX)/_d, (_y-CY)/_d
    SE.append((round(CX+_ux*118), round(CY+_uy*118), round(_x-_ux*84), round(_y-_uy*84)))
T_LINES = 3.0; T_FOCUS = 7.6; FOC = 3.0; T_END = T_FOCUS + 6*FOC  # 20.1

from PIL import Image as _I
import io as _io
def _b64(n):
    im = _I.open(M/'gerador'/f'ag_{n}.jpg').resize((320, 320)); b = _io.BytesIO(); im.save(b, 'JPEG', quality=88)
    return base64.b64encode(b.getvalue()).decode()
AGS = [('clara', 'Clara', 'Atendimento'), ('zoe', 'Zoe', 'Comercial'), ('orion', 'Orion', 'Financeiro'), ('olga', 'Olga', 'Administrativo')]
def chips(k, prods):
    if k == 'int':
        return '<div class=avs>' + ''.join(f'<div class=av><div class=fo style="background-image:url(data:image/jpeg;base64,{_b64(a)})"></div><small>{n.upper()}</small><b>{ar}</b></div>' for a, n, ar in AGS) + '</div>'
    return '<div class=chips>' + ''.join(f'<span class=ch>{c}</span>' for c in prods) + '</div>'

def html():
    nodes = ''.join(f'''<div class=nd id=n{i} style="left:{x}px;top:{y}px"><div class=tl><svg viewBox="0 0 48 48" width=72 height=72>{IC[k]}</svg></div>
<div class=pr>{PRE.get(k, "DEDIKAR")}</div><div class=nm>{n}</div><div class=vb>{v}</div></div>''' for i, ((k, n, v, *_), (x, y)) in enumerate(zip(FAM, POS)))
    lines = ''.join(f'<line id="l{i}" x1="{a}" y1="{b}" x2="{a}" y2="{b}"></line>' for i, (a, b, c, d) in enumerate(SE))
    pans = ''.join(f'''<div class=pan id=p{i}><div class=ph><span class=dot></span>{PRE.get(k, 'DEDIKAR')} {n.upper()} · {v.upper()}</div>
{chips(k, prods)}<div class=st><span class=dot></span>{st}</div></div>'''
                   for i, (k, n, v, prods, st) in enumerate(FAM))
    css = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#07080d;color:#f6f4ee;font-family:'DM Sans';overflow:hidden;position:relative}
canvas{position:absolute;inset:0}
.top{position:absolute;left:80px;top:110px;display:flex;align-items:center;gap:20px}
.tile0{width:74px;height:74px;background:#fff;border-radius:18px;display:flex;align-items:center;justify-content:center}.tile0 img{width:62px}
.brand{font:600 44px 'Cormorant Garamond'}.brand span{color:#38d9ec}.sub{font:500 15px 'JetBrains Mono';letter-spacing:4px;color:#c9cad2;margin-top:2px}
.k{position:absolute;left:80px;top:270px;font:500 28px 'JetBrains Mono';letter-spacing:5px;color:#38d9ec}
h1{position:absolute;left:80px;right:70px;top:320px;font:600 92px/1.02 'Cormorant Garamond';letter-spacing:-1px}
h1 .w{display:inline-block;opacity:0;transform:translateY(30px)}
h1 i{font-style:italic;background:linear-gradient(100deg,#38d9ec,#7aa2ff 45%,#b48cff 70%,#38d9ec);-webkit-background-clip:text;color:transparent;padding-right:.06em}
svg.ln{position:absolute;inset:0;width:1080px;height:1920px}
svg.ln line{stroke:#5fd8ec;stroke-dasharray:2 14;stroke-width:4;stroke-linecap:round}
.core{position:absolute;left:CXpx;top:CYpx;width:190px;height:190px;margin:-95px 0 0 -95px;border-radius:46px;background:#fff;display:flex;align-items:center;justify-content:center}
.core img{width:156px}
.ring{position:absolute;left:CXpx;top:CYpx;border-radius:50%;border:2px solid rgba(56,217,236,.5)}
.nd{position:absolute;width:250px;margin-left:-125px;margin-top:-62px;text-align:center}
.tl{width:124px;height:124px;margin:0 auto;border-radius:32px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 6px rgba(56,217,236,.10),0 0 40px rgba(56,217,236,.25)}
.pr{font:500 15px 'JetBrains Mono';letter-spacing:4px;color:#38d9ec;margin-top:12px}.nm{font:600 34px 'DM Sans';margin-top:0}.vb{font:500 19px 'JetBrains Mono';letter-spacing:3px;color:#38d9ec;text-transform:uppercase;margin-top:4px}
.pan{position:absolute;left:70px;right:70px;top:1540px;padding:30px 34px;border-radius:26px;background:rgba(14,16,24,.92);border:1.5px solid rgba(56,217,236,.45);box-shadow:0 0 60px rgba(56,217,236,.15);opacity:0}
.ph{font:500 24px 'JetBrains Mono';letter-spacing:3px;color:#38d9ec}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}
.ch{font:500 28px 'DM Sans';padding:12px 22px;border-radius:40px;border:1px solid rgba(56,217,236,.4);background:rgba(56,217,236,.08);opacity:0;display:inline-block}
.avs{display:flex;gap:14px;margin-top:20px}.av{flex:1;text-align:center;opacity:0}.fo{width:132px;height:132px;margin:0 auto;border-radius:50%;background-size:175%;background-position:50% 22%;border:2.5px solid #B29AFF;box-shadow:0 0 28px rgba(178,154,255,.65)}.av small{display:block;font:500 14px 'JetBrains Mono';letter-spacing:3px;color:#B29AFF;margin-top:10px}.av b{display:block;font:600 23px 'DM Sans';margin-top:2px}
.st{margin-top:20px;font:500 22px 'JetBrains Mono';color:#c9cad2;letter-spacing:1px}
.dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:#38d9ec;box-shadow:0 0 12px #38d9ec;margin-right:12px;vertical-align:middle}
.end{position:absolute;left:70px;right:70px;top:1560px;text-align:center;opacity:0}
.end .a{font:600 64px/1.1 'Cormorant Garamond'}.end .a i{font-style:italic;color:#38d9ec}
.pill{display:inline-block;margin-top:30px;background:#38d9ec;color:#07080d;border-radius:70px;padding:24px 50px;font:700 34px 'DM Sans';box-shadow:0 0 70px rgba(56,217,236,.5)}
.url{margin-top:22px;font:500 28px 'JetBrains Mono';letter-spacing:3px;color:#c9cad2}
.flow{position:absolute;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:#8beaf5;box-shadow:0 0 16px #38d9ec,0 0 4px #fff}
""".replace("CXpx", f"{CX}px").replace("CYpx", f"{CY}px")
    flows = ''.join(f'<div class=flow id=f{i}_{j}></div>' for i in range(6) for j in range(3))
    words = 'Venda mais. Reduza custos.'.split() + ['<i>Recupere</i>', '<i>seu</i>', '<i>tempo.</i>']
    h1 = ' '.join(f'<span class=w>{w}</span>' for w in words)
    js = f"""
const POS={[[round(x),round(y)] for x,y in POS]};const SE={[list(t) for t in SE]};const CX={CX},CY={CY};
const c=document.getElementById('c');c.width=1080;c.height=1920;const x=c.getContext('2d');
let s=7;const r=()=>{{s=(s*16807)%2147483647;return s/2147483647}};
const P=[];for(let i=0;i<110;i++)P.push([r()*1080,r()*1920,r()*6.28,.3+r()*.7]);
const cl=(v,a,b)=>Math.max(a,Math.min(b,v));const ez=u=>{{u=cl(u,0,1);return 1-Math.pow(1-u,3)}};
const bk=u=>{{u=cl(u,0,1);const c1=1.7,c3=c1+1;return 1+c3*Math.pow(u-1,3)+c1*Math.pow(u-1,2)}};
function bg(t){{x.fillStyle='#07080d';x.fillRect(0,0,1080,1920);
 const g=x.createRadialGradient(CX,CY,0,CX,CY,760);g.addColorStop(0,'rgba(56,217,236,'+(.10+.04*Math.sin(t*2))+')');g.addColorStop(1,'rgba(56,217,236,0)');x.fillStyle=g;x.fillRect(0,0,1080,1920);
 const Q=P.map(p=>[p[0]+Math.sin(t*.5*p[3]+p[2])*40,p[1]+Math.cos(t*.4*p[3]+p[2])*40]);x.lineWidth=1;
 for(let i=0;i<Q.length;i++)for(let j=i+1;j<Q.length;j++){{const d=Math.hypot(Q[i][0]-Q[j][0],Q[i][1]-Q[j][1]);if(d<190){{x.strokeStyle='rgba(56,217,236,'+(.18*(1-d/190))+')';x.beginPath();x.moveTo(Q[i][0],Q[i][1]);x.lineTo(Q[j][0],Q[j][1]);x.stroke()}}}}
 Q.forEach((q,i)=>{{x.fillStyle=i%2?'rgba(56,217,236,.6)':'rgba(122,162,255,.5)';x.beginPath();x.arc(q[0],q[1],2.6,0,7);x.fill()}});}}
function setT(t){{bg(t);
 document.querySelectorAll('h1 .w').forEach((w,i)=>{{const u=ez((t-.4-i*.16)/.5);w.style.opacity=u;w.style.transform='translateY('+(30*(1-u))+'px)'}});
 const top=ez((t-.1)/.6);document.querySelector('.top').style.opacity=top;document.querySelector('.k').style.opacity=ez((t-.3)/.6);
 const cs=bk((t-1.6)/.7);const core=document.querySelector('.core');core.style.transform='scale('+cs+')';core.style.boxShadow='0 0 0 14px rgba(56,217,236,'+(.10+.06*Math.sin(t*3))+'),0 0 '+(90+30*Math.sin(t*3))+'px rgba(56,217,236,.6)';
 document.querySelectorAll('.ring').forEach((g,i)=>{{const ph=((t-2+i*1.2)%3.6)/3.6;const on=t>2.2;const d=200+ph*520;g.style.width=g.style.height=d+'px';g.style.margin=(-d/2)+'px 0 0 '+(-d/2)+'px';g.style.opacity=on?(1-ph)*.5:0}});
 let focus=-1;if(t>={T_FOCUS}&&t<{T_END})focus=Math.floor((t-{T_FOCUS})/{FOC});
 const endu=ez((t-{T_END})/.8);
 POS.forEach((p,i)=>{{const st={T_LINES}+i*.45;const u=ez((t-st)/.7);const l=document.getElementById('l'+i);
  const q=SE[i];l.setAttribute('x2',q[0]+(q[2]-q[0])*u);l.setAttribute('y2',q[1]+(q[3]-q[1])*u);
  const on=focus===i||t>={T_END};l.style.strokeOpacity=u*(focus>=0&&!on?.25:1);l.style.strokeWidth=on?5:3;
  const n=document.getElementById('n'+i);const nu=bk((t-st-.45)/.6);let sc=nu*(focus===i?1.16:1);
  n.style.opacity=cl((t-st-.45)/.3,0,1)*(focus>=0&&focus!==i?.45:1);n.style.transform='scale('+sc+')';
  n.querySelector('.tl').style.boxShadow=(focus===i?'0 0 0 10px rgba(56,217,236,.25),0 0 80px rgba(56,217,236,.7)':'0 0 0 6px rgba(56,217,236,.10),0 0 40px rgba(56,217,236,.25)');
  for(let j=0;j<3;j++){{const f=document.getElementById('f'+i+'_'+j);const sp=on?1.1:.55;const ph=((t*sp+j/3+i*.13)%1);const vis=t>st+.7;
   f.style.left=(q[0]+(q[2]-q[0])*ph)+'px';f.style.top=(q[1]+(q[3]-q[1])*ph)+'px';f.style.opacity=vis?(focus>=0&&!on?.15:Math.sin(ph*3.14)):0}}
  const pan=document.getElementById('p'+i);const pt=t-({T_FOCUS}+i*{FOC});const pin=ez(pt/.35)*(1-ez((pt-{FOC}+.3)/.3));
  pan.style.opacity=focus===i?pin:0;pan.style.transform='translateY('+(30*(1-ez(pt/.35)))+'px)';
  pan.querySelectorAll('.ch,.av').forEach((c,k)=>{{const cu=ez((pt-.25-k*.12)/.3);c.style.opacity=cu;c.style.transform='translateY('+(14*(1-cu))+'px)'}});
 }});
 const e=document.querySelector('.end');e.style.opacity=endu;e.style.transform='translateY('+(40*(1-endu))+'px)';
 document.querySelector('.pill').style.transform='scale('+(1+.03*Math.sin(t*4))+')';
}}
"""
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body><canvas id=c></canvas>
<svg class=ln viewBox="0 0 1080 1920"><defs><linearGradient id=g gradientUnits=userSpaceOnUse x1=0 y1=0 x2=1080 y2=1920><stop offset=0 stop-color="#38d9ec"/><stop offset=.6 stop-color="#7aa2ff"/><stop offset=1 stop-color="#b48cff"/></linearGradient></defs>{lines}</svg>
<div class=ring></div><div class=ring></div><div class=ring></div>
{flows}
<div class=core><img src="data:image/png;base64,{LOGO}"></div>{nodes}
<div class=top><div class=tile0><img src="data:image/png;base64,{LOGO}"></div><div><div class=brand>Dedikar <span>IA</span></div><div class=sub>HUB DE SOLUÇÕES</div></div></div>
<div class=k>TECNOLOGIA PRÓPRIA · DA ESTRATÉGIA À OPERAÇÃO</div><h1>{h1}</h1>
{pans}
<div class=end><div class=a>Seis soluções. <i>Uma empresa conectada.</i></div><div class=pill>Converse com nossa equipe</div><div class=url>dedikaria.com.br · @dedikar.ia</div></div>
<script>{js}</script></body></html>"""

async def shots(h, fr, only=None):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        f = R/'_hub.html'; f.write_text(h); await pg.goto(f.resolve().as_uri()); await pg.wait_for_timeout(800)
        idx = only if only is not None else range(int(DUR*FPS))
        for i in idx:
            await pg.evaluate(f'setT({i/FPS})'); await pg.screenshot(path=str(fr/f'{i:05d}.jpg'), type='jpeg', quality=92)
        await b.close()

if __name__ == '__main__':
    mode = sys.argv[1]
    fr = R/'_hubfr'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if mode == 'previa':
        asyncio.run(shots(html(), fr, [int(t*FPS) for t in (17.2, 18.6)])); print(sorted(fr.glob('*.jpg')))
    else:
        asyncio.run(shots(html(), fr))
        out = M/'dedikar'/'2026-12-hub-premium-2027'; out.mkdir(parents=True, exist_ok=True); v = str(R/'_hub_v.mp4')
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(fr/'%05d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',v], check=True)
        sfx = str(M/'sfx')+'/'; tr = str(M/'trilhas'/'trilha_tech_suave_01.mp3')
        ev = [(1.6,'whoosh_entrada',.5)]+[(T_LINES+i*.45+.45,'whoosh_entrada',.25) for i in range(6)]+[(T_FOCUS+i*FOC,'whoosh_entrada',.35) for i in range(6)]+[(T_END,'whoosh_entrada',.5)]
        a = ['ffmpeg','-v','error','-y','-i',v,'-stream_loop','-1','-i',tr]
        for _ in ev: a += ['-i', sfx+'whoosh_entrada.mp3']
        f = [f'[1:a]volume=.5,atrim=0:{DUR},afade=t=in:st=0:d=1,afade=t=out:st={DUR-1.8}:d=1.8[tr]']
        f += [f'[{j+2}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j,(t,n,vol) in enumerate(ev)]
        f.append('[tr]'+''.join(f'[a{j}]' for j in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0,apad,atrim=0:{DUR}[o]')
        final = str(out/'Reel_Hub_6_pilares.mp4')
        subprocess.run(a+['-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',final], check=True)
        shutil.rmtree(fr); print(final)
