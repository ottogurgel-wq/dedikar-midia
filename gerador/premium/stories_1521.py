"""Stories das 12h · 18 a 21/12/2026 (vagas de fundador, bastidor, contagem final, obrigado + 2027)."""
import sys, asyncio, subprocess, shutil
from reel_premium import html, frames, R, SFX
from premium_stories_cta import CSS3
from reels_1521 import CSS as RCSS, win, row, topo
CSS = CSS3 + RCSS.replace(CSS3.split('"""')[0][:0], '')
def pill(txt, d=1.0): return f'<div class=ctab style="top:1180px" data-d={d}><div class=pill data-m=pop>{txt}</div></div>'
ST = {}
ST['2026-12-18'] = dict(topo=topo('VAGAS DE FUNDADOR ABERTAS', '61,220,151'), cenas=[
 dict(t=0, html="""<div class="k gr">[ Reativa · Clientes Fundadores ]</div><div class=big2 data-d=.1 data-m=pop>50 VAGAS</div>
<div class="h md" style="margin-top:30px" data-d=.4>Condição de <i class=g>fundador.</i></div>
<div class="gb" data-bg="#0d1018" style="border-radius:34px;margin-top:40px" data-d=.7><div class=of style="padding:34px 40px">
<div class=li2 data-d=1.0 data-m=left><u>✓</u>R$ 197 no 1º mês, depois R$ 297/mês</div>
<div class=li2 data-d=1.5 data-m=left><u>✓</u>Implantação padrão isenta</div>
<div class=li2 data-d=2.0 data-m=left><u>✓</u>Cancelamento sem multa</div></div></div>"""),
 dict(t=4.8, tr='iris', html="""<div class=k>[ Quantas restam? ]</div><div class=h data-d=.1>O contador é <i class=g>real.</i></div>
<div class=sub data-d=.4>O número de vagas restantes está na página. Quando acabar, fecha.</div>""" + pill('Toque no link da bio →', .9) +
   '<div class=nota style="position:absolute;top:1330px" data-d=1.4>Fecha domingo, 20/12, às 23h59.</div>'),
], ev=[('impacto_titulo', .1, .45), ('pop_card', 1.0, .35), ('pop_card', 1.5, .35), ('pop_card', 2.0, .35), ('entrada_reveal', 4.8, .4), ('chime_cta', 5.8, .5)])
ST['2026-12-19'] = dict(topo=topo('BASTIDOR · REATIVA'), cenas=[
 dict(t=0, html="""<div class=k>[ Bastidor · como a carteira entra ]</div><div class="h md" data-d=.1>A planilha entra. <i class=g>As oportunidades aparecem.</i></div><div style="margin-top:44px">""" +
   win('reativa · importação', '<span class=ok>● LIDA</span>',
   row('01', 'Climatização · 312 clientes', 'manutenção e higienização', '41 VENCIDAS', 'b-co', 1.0) +
   row('02', 'Oficina · 188 clientes', 'revisão por km e data', '26 ATRASADAS', 'b-am', 1.6) +
   row('03', 'Estética · 240 clientes', 'pacotes e retornos', '33 SEM RETORNO', 'b-li', 2.2), d=.5) +
   '<div class=nota data-d=2.6>simulação · números fictícios</div></div>'),
 dict(t=5.0, tr='push', html="""<div class="k gr">[ Vagas de fundador ]</div><div class=h data-d=.1>Até domingo, <i class=g>23h59.</i></div>
<div class=sub data-d=.4>R$ 197 no 1º mês. Implantação padrão isenta.</div>""" + pill('Garanta a sua · link na bio →', .9)),
], ev=[('entrada_tambor', 0, .45), ('meio_scanner', 1.0, .3), ('meio_tecla', 1.6, .3), ('meio_tecla', 2.2, .3), ('meio_swish', 5.0, .35), ('chime_cta', 5.9, .5)])
ST['2026-12-20'] = dict(topo=topo('FECHA HOJE · 23H59'), cenas=[
 dict(t=0, html="""<div style="text-align:center"><div class="k co">[ Contagem final ]</div><div class=big2 style="font-size:190px" data-d=.1 data-m=pop>HOJE</div>
<div class=clk style="font-size:200px" data-d=.4 data-m=pop>23:59</div>
<div class="h md" data-d=.8>Últimas horas como <i class=g>fundador.</i></div></div>"""),
 dict(t=4.6, tr='zoom', html="""<div class=k>[ Depois de hoje ]</div><div class=h data-d=.1>Só no preço <i class=g>de tabela.</i></div>
<div class=sub data-d=.4>Hoje: R$ 197 no 1º mês e implantação padrão isenta.</div>""" + pill('Entre agora · link na bio →', .9)),
], ev=[('entrada_boom', 0, .45), ('meio_relogio', .4, .4), ('entrada_glitch', 4.6, .4), ('fecho_orquestra', 5.7, .45)])
ST['2026-12-21'] = dict(topo=topo('OBRIGADO · 2027', '56,217,236'), cenas=[
 dict(t=0, html="""<div class=k>[ Obrigado ]</div><div class=h data-d=.1>Obrigado a quem esteve <i class=g>com a gente.</i></div>
<div class=sub data-d=.6>As vagas de fundador da Reativa fecharam ontem, às 23h59. Agora é implantar, cliente por cliente.</div>"""),
 dict(t=4.8, tr='flip', html="""<div class=k>[ O que vem em 2027 ]</div><div class="h md" data-d=.1>Começa <i class=g>com plano.</i></div>
<div class=step data-d=.5 data-m=left><div class=nn>01</div><div><b>Os fundadores da Reativa</b><small>implantação e acompanhamento de perto</small></div></div>
<div class=step data-d=.9 data-m=left><div class=nn>02</div><div><b>Conteúdo toda semana</b><small>aqui no perfil</small></div></div>
<div class=step data-d=1.3 data-m=left><div class=nn>03</div><div><b>Diagnóstico de 45 min</b><small>R$ 197 até 31/12 · link na bio</small></div></div>"""),
], ev=[('entrada_reveal', 0, .45), ('fecho_mensagem', 1.0, .35), ('meio_bolha', 5.3, .35), ('meio_bolha', 5.7, .35), ('chime_cta', 6.1, .45)])

def render(dia, dur=9.5, previa=False):
    c = ST[dia]; h = html(c['cenas'], [], dur, CSS, '', c['topo']); nome = f'Fund_{dia}'
    fr = R / f'_frs_{nome}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    if previa: asyncio.run(frames(h, dur, fr, [3.8, 8.8])); return sorted(fr.glob('*.jpg'))
    asyncio.run(frames(h, dur, fr))
    out = R.parent.parent / 'dedikar' / '2026-12-stories-fundadores'; out.mkdir(parents=True, exist_ok=True); v = str(R / 'out' / f'_{nome}.mp4')
    (R / 'out').mkdir(exist_ok=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', v], check=True); shutil.rmtree(fr)
    ev = c['ev']; a = ['ffmpeg', '-v', 'error', '-y', '-i', v]
    for nm, _, _ in ev: a += ['-i', SFX + nm + '.mp3']
    f = [f'[{j+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume={vol}[a{j}]' for j, (nm, t, vol) in enumerate(ev)]
    f.append(''.join(f'[a{j}]' for j in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,apad,atrim=0:{dur},pan=stereo|c0=c0|c1=c0[o]')
    final = str(out / f'Story_{nome}.mp4')
    a += ['-filter_complex', ';'.join(f), '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', final]
    subprocess.run(a, check=True); print('ok', final); return final
if __name__ == '__main__':
    if sys.argv[1] == 'previa':
        for d in ST: print([str(x) for x in render(d, previa=True)])
    else:
        for d in ST: render(d)
