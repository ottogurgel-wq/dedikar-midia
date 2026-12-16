"""Reels no padrão premium Dedikar (dez/2026): base da página /fundadores, telas simuladas do sistema em ação,
degradê ciano→azul→lilás→rosa, números em âmbar/coral/verde, contorno animado, transições variadas por cena."""
import json, subprocess, asyncio, pathlib, shutil, re
from playwright.async_api import async_playwright
from reel_narrado import palavras, achar, FONTS
R=pathlib.Path(__file__).parent; M=pathlib.Path('/home/claude/dedikar-midia'); SFX=str(M/'sfx')+'/'
FPS=30
CSS=FONTS+"""
@font-face{font-family:'DM Sans';src:url('fonts/fontsource-dm-sans-5.1.0/package/files/dm-sans-latin-400-normal.woff2');font-weight:400}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#07080d;color:#fff;overflow:hidden;position:relative;font-family:'DM Sans';font-variant-numeric:lining-nums tabular-nums}
#bg{position:absolute;inset:0}
.glow{position:absolute;border-radius:50%;filter:blur(120px);opacity:.55}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:72px 72px;mask-image:radial-gradient(ellipse 70% 60% at 50% 45%,#000,transparent)}
.brand{position:absolute;left:72px;top:130px;display:flex;align-items:center;gap:18px;font:600 44px 'Cormorant Garamond';z-index:5}
.tile{width:64px;height:64px;background:#fff;border-radius:16px;display:flex;align-items:center;justify-content:center}.tile img{width:52px}
.brand b{color:#38d9ec;font-weight:600}
.live{position:absolute;right:72px;top:146px;font:700 24px 'JetBrains Mono';letter-spacing:3px;color:#cfd6e6;display:flex;align-items:center;gap:14px;border:1px solid rgba(255,255,255,.14);border-radius:40px;padding:12px 22px;z-index:5;background:rgba(12,14,22,.7)}
.live u{width:14px;height:14px;border-radius:50%;background:#ff5d5d;display:block}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;will-change:transform,opacity}
.in{position:absolute;left:72px;right:72px;top:290px}
.k{font:700 26px 'JetBrains Mono';letter-spacing:5px;color:#38d9ec;text-transform:uppercase;margin-bottom:26px}
.k.am{color:#ffb547}.k.co{color:#ff7a6b}.k.li{color:#b48cff}.k.gr{color:#3ddc97}
.h{font:600 104px/1.02 'Cormorant Garamond';letter-spacing:-1px}
.h.md{font-size:92px}
i.g{font-style:italic;background:linear-gradient(100deg,#38d9ec 0%,#7aa2ff 25%,#b48cff 50%,#e08cff 70%,#38d9ec 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;padding-right:8px}
.win{background:#0e1119;border:1px solid rgba(255,255,255,.09);border-radius:30px;overflow:hidden;box-shadow:0 40px 120px rgba(0,0,0,.55),0 0 0 1px rgba(56,217,236,.05)}
.bar{display:flex;align-items:center;gap:12px;padding:20px 26px;border-bottom:1px solid rgba(255,255,255,.07);font:700 22px 'JetBrains Mono';color:#8a93a8;letter-spacing:2px}
.bar .d{width:14px;height:14px;border-radius:50%}.bar .sp{flex:1}.bar .ok{color:#3ddc97}
.gb{border:3px solid transparent;border-radius:30px}
.mono{font-family:'JetBrains Mono';letter-spacing:2px}
.am{color:#ffb547}.co{color:#ff7a6b}.gr{color:#3ddc97}.li{color:#b48cff}.cy{color:#38d9ec}
.badge{font:700 19px 'JetBrains Mono';letter-spacing:1.5px;padding:9px 14px;border-radius:12px;white-space:nowrap}
.b-am{background:rgba(255,181,71,.12);border:1px solid rgba(255,181,71,.45);color:#ffb547}
.b-co{background:rgba(255,122,107,.12);border:1px solid rgba(255,122,107,.45);color:#ff7a6b}
.b-li{background:rgba(180,140,255,.12);border:1px solid rgba(180,140,255,.45);color:#c9adff}
.b-gr{background:rgba(61,220,151,.12);border:1px solid rgba(61,220,151,.5);color:#3ddc97}
.cap{position:absolute;left:70px;right:70px;top:1470px;text-align:center;font:700 54px/1.22 'DM Sans';z-index:6}
.cap span{color:rgba(255,255,255,.38)}.cap span.on{color:#fff}
.hd{position:absolute;left:72px;bottom:330px;font:700 26px 'JetBrains Mono';color:#38d9ec;letter-spacing:2px;z-index:5}
.nota{font:500 22px 'JetBrains Mono';color:#6b7386;letter-spacing:1px;margin-top:18px}
#fl{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;pointer-events:none}
"""
TOPO_DK='''<div class=brand><div class=tile><img src="logo.png"></div>Dedikar <b>IA</b></div>
<div class=live><u class=pulse></u>REATIVA AO VIVO · 17/12</div>'''
JS_BASE=r"""
const ease=v=>1-Math.pow(1-Math.min(1,Math.max(0,v)),3);
const eio=v=>{v=Math.min(1,Math.max(0,v));return v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2};
const D=0.6;
function trans(type,a){ // a: 0→1 entrando
  switch(type){
    case 'wipe': return {clip:`inset(${(1-a)*100}% 0 0 0)`,tf:`translateY(${(1-a)*80}px)`,op:1};
    case 'zoom': return {tf:`scale(${1.35-.35*a})`,op:a,blur:(1-a)*14};
    case 'push': return {tf:`translateX(${(1-a)*1080}px)`,op:1};
    case 'iris': return {clip:`circle(${a*150}% at 50% 55%)`,op:1};
    case 'flip': return {tf:`perspective(1600px) rotateX(${(1-a)*-70}deg) translateY(${(1-a)*160}px)`,op:a};
    case 'flash': return {tf:`scale(${.88+.12*a})`,op:a};
    default: return {op:a};
  }}
function sair(type,b){
  switch(type){
    case 'push': return {tf:`translateX(${-b*1080}px)`,op:1};
    case 'zoom': return {tf:`scale(${1-.25*b})`,op:1-b,blur:b*10};
    case 'wipe': return {tf:`translateY(${-b*260}px)`,op:1-b*.9};
    case 'iris': return {tf:`scale(${1-.08*b})`,op:1-b*.7};
    case 'flip': return {tf:`translateY(${-b*200}px)`,op:1-b};
    default: return {op:1-b};
  }}
function setT(t){
  drawBg(t);
  let flash=0;
  for(let k=0;k<TS.length-1;k++){
    const e=document.getElementById('s'+k);const st=TS[k],nx=TS[k+1];
    if(t<st-0.01||t>nx+D+0.05){e.style.opacity=0;continue}
    const a=k==0?1:eio((t-st)/D);const b=(k<TS.length-2)?eio((t-nx)/D):0;
    let A=trans(TR[k],a),B=b>0?sair(TR[k+1],b):{op:1};
    if(TR[k]=='flash'&&t-st<.35)flash=Math.max(flash,.55*(1-(t-st)/.35));
    e.style.opacity=(A.op??1)*(B.op??1);
    e.style.transform=(A.tf||'')+' '+(B.tf||'');
    e.style.clipPath=b>0?'none':(A.clip||'none');
    const bl=(A.blur||0)+(B.blur||0);e.style.filter=bl>0.2?`blur(${bl}px)`:'none';
    e.style.zIndex=k+1;
    const L=t-st;
    e.querySelectorAll('[data-d]').forEach(el=>{const kk=ease((L-parseFloat(el.dataset.d))/(parseFloat(el.dataset.v||'.5')));const m=el.dataset.m||'up';
      el.style.opacity=kk;
      el.style.transform=m=='up'?`translateY(${(1-kk)*40}px)`:m=='left'?`translateX(${(1-kk)*-90}px)`:m=='right'?`translateX(${(1-kk)*90}px)`:m=='pop'?`scale(${.6+.4*kk+Math.sin(kk*3.14)*.08})`:'none'});
    e.querySelectorAll('[data-typ]').forEach(el=>{const s=el.dataset.typ;const n=Math.max(0,Math.floor((L-parseFloat(el.dataset.t0))*parseFloat(el.dataset.cps||'34')));el.textContent=s.slice(0,n);el.classList.toggle('cur',n<s.length&&n>0)});
    e.querySelectorAll('[data-cnt]').forEach(el=>{const to=parseFloat(el.dataset.cnt),t0=parseFloat(el.dataset.t0),du=parseFloat(el.dataset.du||'1.2');el.textContent=Math.round(to*eio((L-t0)/du))+(el.dataset.suf||'')});
    e.querySelectorAll('[data-w]').forEach(el=>{const t0=parseFloat(el.dataset.t0),du=parseFloat(el.dataset.du||'1.2');el.style.width=(parseFloat(el.dataset.w)*eio((L-t0)/du))+'%'});
    e.querySelectorAll('[data-on]').forEach(el=>el.classList.toggle('on',L>=parseFloat(el.dataset.on)));
  }
  document.querySelectorAll('i.g').forEach(el=>el.style.backgroundPosition=(-(t*45)%300)+'% 0');
  document.querySelectorAll('.gb').forEach(el=>{const ang=(t*140)%360;el.style.background=`linear-gradient(${el.dataset.bg||'#0e1119'},${el.dataset.bg||'#0e1119'}) padding-box,conic-gradient(from ${ang}deg,#38d9ec,#7aa2ff,#b48cff,#e08cff,#ff9f6b,#38d9ec) border-box`});
  document.querySelectorAll('.pulse').forEach(el=>{const s=(Math.sin(t*6)+1)/2;el.style.boxShadow=`0 0 0 ${s*10}px rgba(${el.dataset.rgb||'255,93,93'},${.35*(1-s)})`});
  document.getElementById('fl').style.opacity=flash;
  const cap=document.getElementById('cap');let g=null;for(let i=0;i<G.length;i++){const n2=i+1<G.length?G[i+1].s-0.05:1e9;if(t>=G[i].s-0.05&&t<Math.min(n2,G[i].e+0.6)){g=G[i];break}}
  cap.innerHTML=(g&&t<FIM)?g.p.map(p=>'<span class="'+(t>=p.s?'on':'')+'">'+p.w+'</span>').join(' '):'';
  if(window.anim)anim(t);
}
const cv=document.getElementById('bg');cv.width=1080;cv.height=1920;const cx=cv.getContext('2d');
function drawBg(t){cx.clearRect(0,0,1080,1920);
  const gs=[[900+Math.cos(t*.3)*80,330+Math.sin(t*.25)*60,620,'56,217,236',.16],[120+Math.sin(t*.2)*70,1500+Math.cos(t*.3)*80,700,'180,140,255',.16],[700,1100+Math.sin(t*.4)*90,520,'224,140,255',.07]];
  for(const [x,y,r,c,o] of gs){const gr=cx.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(${c},${o})`);gr.addColorStop(1,`rgba(${c},0)`);cx.fillStyle=gr;cx.fillRect(0,0,1080,1920)}}
"""
def html(cenas,W,dur,extra_css='',js='',topo=None):
    G=[];cur=[]
    for w in W:
        cur.append(w)
        if len(cur)>=4 or re.search(r'[.,?!:]$',w['w']): G.append(cur);cur=[]
    if cur:G.append(cur)
    G=[{'s':g[0]['s'],'e':g[-1]['e'],'p':[{'w':x['w'],'s':x['s']} for x in g]} for g in G]
    TS=[c['t'] for c in cenas]+[dur]; TR=[c.get('tr','fade') for c in cenas]+['fade']
    sc=''.join(f'<div class=sc id=s{i}><div class=in>{c["html"]}</div></div>' for i,c in enumerate(cenas))
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{CSS}{extra_css}</style></head><body>
<canvas id=bg></canvas><div class=grid></div>
{topo if topo is not None else TOPO_DK}
{sc}<div id=cap class=cap></div><div id=fl></div>
<script>const TS={json.dumps(TS)};const TR={json.dumps(TR)};const G={json.dumps(G,ensure_ascii=False)};const FIM={cenas[-1]['t']};{JS_BASE}</script><script>{js}</script></body></html>"""
async def frames(h,dur,fr,so=None):
    async with async_playwright() as pw:
        b=await pw.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        f=R/'_prem.html';f.write_text(h);await pg.goto(f.resolve().as_uri());await pg.wait_for_timeout(700)
        idx=range(int(dur*FPS)) if so is None else [int(x*FPS) for x in so]
        for i in idx:
            await pg.evaluate(f'setT({i/FPS})');await pg.screenshot(path=str(fr/f'{i:05d}.jpg'),type='jpeg',quality=92)
        await b.close()
def fazer(nome,voz,cenas_def,ev_extra=(),trilha=None,trilha_vol=.16,fim_extra=3.2,extra_css='',js='',previa=None,troca={},topo=None):
    W=palavras(M/f'{voz}.json')
    for w in W: w['w']=troca.get(w['w'],w['w'])
    mp3=str(M/f'{voz}.mp3')
    adur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3]))
    cenas=[]
    for c in cenas_def:
        t=c['t'] if isinstance(c['t'],(int,float)) else achar(W,c['t'])-0.2
        cenas.append({**c,'t':max(0,t)})
    dur=adur+fim_extra
    h=html(cenas,W,dur,extra_css,js,topo)
    if previa is not None:
        fr=R/'_prev'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir()
        tt=[cenas[k]['t']+dt for k,dt in previa]
        asyncio.run(frames(h,dur,fr,tt)); return sorted(fr.glob('*.jpg')),cenas
    import os
    out=R/'out'/nome; out.mkdir(parents=True,exist_ok=True); v=str(out/'_v.mp4')
    if not (os.environ.get('REMIX') and os.path.exists(v)):
        fr=R/'_frp'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir()
        asyncio.run(frames(h,dur,fr))
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(fr/'%05d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',v],check=True); shutil.rmtree(fr)
    SFX_=os.environ.get('SFXDIR',SFX)
    if os.environ.get('TRILHA'): trilha=os.environ['TRILHA']
    ev=[(c.get('sfx','whoosh_entrada'),c['t'],.4) for c in cenas[1:]]+[(n,cenas[k]['t']+dt,vol) for k,n,dt,vol in ev_extra]
    a=['ffmpeg','-v','error','-y','-i',v,'-i',mp3]
    base=2
    if trilha: a+=['-stream_loop','-1','-i',trilha]; base=3
    for n,_,_ in ev: a+=['-i',SFX_+n+'.mp3']
    f=['[1:a]volume=1.0[vz]']
    mix='[vz]'
    if trilha:
        f.append(f'[2:a]volume={trilha_vol},atrim=0:{dur},afade=t=in:st=0:d=1,afade=t=out:st={dur-1.6}:d=1.6[tr]'); mix+='[tr]'
    f+=[f'[{j+base}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j,(n,t,vol) in enumerate(ev)]
    mix+=''.join(f'[a{j}]' for j in range(len(ev)))
    n_in=len(ev)+1+(1 if trilha else 0)
    f.append(mix+f'amix=inputs={n_in}:normalize=0,apad,atrim=0:{dur}[o]')
    final=str(out/f'Reel_{nome}.mp4')
    a+=['-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',final]
    subprocess.run(a,check=True); print('ok',final,dur); return final
