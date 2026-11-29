#!/usr/bin/env python3
# Motor v3 de vídeos da Pernambuco Rent a Car: padrão branco aprovado + muito mais movimento
# (faixas da marca varrendo a tela, palavras que batem com tremor, foto entrando com rastro de velocidade,
#  reflexo de luz, velocímetro que gira, setas piscando, botão com ondas) e trilha de efeitos de estrada.
import os, sys, asyncio, subprocess, shutil, json
B = '/home/claude/v2/'; F = B + 'fotos/'; V3 = os.path.dirname(os.path.abspath(__file__)) + '/'; SFX = V3 + 'sfx/'
src = open(B + 'gen2.py').read(); exec(src.split('\nP = {}\n')[0])   # CSS base, fontes, ícones, WPP, SITE
VE, VD, AZ, AM, VM = '#0E5A2C', '#2E9E3E', '#1747A6', '#F5C400', '#E1251B'
FPS = 30
EASE = 'cubic-bezier(.2,.9,.25,1.15)'

class Peca:
    def __init__(s, fmt):
        s.W, s.H = 1080, (1350 if fmt == '45' else 1920); s.fmt = fmt; s.ev = []; s.html = []
        s.S = .95 if fmt == '45' else 1.0
        if fmt == '45': s.logo_y, s.txt_y, s.foto_y, s.foto_h = 40, 175, 740, 610
        else:           s.logo_y, s.txt_y, s.foto_y, s.foto_h = 190, 420, 1110, 810
    def som(s, n, t, v=.6): s.ev.append((n, round(t, 3), v))
    @staticmethod
    def a(nome, dur, delay, fill='both', ease=EASE, it=1): return f"{nome} {dur}s {ease} {delay:.3f}s {it} normal {fill}"
    def px(s, v): return int(v*s.S)

CSS3 = """
.gd{background:linear-gradient(100deg,#0E5A2C 0%,#2E9E3E 30%,#1747A6 65%,#0E5A2C 100%);background-size:240% 100%;-webkit-background-clip:text;color:transparent;animation:shine 5s linear 0s infinite}
.gw{background:linear-gradient(100deg,#F5C400 0%,#F08A00 45%,#E1251B 90%);background-size:200% 100%;-webkit-background-clip:text;color:transparent;animation:shine 3.5s linear 0s infinite}
.cen{position:absolute;left:0;right:0;text-align:center}
.w{display:inline-block}
@keyframes shine{from{background-position:0% 0}to{background-position:240% 0}}
@keyframes slam{0%{opacity:0;transform:scale(2.3) translateY(-30px);filter:blur(14px)}55%{opacity:1;transform:scale(.93);filter:blur(0)}78%{transform:scale(1.04)}100%{opacity:1;transform:none;filter:none}}
@keyframes up{from{opacity:0;transform:translateY(60px);filter:blur(8px)}to{opacity:1;transform:none;filter:none}}
@keyframes pop{0%{opacity:0;transform:scale(.2) rotate(-8deg)}65%{opacity:1;transform:scale(1.14) rotate(2deg)}100%{opacity:1;transform:none}}
@keyframes sai{to{opacity:0;transform:translateX(-120px) skewX(8deg);filter:blur(10px)}}
@keyframes shake{0%,100%{transform:none}20%{transform:translate(-9px,4px)}40%{transform:translate(8px,-5px)}60%{transform:translate(-5px,3px)}80%{transform:translate(3px,-2px)}}
@keyframes draw{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
@keyframes fotoin{0%{opacity:0;transform:translateX(70%) skewX(-14deg) scale(1.15);filter:blur(16px)}60%{opacity:1;filter:blur(0)}100%{opacity:1;transform:none}}
@keyframes push{from{transform:scale(1)}to{transform:scale(1.13)}}
@keyframes glare{from{transform:translateX(-140%) skewX(-20deg)}to{transform:translateX(260%) skewX(-20deg)}}
@keyframes speed{0%{opacity:0;transform:translateX(120%)}20%{opacity:.9}100%{opacity:0;transform:translateX(-160%)}}
@keyframes wipe{0%{transform:translateX(-1500px) skewX(-18deg)}100%{transform:translateX(1700px) skewX(-18deg)}}
@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:.15}}
@keyframes ring{0%{opacity:.8;transform:scale(1)}100%{opacity:0;transform:scale(1.9)}}
@keyframes odo{from{transform:translateY(0)}to{transform:translateY(var(--y))}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes fadeout{to{opacity:0}}
@keyframes drift{from{transform:translateX(0)}to{transform:translateX(-260px)}}
@keyframes slideup{from{transform:translateY(110%)}to{transform:none}}
"""

def faixas_fixas(p):
    return (f"<div class='abs' style='left:0;bottom:0;width:{p.W}px;height:170px;z-index:6;animation:{p.a('slideup',.7,.15,'both','cubic-bezier(.2,.8,.2,1)')}'>"
            f"<svg width='{p.W}' height='170' viewBox='0 0 1080 170'><path d='M0 70 C300 25 700 45 1080 90 L1080 170 L0 170Z' fill='{VD}'/>"
            f"<path d='M0 102 C320 62 720 76 1080 118 L1080 136 C700 96 320 86 0 126Z' fill='{AM}'/>"
            f"<path d='M0 134 C330 100 730 108 1080 146 L1080 170 L0 170 L0 150Z' fill='{VM}'/></svg></div>")

def logo_fixo(p):
    return (f"<div class='cen' style='top:{p.logo_y}px;z-index:7;animation:{p.a('up',.6,.35)}'><img src='file://{B}logo.png' style='width:{p.px(470)}px'>"
            f"<div style='font-weight:600;font-size:{p.px(19)}px;letter-spacing:8px;color:{VE};margin-top:6px'>MOBILIDADE EM TODO CAMINHO</div></div>")

def varredura(p, t, som=True):
    """Faixas verde, amarela e vermelha atravessam a tela (transição)."""
    if som: p.som('passagem', t - .25, .75)
    cores = [VE, VD, AM, VM]
    bs = ''.join(f"<div class='abs' style='top:-20%;left:{-10+i*9}%;width:{34-i*4}%;height:140%;background:{c};"
                 f"animation:{p.a('wipe',.75,t+i*.045,'both','cubic-bezier(.6,0,.3,1)')}'></div>" for i, c in enumerate(cores))
    return f"<div class='abs' style='inset:0;overflow:hidden;z-index:9;pointer-events:none'>{bs}</div>"

def foto(p, nome, t0, t1, pos='center'):
    p.som('whoosh', t0, .45)
    linhas = ''.join(f"<div class='abs' style='left:0;top:{12+i*13}%;width:{60+(i*17)%40}%;height:{3+i%3}px;border-radius:4px;"
                     f"background:{[VD,AZ,AM,VE,VM,AZ][i%6]};animation:{p.a('speed',.55,t0+.02*i,'both','ease-out')}'></div>" for i in range(6))
    return (f"<div class='abs' style='left:0;top:{p.foto_y}px;width:{p.W}px;height:{p.foto_h}px;overflow:hidden;z-index:1;"
            f"animation:{p.a('fadeout',.25,t1-.1,'forwards','ease')};-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 18%)'>"
            f"<div class='abs' style='inset:0;animation:{p.a('fotoin',.7,t0,'both','cubic-bezier(.2,.8,.2,1)')}'>"
            f"<div class='abs' style='inset:0;background:url(file://{F}{nome}.jpg) {pos}/cover;animation:{p.a('push',max(1,t1-t0),t0,'both','linear')}'></div>"
            f"<div class='abs' style='top:0;left:0;width:30%;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);animation:{p.a('glare',1.1,t0+.9,'both','ease-in-out')}'></div></div>"
            f"{linhas}</div>")

def palavras(p, txt, t, size, cls='gd', step=.16, cor=None):
    out = []
    for i, w in enumerate(txt.split()):
        st = f"color:{cor};" if cor else ''
        out.append(f"<span class='w {cls}' style='{st}font-size:{p.px(size)}px;margin:0 .1em;animation:{p.a('slam',.5,t+i*step)}, shine 5s linear 0s infinite'>{w}</span>")
        p.som('impacto' if i == 0 else 'tique', t+i*step+.08, .7 if i == 0 else .45)
    return ''.join(out)

def chip(p, txt, t, cor=VE):
    p.som('tique', t+.1, .5)
    return f"<div><div style='display:inline-block;animation:{p.a('pop',.45,t)}'><span class='selo' style='font-size:{p.px(30)}px;background:{cor}'>{txt}</span></div></div>"

def script(p, txt, t, size=100, cls='gw'):
    return (f"<div style='animation:{p.a('up',.5,t)}'><span class='sc {cls}' style='font-size:{p.px(size)}px;display:inline-block;transform:rotate(-4deg);padding:0 20px'>{txt}</span></div>"
            f"<div style='margin:-4px auto 0;width:{p.px(min(size*3.4, 700))}px;height:{p.px(12)}px;border-radius:12px;background:{AM};transform:rotate(-2deg);animation:{p.a('draw',.45,t+.3,'both','ease-out')}'></div>")

def linha(p, txt, t, size=78, cor=VE):
    return f"<div style='font-weight:800;font-size:{p.px(size)}px;color:{cor};line-height:1.05;animation:{p.a('up',.5,t)}'>{txt}</div>"

def sub(p, txt, t, size=40):
    return f"<div class='sub' style='font-size:{p.px(size)}px;margin:{p.px(22)}px {p.px(70)}px 0;animation:{p.a('up',.5,t)}'>{txt}</div>"

def odometro(p, alvo, t, size=300, unidade='', dur=1.3, cor=None):
    p.som('ronco', t-.05, .55)
    cor = cor or VE
    lh = int(p.px(size)*1.0); cols = []
    for j, ch in enumerate(alvo):
        if ch.isdigit():
            seq = list(range(10))*2 + list(range(int(ch)+1)); idx = len(seq)-1
            dig = ''.join(f"<div style='height:{lh}px;line-height:{lh}px'>{d}</div>" for d in seq)
            cols.append(f"<div style='height:{lh}px;overflow:hidden;flex:none'>"
                        f"<div style='--y:-{idx*lh}px;animation:{p.a('odo',dur+j*.15,t,'both','cubic-bezier(.15,.7,.2,1)')}'>{dig}</div></div>")
        else:
            cols.append(f"<div style='height:{lh}px;line-height:{lh}px;flex:none'>{ch}</div>")
    un = f"<div style='font-size:{p.px(size*.3)}px;letter-spacing:0;margin-left:{p.px(16)}px;align-self:flex-end;line-height:{int(lh*.42)}px;color:{AZ}'>{unidade}</div>" if unidade else ''
    p.som('impacto', t+dur, .6)
    return (f"<div style='display:inline-flex;white-space:nowrap;align-items:flex-start;font-weight:900;font-size:{p.px(size)}px;letter-spacing:-6px;color:{cor};"
            f"text-shadow:0 8px 0 rgba(245,196,0,.55);animation:{p.a('fade',.2,t)}, {p.a('shake',.3,t+dur,'none','linear')}'>{''.join(cols)}{un}</div>")

SETA_SVG = "<path d='M4 11h11.2l-4.6-4.6L12 5l7 7-7 7-1.4-1.4 4.6-4.6H4z'/>"
CHECK_SVG = "<path d='M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4z'/>"
def lista(p, itens, t, step=.42, size=44):
    p.som('seta', t-.02, .6)
    rows = []
    for i, txt in enumerate(itens):
        ti = t + i*step; cor = [VD, AZ, AM, VM, VE][i % 5]
        rows.append(f"<div style='display:flex;align-items:center;gap:{p.px(22)}px;margin:{p.px(16)}px 0;animation:{p.a('up',.45,ti)}'>"
                    f"<div style='position:relative;width:{p.px(78)}px;height:{p.px(78)}px;border-radius:50%;background:{cor};flex:none;box-shadow:0 6px 16px rgba(0,0,0,.18)'>"
                    f"<svg class='abs' style='inset:{p.px(17)}px;animation:{p.a('blink',.42,ti,'none','linear',2)}, {p.a('fadeout',.01,ti+.84,'forwards','linear')}' viewBox='0 0 24 24' fill='#fff'>{SETA_SVG}</svg>"
                    f"<svg class='abs' style='inset:{p.px(17)}px;animation:{p.a('pop',.35,ti+.84)}' viewBox='0 0 24 24' fill='#fff'>{CHECK_SVG}</svg></div>"
                    f"<div style='font-weight:700;font-size:{p.px(size)}px;color:{VE};text-align:left;line-height:1.15'>{txt}</div></div>")
        p.som('tique', ti+.86, .4)
    return f"<div style='display:inline-block;text-align:left;margin-top:{p.px(20)}px'>{''.join(rows)}</div>"

def cta(p, t, texto='Reserve pelo WhatsApp'):
    p.som('brilho', t+.5, .45)
    anel = lambda d: f"<div class='abs' style='inset:0;border-radius:999px;border:5px solid {VD};animation:{p.a('ring',1.2,t+d,'none','ease-out',3)}'></div>"
    return (f"<div style='display:inline-block;position:relative;animation:{p.a('pop',.5,t)}'>{anel(.5)}{anel(.9)}"
            f"<div class='cta' style='height:{p.px(126)}px;padding:0 {p.px(44)}px 0 {p.px(20)}px;gap:{p.px(20)}px'>"
            f"<div class='w' style='width:{p.px(92)}px;height:{p.px(92)}px'>{ico('wa',VE,p.px(56))}</div>"
            f"<div class='tx' style='text-align:left'><small style='font-size:{p.px(24)}px'>{texto}</small><strong style='font-size:{p.px(54)}px'>{WPP}</strong></div></div></div>"
            f"<div style='font-weight:700;font-size:{p.px(36)}px;color:{AZ};margin-top:{p.px(22)}px;animation:{p.a('up',.5,t+.35)}'>{SITE} · link na bio</div>")

def cena(p, t0, t1, conteudo, ultima=False):
    sai = '' if ultima else f", {p.a('sai',.3,t1-.32,'forwards','ease-in')}"
    return (f"<div class='cen' style='top:{p.txt_y}px;z-index:5'><div style='animation:{p.a('fade',.01,t0)}{sai}'>{conteudo}</div></div>")

def montar(p, cenas, legal=''):
    """cenas: lista de (t0, t1, funcao(p,t0,t1)->html, foto|None)"""
    corpo = [logo_fixo(p), faixas_fixas(p), varredura(p, 0.0, som=False)]
    p.som('buzina', 0.12, .55)   # abre com buzina
    for k, (t0, t1, fn, ft) in enumerate(cenas):
        ult = k == len(cenas)-1
        if ft: corpo.append(foto(p, ft[0], t0+.15, t1+.2, ft[1] if len(ft) > 1 else 'center'))
        corpo.append(cena(p, t0, t1, fn(p, t0+.3, t1), ult))
        if not ult: corpo.append(varredura(p, t1-.2))
    if legal:
        corpo.append(f"<div class='abs legal' style='left:60px;right:60px;bottom:10px;text-align:center;color:#fff;font-size:{p.px(18)}px;z-index:8'>{legal}</div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{CSS3}</style></head><body>"
            f"<div class='c' style='width:{p.W}px;height:{p.H}px;overflow:hidden;background:#fff'>{''.join(corpo)}</div></body></html>")

async def _frames(html_fn, fr, W, H, dur):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--allow-file-access-from-files', '--no-sandbox'])
        pg = await br.new_page(viewport={'width': W, 'height': H})
        await pg.goto('file://' + html_fn); await pg.wait_for_timeout(600)
        await pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
        for i in range(int(dur*FPS)):
            await pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={i*1000/FPS})")
            await pg.screenshot(path=f'{fr}/{i:04d}.jpg', type='jpeg', quality=92)
        await br.close()

def renderizar(p, html, saida, dur, frames=None):
    p.som('buzina', dur-1.1, .55)   # fecha com buzina
    fn = V3 + '_html_' + os.path.basename(saida) + '.html'; open(fn, 'w').write(html)
    fr = V3 + '_fr_' + os.path.basename(saida); shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
    if frames:   # só prévia de quadros
        async def prev():
            from playwright.async_api import async_playwright
            async with async_playwright() as pw:
                br = await pw.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--allow-file-access-from-files', '--no-sandbox'])
                pg = await br.new_page(viewport={'width': p.W, 'height': p.H})
                await pg.goto('file://' + fn); await pg.wait_for_timeout(600)
                await pg.evaluate("document.getAnimations().forEach(a=>a.pause())")
                for t in frames:
                    await pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={t*1000})")
                    await pg.screenshot(path=f'{fr}/p_{t:05.2f}.jpg', type='jpeg', quality=85)
                await br.close()
        asyncio.run(prev()); return fr
    asyncio.run(_frames(fn, fr, p.W, p.H, dur))
    ev = [e for e in p.ev if 0 <= e[1] < dur]
    a = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', fr + '/%04d.jpg']
    for n, _, _ in ev: a += ['-i', SFX + n + '.wav']
    f = [f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={v}[a{j}]' for j, (n, t, v) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},alimiter=limit=0.9,afade=t=out:st={dur-.6:.2f}:d=0.6[o]')
    a += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(dur), '-movflags', '+faststart', saida]
    subprocess.run(a, check=True); shutil.rmtree(fr); print('ok', saida)
