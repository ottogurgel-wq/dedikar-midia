"""Reels com vídeo do Higgsfield por baixo e a camada premium Dedikar por cima (cor, títulos, legendas, transições, CTA).
Uso: python3 reels_hf.py <nome> [previa]"""
import sys, asyncio, subprocess, shutil, pathlib
from playwright.async_api import async_playwright
from reel_premium import html, palavras, achar, R as RP, M, SFX, FPS
from reels_1521 import CSS, TRI, topo, win, row, cta_live

OVER = """body{background:transparent!important}#bg,.grid{display:none}
.top-shade{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none;
 background:linear-gradient(180deg,rgba(5,8,22,.92) 0,rgba(5,8,22,.75) 420px,rgba(5,8,22,0) 820px,rgba(5,8,22,0) 1260px,rgba(5,8,22,.85) 1520px,rgba(5,8,22,.95) 1920px)}
.fullbg{position:absolute;left:-72px;top:-290px;width:1080px;height:1920px;background:radial-gradient(ellipse 80% 50% at 70% 20%,rgba(56,217,236,.18),transparent 60%),radial-gradient(ellipse 70% 50% at 10% 85%,rgba(180,140,255,.18),transparent 60%),#07080d;z-index:-1}
.rod{position:absolute;left:0;right:0;bottom:118px;text-align:center;font:500 22px 'JetBrains Mono';letter-spacing:1px;color:rgba(255,255,255,.55);z-index:5}
.won{margin:34px 0 0}
.brand,.live{z-index:20!important}
"""
CTA_BG = '<div class=fullbg></div>'
def topo2(txt, rod, cor='255,93,93'):
    return '<div class=top-shade></div>' + topo(txt, cor) + f'<div class=rod>{rod}</div>'

# grade de cor Dedikar: sombras azuladas, leve dessaturação, brilhos ciano/violeta
GRADE = ("eq=saturation=0.82:contrast=1.06:brightness=-0.035,"
         "colorbalance=rs=-0.06:gs=-0.01:bs=0.10:rm=-0.03:bm=0.05:rh=0.02:bh=0.03,"
         "vignette=PI/4.2")

V = {}
V['ZeHF'] = dict(src='/home/claude/hf/build/zefoot.mp4', voz='voz/2026-12-10_seu_ze_higgsfield',
  topo=topo2('SEU ZÉ · REATIVA', 'Personagem fictício · @dedikar.ia'), cenas=[
 dict(t=0, html="""<div class="k am" data-d=0>[ Seu Zé · oficina ]</div><div class=h data-d=.1>Esse carro é o seu <i class=g>cliente antigo.</i></div>"""),
 dict(t='Parado', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ Esquecido ]</div><div class="h md" data-d=.1>Parado <i class=g>há meses.</i></div>
<div class="badge b-co" style="display:inline-block;margin-top:34px;font-size:26px" data-d=.5 data-m=pop>0 MENSAGENS · 0 LIGAÇÕES</div>"""),
 dict(t='Uma mensagem', tr='iris', sfx='entrada_reveal', html="""<div class="k gr">[ Na hora certa ]</div><div class="h md" data-d=.1>Uma mensagem <i class=g>certa.</i></div><div style="margin-top:34px">""" +
   win('whatsapp · reativa', '<span class=ok>✓✓ ENVIADA</span>', '<div style="padding:24px 30px;font:500 32px/1.38 \'DM Sans\'">A revisão do seu carro está parada desde maio. Vamos deixar em dia esta semana?</div>', d=.4) + '</div>'),
 dict(t='e ele volta', tr='zoom', sfx='fecho_sucesso', html="""<div class="k gr">[ De volta ]</div><div class=h data-d=.1>E ele volta <i class=g>a rodar.</i></div>
<div class=won data-d=.4 data-m=pop><u class=pulse data-rgb="61,220,151"></u>REVISÃO AGENDADA</div>"""),
 dict(t='É isso', tr='flip', sfx='meio_swish', html="""<div class=k>[ Reativa ]</div><div class="h md" data-d=.1>É isso que ela faz com <i class=g>a sua carteira.</i></div>
<div style="margin-top:40px" data-d=.4><div class=pipe><div data-on=.6>CARTEIRA</div><div data-on=1.0>QUEM SUMIU</div><div data-on=1.4>SUA APROVAÇÃO</div><div data-on=1.8>WHATSAPP</div></div></div>"""),
 dict(t='Veja', tr='flash', sfx='impacto_titulo', html=CTA_BG + cta_live('QUINTA')),
], ev=[(0, 'impacto_titulo', .1, .4), (2, 'meio_bolha', .4, .45), (3, 'pop_card', .4, .45), (4, 'meio_tecla', 1.0, .3), (5, 'chime_cta', 1.6, .55)])

V['AvatarHF'] = dict(src='/home/claude/hf/av/slow.mp4', voz='voz/2026-12-10_avatar_otto_reativa',
  topo=topo2('REATIVA · 23H14', 'Avatar ilustrativo · @dedikar.ia', '180,140,255'), cenas=[
 dict(t=0, html="""<div class="k li" data-d=0>[ 23h14 ]</div><div class=h data-d=.1>A lista de clientes antigos <i class=g>aberta.</i></div>"""),
 dict(t='sem saber', tr='wipe', sfx='entrada_glitch', html="""<div class="k co">[ E agora? ]</div><div class="h md" data-d=.1>Sem saber por onde <i class=g>começar.</i></div>
<div class="badge b-co" style="display:inline-block;margin-top:34px;font-size:26px" data-d=.4 data-m=pop>412 CLIENTES NA PLANILHA</div>"""),
 dict(t='A Reativa', tr='push', sfx='entrada_reveal', html="""<div class=k>[ Reativa ]</div><div class="h md" data-d=.1>Encontra quem <i class=g>sumiu.</i></div><div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span class="badge b-co" style="font-size:24px" data-d=.4 data-m=pop>SEM VIR HÁ 8 MESES</span><span class="badge b-am" style="font-size:24px" data-d=.7 data-m=pop>ORÇAMENTO PARADO</span><span class="badge b-li" style="font-size:24px" data-d=1.0 data-m=pop>CONTRATO VENCIDO</span></div>"""),
 dict(t='Você aprova', tr='iris', sfx='meio_swish', html="""<div class="k gr">[ Sua aprovação ]</div><div class="h md" data-d=.1>Você aprova. <i class=g>Ela envia.</i></div>
<div class=won data-d=.4 data-m=pop><u class=pulse data-rgb="61,220,151"></u>✓✓ MENSAGEM ENVIADA</div>"""),
 dict(t='E o cliente', tr='zoom', sfx='entrada_tambor', html="""<div class="k gr">[ Do outro lado ]</div><div class=h data-d=.1>E o cliente <i class=g>responde.</i></div>
<div class=won data-d=.4 data-m=pop><u class=pulse data-rgb="61,220,151"></u>CLIENTE VOLTOU</div>"""),
 dict(t='Veja', tr='flash', sfx='impacto_titulo', html=CTA_BG + cta_live('QUINTA')),
], ev=[(0, 'impacto_titulo', .1, .4), (0, 'meio_relogio', .4, .3), (2, 'meio_scanner', .5, .3), (3, 'pop_card', .4, .5), (4, 'meio_bolha', .3, .5), (5, 'chime_cta', 1.6, .55)])

from reels_1720 import cta_diag
V['OlgaGem'] = dict(src='/home/claude/hf/olga/foot.mp4', voz='voz/2026-12-18_olga_um_dia',
  topo=topo2('DEDIKAR INTELLIGENCE', 'Vídeo gerado por IA · rotina ilustrativa · @dedikar.ia', '178,154,255'), cenas=[
 dict(t=0, html="""<div class="k li" data-d=0>[ 06h30 ]</div><div class=h data-d=.1>Antes de a equipe <i class=g>chegar.</i></div>"""),
 dict(t='ela já', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ 06h30 · caixa de entrada ]</div><div class="h md" data-d=.1>E-mails lidos. <i class=g>Agenda pronta.</i></div>
<div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><span class="badge b-co" style="font-size:24px" data-d=.4 data-m=pop>3 URGENTES</span><span class="badge b-am" style="font-size:24px" data-d=.7 data-m=pop>12 PARA DEPOIS</span><span class="badge b-gr" style="font-size:24px" data-d=1.0 data-m=pop>AGENDA DO DIA ✓</span></div>"""),
 dict(t='Às dez', tr='push', sfx='meio_swish', html="""<div class="k am">[ 10h00 · financeiro ]</div><div class="h md" data-d=.1>Lembrou a <i class=g>cobrança.</i></div>
<div class=won data-d=.4 data-m=pop><u class=pulse data-rgb="61,220,151"></u>AVISO ENVIADO AO FINANCEIRO</div>"""),
 dict(t='No fim', tr='iris', sfx='entrada_tambor', html="""<div class="k gr">[ 17h30 ]</div><div class="h md" data-d=.1>O resumo do dia, <i class=g>entregue.</i></div>
<div class=won data-d=.4 data-m=pop><u class=pulse data-rgb="61,220,151"></u>RESUMO NO WHATSAPP</div>"""),
 dict(t='Essa é', tr='zoom', sfx='impacto_titulo', html="""<div class="k li">[ Agente de IA ]</div><div class=h data-d=.1>Essa é <i class=g>a Olga.</i></div>"""),
 dict(t='Ela não', tr='flip', sfx='meio_swish', html="""<div class=k>[ O papel dela ]</div><div class="h md" data-d=.1>Não substitui a equipe. <i class=g>Tira o repetitivo.</i></div>"""),
 dict(t='É isso', tr='wipe', sfx='entrada_reveal', html="""<div class="k li">[ Dedikar Intelligence ]</div><div class="h md" data-d=.1>Agentes feitos para <i class=g>a sua empresa.</i></div>
<div style="margin-top:40px" data-d=.4><div class=pipe><div data-on=.6>E-MAIL</div><div data-on=1.0>AGENDA</div><div data-on=1.4>FINANCEIRO</div><div data-on=1.8>WHATSAPP</div></div></div>"""),
 dict(t='Diagnóstico', tr='flash', sfx='impacto_titulo', html=CTA_BG + cta_diag('Um agente para <i class=g>a sua rotina.</i>', '[ Dedikar Intelligence ]')),
], ev=[(0, 'impacto_titulo', .1, .4), (1, 'pop_card', .4, .3), (1, 'pop_card', .7, .3), (1, 'pop_card', 1.0, .3), (2, 'meio_bolha', .4, .45), (3, 'fecho_mensagem', .4, .45), (6, 'meio_tecla', 1.0, .3), (7, 'chime_cta', 1.2, .55)])

V['NatalDK'] = dict(src='/home/claude/hf/natal/foot_dk.mp4', voz='voz/2026-12-24_natal_dedikar',
  topo=topo2('FELIZ NATAL', 'Vídeo gerado por IA · @dedikar.ia', '56,217,236'), cenas=[
 dict(t=0, html="""<div class=k data-d=0>[ 2026 ]</div><div class=h data-d=.1>Tecnologia boa <i class=g>devolve tempo.</i></div>"""),
 dict(t='Tempo para', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Tempo para ]</div><div class="h md" data-d=.1>A equipe. O cliente. <i class=g>A família.</i></div>"""),
 dict(t='Neste', tr='iris', sfx='meio_swish', html="""<div class=k>[ Neste Natal ]</div><div class="h md" data-d=.1>Que sobre tempo <i class=g>para o que importa.</i></div>"""),
 dict(t='Feliz', tr='zoom', sfx='fecho_orquestra', html="""<div style="text-align:center"><div class=k data-d=0>[ Dedikar IA ]</div><div class=h style="font-size:130px!important" data-d=.1 data-m=pop>Feliz <i class=g>Natal.</i></div>
<div class=nota style="margin-top:30px;font-size:24px" data-d=.6>dedikaria.com.br</div></div>"""),
], ev=[(0, 'riser_suave', 0, .35), (3, 'nota_vidro', .2, .4)])

from reels_1521 import OGCSS, TOPO_OG
V['NatalOG'] = dict(src='/home/claude/hf/natal/foot_og.mp4', voz='voz/2026-12-24_natal_otto', css=OGCSS + ".nota{color:#b9c6ee!important}",
  topo='<div class=top-shade></div>' + TOPO_OG + '<div class=rod>Avatar gerado por IA · @ottogurgel.ofc</div>', cenas=[
 dict(t=0, html="""<div class=k data-d=0>[ Natal ]</div><div class=h data-d=.1>Um bom momento <i class=g>para agradecer.</i></div>"""),
 dict(t='A quem', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Obrigado ]</div><div class="h md" data-d=.1>A quem acreditou. <i class=g>A quem ficou do lado.</i></div>"""),
 dict(t='Gestão', tr='iris', sfx='meio_swish', html="""<div class=k>[ Gestão ]</div><div class="h md" data-d=.1>Reconhecer quem faz <i class=g>o resultado.</i></div>"""),
 dict(t='Feliz', tr='zoom', sfx='fecho_orquestra', html="""<div style="text-align:center"><div class=h style="font-size:120px!important" data-d=.1 data-m=pop>Feliz <i class=g>Natal.</i></div>
<div class="h md" style="margin-top:20px;font-size:48px!important;color:#b9c6ee" data-d=.6>Mesa cheia e casa em paz.</div></div>"""),
 dict(t='Obrigado', tr='flip', sfx='nota_vidro', html="""<div style="text-align:center"><div class="h md" data-d=.1>Obrigado por estar comigo <i class=g>em 2026.</i></div></div>"""),
], ev=[(0, 'riser_suave', 0, .35), (3, 'nota_vidro', .2, .4)])

V['ViradaDK'] = dict(src='/home/claude/hf/virada/foot_dk.mp4', voz='voz/2026-12-31_virada_dedikar',
  topo=topo2('FELIZ 2027', 'Imagem gerada por IA · @dedikar.ia', '56,217,236'), cenas=[
 dict(t=0, html="""<div class=k data-d=0>[ 2026 ]</div><div class=h data-d=.1>O ano de <i class=g>organizar a casa.</i></div>"""),
 dict(t='Dois mil e vinte e sete', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ 2027 ]</div><div class=h data-d=.1>O ano de crescer <i class=g>com método.</i></div>"""),
 dict(t='Obrigado', tr='iris', sfx='meio_swish', html="""<div class=k>[ Obrigado ]</div><div class="h md" data-d=.1>A cada empresa que <i class=g>confiou na Dedikar.</i></div>"""),
 dict(t='Feliz', tr='zoom', sfx='fecho_orquestra', html="""<div style="text-align:center"><div class=k data-d=0>[ Dedikar IA ]</div><div class=h style="font-size:120px!important" data-d=.1 data-m=pop>Feliz <i class=g>2027.</i></div>
<div class=nota style="margin-top:30px;font-size:24px" data-d=.6>dedikaria.com.br</div></div>"""),
], ev=[(0, 'riser_suave', 0, .35), (3, 'impacto_titulo', .1, .4)])
V['ViradaOG'] = dict(src='/home/claude/hf/virada/foot_og.mp4', voz='voz/2026-12-31_virada_otto', css=OGCSS + ".nota{color:#b9c6ee!important}",
  topo='<div class=top-shade></div>' + TOPO_OG + '<div class=rod>Avatar gerado por IA · @ottogurgel.ofc</div>', cenas=[
 dict(t=0, html="""<div class=k data-d=0>[ 2026 me ensinou ]</div><div class=h data-d=.1>Constância vence <i class=g>intensidade.</i></div>"""),
 dict(t='Que gestão', tr='wipe', sfx='entrada_reveal', html="""<div class=k>[ Gestão ]</div><div class="h md" data-d=.1>É feita nas <i class=g>semanas comuns.</i></div>"""),
 dict(t='ninguém', tr='iris', sfx='meio_swish', html="""<div class=k>[ E ]</div><div class="h md" data-d=.1>Ninguém cresce <i class=g>sozinho.</i></div>"""),
 dict(t='Para dois', tr='push', sfx='meio_swish', html="""<div class=k>[ Para 2027 ]</div><div class="h md" data-d=.1>Menos pressa. <i class=g>Mais método.</i></div>"""),
 dict(t='Feliz', tr='zoom', sfx='fecho_orquestra', html="""<div style="text-align:center"><div class=h style="font-size:120px!important" data-d=.1 data-m=pop>Feliz <i class=g>2027.</i></div>
<div class="h md" style="margin-top:20px;font-size:48px!important;color:#b9c6ee" data-d=.6>Obrigado por estar comigo.</div></div>"""),
], ev=[(0, 'riser_suave', 0, .35), (4, 'impacto_titulo', .1, .4)])

async def frames(h, n, fr, so=None):
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        f = RP / '_hf.html'; f.write_text(h); await pg.goto(f.resolve().as_uri()); await pg.wait_for_timeout(700)
        for i in (range(n) if so is None else so):
            await pg.evaluate(f'setT({i/FPS})'); await pg.screenshot(path=str(fr / f'{i:05d}.png'), omit_background=True)
        await b.close()

def fazer(nome, previa=False):
    c = V[nome]; W = palavras(M / f"{c['voz']}.json"); mp3 = str(M / f"{c['voz']}.mp3")
    adur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp3]))
    cenas = [{**x, 't': max(0, x['t'] if isinstance(x['t'], (int, float)) else achar(W, x['t']) - 0.2)} for x in c['cenas']]
    dur = adur + 3.0; n = int(dur * FPS)
    h = html(cenas, W, dur, c.get('css', CSS) + OVER, '', c['topo'])
    fr = RP / ('_hfprev' if previa else '_hffr'); shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    so = [int((x['t'] + 1.6) * FPS) for x in cenas] if previa else None
    import os
    out = RP / 'out' / nome; out.mkdir(parents=True, exist_ok=True)
    remix = bool(os.environ.get('REMIX')) and (out / '_v.mp4').exists() and not previa
    if not remix: asyncio.run(frames(h, n, fr, so))
    vf = f"[0:v]scale=1080:1920,fps=30,{GRADE},tpad=stop_mode=clone:stop_duration=30,trim=0:{dur},setpts=PTS-STARTPTS[b]"
    if previa:
        for i in so:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(i / FPS), '-i', c['src'], '-i', str(fr / f'{i:05d}.png'), '-filter_complex',
                            f"[0:v]scale=1080:1920,{GRADE}[b];[b][1]overlay,scale=270:-1", '-frames:v', '1', str(out / f'p{i:05d}.jpg')], check=True)
        print(sorted(out.glob('p*.jpg'))); return
    v = str(out / '_v.mp4')
    if not remix: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', c['src'], '-framerate', '30', '-i', str(fr / '%05d.png'), '-filter_complex', vf + ';[b][1]overlay=format=auto,format=yuv420p[v]',
                    '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-t', str(dur), v], check=True)
    shutil.rmtree(fr, ignore_errors=True)
    ev = [(x.get('sfx', 'whoosh_entrada'), x['t'], .4) for x in cenas[1:]] + [(s, cenas[k]['t'] + dt, vol) for k, s, dt, vol in c['ev']]
    a = ['ffmpeg', '-v', 'error', '-y', '-i', v, '-i', mp3, '-stream_loop', '-1', '-i', os.environ.get('TRILHA', TRI)]
    for s, _, _ in ev: a += ['-i', os.environ.get('SFXDIR', SFX) + s + '.mp3']
    f = ['[1:a]volume=1.0[vz]', f'[2:a]volume=.16,atrim=0:{dur},afade=t=in:st=0:d=1,afade=t=out:st={dur-1.6}:d=1.6[tr]']
    f += [f'[{j+3}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j, (s, t, vol) in enumerate(ev)]
    f.append('[vz][tr]' + ''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)+2}:normalize=0,apad,atrim=0:{dur}[o]')
    final = str(out / f'Reel_{nome}.mp4')
    subprocess.run(a + ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final], check=True)
    print('ok', final, dur)

if __name__ == '__main__':
    fazer(sys.argv[1], len(sys.argv) > 2)
