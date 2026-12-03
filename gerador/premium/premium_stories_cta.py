"""Stories das 12h (14 a 17/12): chamada direta para a inscrição, mostrando o formulário sendo preenchido."""
import sys, asyncio, subprocess, shutil
from reel_premium import html, frames, R, SFX
from premium_stories_aovivo import CSS2
CSS3=CSS2+"""
.fm{padding:30px 30px 34px}
.fl{font:700 19px 'JetBrains Mono';letter-spacing:2px;color:#7d869b;margin:18px 0 8px}
.in2{height:78px;border-radius:16px;border:1px solid rgba(255,255,255,.12);background:#0a0c13;font:500 32px/78px 'DM Sans';padding:0 22px;color:#f3f5fa}
.sub2{width:100%;margin-top:28px;height:96px;border-radius:20px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff,#e08cff);display:flex;align-items:center;justify-content:center;font:700 36px 'DM Sans';color:#07080d}
.sub2.on{background:#3ddc97}
.sub2 .b{display:none}.sub2.on .a{display:none}.sub2.on .b{display:inline}
.big2{font:700 150px/0.95 'JetBrains Mono';letter-spacing:-5px;background:linear-gradient(180deg,#ffd38a,#ffb547 60%,#ff7a6b);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent}
"""
def story(n):
    rot={3:'Faltam 3 dias',2:'Faltam 2 dias',1:'É amanhã',0:'É hoje'}[n]
    quando={3:'Quinta, 17/12 · 19h30',2:'Quinta, 17/12 · 19h30',1:'Amanhã, 17/12 · 19h30',0:'Hoje · 19h30'}[n]
    A=f"""<div class=k>[ Reativa ao vivo · inscrição ]</div>
<div class=big2 data-d=.1 data-m=pop>{rot.upper()}</div>
<div class="h md" style="margin-top:30px" data-d=.4>Garanta o seu lugar <i class=g>em 30 segundos.</i></div>
<div class="win gb" style="margin-top:46px" data-d=.7><div class=fm>
<div class=fl>SEU NOME</div><div class=in2><span data-typ="Carla" data-t0=1.2 data-cps=14></span></div>
<div class=fl>WHATSAPP</div><div class=in2><span data-typ="(81) 9 •••• ••••" data-t0=1.7 data-cps=26></span></div>
<div class=fl>SEGMENTO</div><div class=in2><span data-typ="Climatização" data-t0=2.5 data-cps=22></span></div>
<div class="sub2 pulse" data-rgb="61,220,151" data-on=3.4><span class=a>Quero participar ao vivo</span><span class=b>✓ Inscrição confirmada</span></div>
</div></div>"""
    B=f"""<div class="k gr">[ {quando} · Google Meet ]</div>
<div class=h data-d=.1>Veja a Reativa <i class=g>funcionando, ao vivo.</i></div>
<div class=sub data-d=.4>Uma hora, online e sem custo. No final, as condições de cliente fundador.</div>
<div class="gb tk" data-bg="#0d1018" data-d=.7 data-m=up><div class=dt>17<small>DEZ · QUI</small></div><div class=inf><b>Reativa ao vivo</b><br>19h30 · Google Meet<br><span class=gr>materiais.dedikaria.com.br/reativa</span></div></div>
<div class=ctab style="top:1000px" data-d=1.1><div class=pill data-m=pop>Toque no link da bio →</div></div>"""
    return [dict(t=0,html=A,tr='fade'),dict(t=4.6,html=B,tr=['iris','push','zoom','flip'][n])]
def render(dia,n,dur=9.5,previa=False):
    h=html(story(n),[],dur,CSS3); nome=f'AoVivoCTA_{dia}'
    fr=R/f'_frc_{nome}'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(h,dur,fr,[3.9,8.8])); return sorted(fr.glob('*.jpg'))
    asyncio.run(frames(h,dur,fr))
    out=R/'out'/'stories_aovivo'; out.mkdir(parents=True,exist_ok=True); v=str(out/f'_{nome}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(fr/'%05d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',v],check=True); shutil.rmtree(fr)
    ev=[('impacto_titulo',0.1,.45),('digitacao_etiqueta',1.2,.35),('pop_card',3.4,.5),('fecho_sucesso',3.5,.4),('entrada_reveal',4.6,.4),('chime_cta',5.7,.5)]
    a=['ffmpeg','-v','error','-y','-i',v]
    for nm,_,_ in ev: a+=['-i',SFX+nm+'.mp3']
    f=[f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j,(nm,t,vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final=str(out/f'Story_{nome}.mp4')
    a+=['-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',final]
    subprocess.run(a,check=True); print('ok',final); return final
DIAS=[('2026-12-14',3),('2026-12-15',2),('2026-12-16',1),('2026-12-17',0)]
if __name__=='__main__':
    for dia,n in DIAS:
        if sys.argv[1]=='previa':
            if dia in sys.argv[2:]: print(render(dia,n,previa=True))
        elif sys.argv[1]=='todos' or dia in sys.argv[1:]: render(dia,n)
