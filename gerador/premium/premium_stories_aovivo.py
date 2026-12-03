"""Stories diários do Reativa ao vivo (04 a 17/12, 19h), padrão premium."""
import sys, asyncio, subprocess, shutil, pathlib
from reel_premium import html, frames, R, SFX
from premium_aovivo import EXTRA_CSS
CSS2=EXTRA_CSS+"""
.num{font:700 420px/0.9 'JetBrains Mono';letter-spacing:-14px;background:linear-gradient(180deg,#ffd38a,#ffb547 60%,#ff7a6b);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-fill-color:transparent;filter:drop-shadow(0 0 60px rgba(255,181,71,.3))}
.num.txt{font-size:190px;letter-spacing:-4px;line-height:1}
.sub{font:500 44px/1.3 'DM Sans';color:#cfd6e6;margin-top:24px}
.chips{display:flex;gap:14px;margin-top:46px;flex-wrap:wrap}
.chips span{font:700 24px 'JetBrains Mono';letter-spacing:2px;padding:16px 22px;border-radius:16px;border:1px solid rgba(255,255,255,.14);background:#0f121b}
.file{display:flex;align-items:center;gap:20px;padding:30px 28px}
.file .ic{width:74px;height:90px;border-radius:12px;background:linear-gradient(160deg,#1f7a4d,#0f4a2e);display:flex;align-items:center;justify-content:center;font:700 22px 'JetBrains Mono'}
.kpis{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;padding:26px}
.kpis div{background:#121623;border-radius:20px;padding:24px 20px}
.kpis small{display:block;font:700 17px 'JetBrains Mono';letter-spacing:1.5px;color:#7d869b;margin-bottom:10px}
.kpis b{font:700 64px 'JetBrains Mono'}
.ctab{position:absolute;left:0;right:0;top:1130px;text-align:center}
.in{top:440px}
.tk{margin-top:70px;padding:36px 40px;display:flex;align-items:center;gap:34px}
.tk .dt{font:700 120px/1 'JetBrains Mono';color:#fff;letter-spacing:-4px}.tk .dt small{display:block;font:700 26px 'JetBrains Mono';letter-spacing:6px;color:#ffb547;margin-top:10px}
.tk .inf{font:500 34px/1.45 'DM Sans';color:#cfd6e6}.tk .inf b{color:#fff}
.win .row b{font-size:32px}

"""
BAR='<div class=bar><span class=d style="background:#ff5f57"></span><span class=d style="background:#febc2e"></span><span class=d style="background:#28c840"></span>&nbsp;{t}<span class=sp></span><span class=ok>{r}</span></div>'
TEASERS=[
 ('A planilha <i class=g>entra.</i>', BAR.format(t='reativa · importar carteira',r='● PRONTO')+
  '<div class=file data-d=.5><div class=ic>XLS</div><div style="flex:1"><b style="font:700 32px DM Sans">carteira_clientes.xlsx</b><div class=occ style="padding:14px 0 0"><div class=tr><div class=fi style="background:linear-gradient(90deg,#38d9ec,#b48cff)" data-w=100 data-t0=.7 data-du=1.6></div></div><div class=n style="color:#38d9ec;font-size:34px"><span data-cnt=412 data-t0=.7 data-du=1.6>0</span></div></div></div></div>'
  '<div class=row data-d=2.4><span class="badge b-gr">✓ 412 CLIENTES IMPORTADOS</span><span class=sp></span></div>'),
 ('As oportunidades <i class=g>aparecem.</i>', BAR.format(t='reativa · diagnóstico',r='● 38 HOJE')+
  ''.join(f'<div class=row data-d={d} data-m=right><div class=t><b>Cliente <span class=blur>Fulano</span> · {c}</b></div><span class="badge {cl}">{b}</span></div>' for c,b,cl,d in [('0231','MANUTENÇÃO · 214 D','b-co',.5),('0874','PMOC · 12/12','b-am',.9),('0459','CONTRATO','b-li',1.3),('1337','ORÇAMENTO','b-co',1.7)])),
 ('A mensagem fica <i class=g>pronta.</i>', BAR.format(t='reativa · rascunho',r='● AGUARDANDO VOCÊ')+
  '<div class=msgbox><div class=wa><span data-typ="Oi, Paulo! A higienização dos seus aparelhos completou 9 meses. Quer agendar ainda em dezembro?" data-t0=.5 data-cps=38></span></div></div>'),
 ('Você aprova com <i class=g>um toque.</i>', BAR.format(t='reativa · campanha da semana',r='● 21 MENSAGENS')+
  '<div class=msgbox><div class=wa style="min-height:150px">Oi, Paulo! A higienização dos seus aparelhos completou 9 meses. Quer agendar ainda em dezembro?</div>'
  '<div class="btn pulse" data-rgb="61,220,151" data-on=1.6><span class=a>APROVAR 21 MENSAGENS</span><span class=b>✓✓ ENVIANDO 21/21</span></div></div>'),
 ('O cliente <i class=g>responde.</i>', '<div class=chat style="min-height:0;padding:28px 26px">'
  '<div class="bub me">Oi, Paulo! A higienização completou 9 meses. Quer agendar ainda em dezembro?<small>09:12 ✓✓</small></div>'
  '<div class="bub ele" data-d=.8 data-m=pop data-v=.35>Quero sim. Sábado cedo tem?<small style="text-align:left;color:#7d869b">09:30</small></div>'
  '<div class=won data-d=1.8 data-m=pop style="margin-top:10px"><u class=pulse data-rgb="61,220,151"></u>CLIENTE VOLTOU</div></div>'),
 ('O painel mostra <i class=g>o que voltou.</i>', BAR.format(t='reativa · painel',r='● AO VIVO')+
  '<div class=kpis><div data-d=.4><small>OPORTUNIDADES</small><b class=am><span data-cnt=38 data-t0=.5>0</span></b></div><div data-d=.6><small>CONVERSAS</small><b class=cy><span data-cnt=21 data-t0=.7>0</span></b></div><div data-d=.8><small>AGENDADOS</small><b class=gr><span data-cnt=9 data-t0=.9>0</span></b></div></div>'),
]
TRS=['wipe','push','iris','zoom','flip']
def story(dia, n):
    if n==0:
        top='<span class="num txt">HOJE</span>'; sub='Começa às <b class=cy>19h30</b>, daqui a 30 minutos. Online, pelo Google Meet.'
    elif n==1:
        top='<span class="num txt">AMANHÃ</span>'; sub='Quinta, 17/12, às <b class=cy>19h30</b>. Online e sem custo.'
    else:
        top=f'<span class=num data-cnt={n} data-t0=.2 data-du=1.0>{n}</span>'; sub='dias para ver a Reativa <b>funcionando, ao vivo.</b>'
    A=f"""<div class=k>[ Reativa ao vivo · contagem ]</div><div data-d=.1 data-m=pop>{top}</div><div class=sub data-d=.5>{sub}</div>
<div class="gb tk" data-bg="#0d1018" data-d=.9 data-m=up><div class=dt>17<small>DEZ · QUI</small></div><div class=inf><b>Reativa ao vivo</b><br>19h30 · Google Meet<br><span class=gr>Inscrição sem custo · link na bio</span></div></div>"""
    tt,mk=TEASERS[(17-n)%len(TEASERS)] if n>0 else TEASERS[5]
    B=f"""<div class="k gr">{'Hoje você vai ver' if n==0 else 'O que você vai ver'}</div><div class="h md" data-d=.1>{tt}</div>
<div class="win gb" style="margin-top:44px" data-d=.4>{mk}</div><div class=nota data-d=.6>simulação · dados fictícios</div>
<div class=ctab style="top:880px" data-d=1.0><div class=pill data-m=pop>{'Entrar pelo link da bio →' if n==0 else 'Inscrição sem custo · link na bio →'}</div></div>"""
    cenas=[dict(t=0,html=A,tr='fade'),dict(t=3.2,html=B,tr=TRS[n%len(TRS)])]
    return cenas
def render(dia,n,dur=8.5,previa=False):
    cenas=story(dia,n); h=html(cenas,[],dur,CSS2)
    nome=f'AoVivo_{dia}'
    fr=R/f'_frs_{nome}'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir()
    if previa:
        asyncio.run(frames(h,dur,fr,[2.4,7.6])); return sorted(fr.glob('*.jpg'))
    asyncio.run(frames(h,dur,fr))
    out=R/'out'/'stories_aovivo'; out.mkdir(parents=True,exist_ok=True); v=str(out/f'_{nome}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',str(fr/'%05d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',v],check=True); shutil.rmtree(fr)
    ev=[('impacto_titulo',0.15,.45),('contador',0.25,.3),('entrada_reveal',3.2,.4),('pop_card',3.8,.4),('chime_cta',4.3,.5)]
    a=['ffmpeg','-v','error','-y','-i',v]
    for nm,_,_ in ev: a+=['-i',SFX+nm+'.mp3']
    f=[f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j,(nm,t,vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final=str(out/f'Story_{nome}.mp4')
    a+=['-filter_complex',';'.join(f),'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',final]
    subprocess.run(a,check=True); print('ok',final); return final
DIAS=[(f'2026-12-{d:02d}',17-d) for d in range(4,18)]
if __name__=='__main__':
    if sys.argv[1]=='previa':
        for dia,n in DIAS:
            if dia in sys.argv[2:]: print(render(dia,n,previa=True))
    else:
        for dia,n in DIAS:
            if sys.argv[1]=='todos' or dia in sys.argv[1:]: render(dia,n)
