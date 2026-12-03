import sys
from reel_premium import fazer
VOZ='voz/2026-12-05_alta_temporada_v2'
TRILHA='/home/claude/dedikar-midia/trilhas/trilha_tech_suave_01.mp3'
EXTRA_CSS="""
.cal{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;padding:26px}
.cal .hd2{font:700 20px 'JetBrains Mono';color:#7d869b;letter-spacing:2px;text-align:center;padding-bottom:4px}
.cal .c{height:118px;border-radius:14px;border:1px dashed rgba(255,255,255,.1);position:relative}
.cal .c b{position:absolute;inset:0;border-radius:14px;display:flex;flex-direction:column;justify-content:center;padding:0 12px;font:700 18px 'JetBrains Mono';letter-spacing:1px}
.cal .c b small{font:500 15px 'DM Sans';opacity:.75;letter-spacing:0;margin-top:4px}
.occ{display:flex;align-items:center;gap:20px;padding:0 26px 28px}
.occ .tr{flex:1;height:16px;border-radius:10px;background:rgba(255,255,255,.07);overflow:hidden}
.occ .fi{height:100%;border-radius:10px;background:linear-gradient(90deg,#ffb547,#ff7a6b)}
.occ .n{font:700 44px 'JetBrains Mono';color:#ffb547;width:150px;text-align:right}
.row{display:flex;align-items:center;gap:20px;padding:30px 26px;border-top:1px solid rgba(255,255,255,.06)}
.av{width:62px;height:62px;border-radius:50%;background:linear-gradient(135deg,#1d2433,#2a3346);display:flex;align-items:center;justify-content:center;font:700 20px 'JetBrains Mono';color:#7d869b;flex-shrink:0}
.row .t{flex:1}.row .t b{display:block;font:700 30px 'DM Sans'}.row .t small{font:500 22px 'DM Sans';color:#7d869b}
.blur{filter:blur(7px)}
.big{font:700 300px/1 'JetBrains Mono';color:#ffb547;letter-spacing:-8px;text-shadow:0 0 80px rgba(255,181,71,.35)}
.dots{display:grid;grid-template-columns:repeat(13,1fr);gap:16px;margin-top:40px;width:760px}
.dots u{display:block;width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.08);transition:none}
.dots u.on{background:#ff7a6b;box-shadow:0 0 18px rgba(255,122,107,.6)}
.pipe{display:flex;gap:10px;margin-bottom:28px}
.pipe div{flex:1;text-align:center;font:700 18px 'JetBrains Mono';letter-spacing:1px;padding:14px 4px;border-radius:14px;border:1px solid rgba(255,255,255,.1);color:#5d6578;background:#0c0f17}
.pipe div.on{color:#07080d;border-color:transparent;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff)}
.split{display:grid;grid-template-columns:330px 1fr}
.fila{border-right:1px solid rgba(255,255,255,.07);padding:18px}
.fila .it{border-radius:18px;padding:22px 18px;margin-bottom:16px;background:#121623}
.fila .it b{display:block;font:700 22px 'DM Sans'}.fila .it small{font:700 18px 'JetBrains Mono';letter-spacing:1px}
.msgbox{padding:26px;display:flex;flex-direction:column;gap:22px}
.wa{background:#0b3b2e;border-radius:22px 22px 6px 22px;padding:24px 26px;font:500 31px/1.4 'DM Sans';min-height:200px;color:#e9fff6}
.cur:after{content:'▍';color:#3ddc97}
.btn{align-self:flex-start;font:700 24px 'JetBrains Mono';letter-spacing:2px;padding:20px 30px;border-radius:18px;background:#1a2030;color:#cfd6e6;border:1px solid rgba(255,255,255,.12)}
.btn.on{background:#3ddc97;color:#04160e;border-color:#3ddc97}
.btn .a{display:inline}.btn .b{display:none}.btn.on .a{display:none}.btn.on .b{display:inline}
.phone{width:720px;margin:0 auto;border-radius:56px;background:#0b0e15;border:2px solid rgba(255,255,255,.12);padding:22px;box-shadow:0 50px 140px rgba(0,0,0,.6)}
.ph-top{display:flex;align-items:center;gap:16px;padding:14px 10px 20px;border-bottom:1px solid rgba(255,255,255,.07)}
.ph-top .av{width:58px;height:58px}
.ph-top b{font:700 28px 'DM Sans'}.ph-top small{display:block;font:500 20px 'DM Sans';color:#3ddc97}
.chat{padding:24px 6px;display:flex;flex-direction:column;gap:16px;min-height:520px;background:radial-gradient(circle at 50% 0,rgba(61,220,151,.05),transparent 70%)}
.bub{max-width:82%;padding:20px 24px;font:500 30px/1.38 'DM Sans';border-radius:22px}
.me{align-self:flex-end;background:#0b3b2e;border-bottom-right-radius:6px}
.ele{align-self:flex-start;background:#1c2230;border-bottom-left-radius:6px}
.bub small{display:block;text-align:right;font:500 17px 'DM Sans';color:#8fb8a5;margin-top:6px}
.won{margin:34px auto 0;display:flex;align-items:center;gap:18px;justify-content:center;font:700 30px 'JetBrains Mono';letter-spacing:2px;color:#3ddc97;padding:22px 30px;border-radius:22px;background:rgba(61,220,151,.1);border:1px solid rgba(61,220,151,.5);width:fit-content}
.won u{width:18px;height:18px;border-radius:50%;background:#3ddc97;display:block}
.cta{padding:54px 50px}
.drow{display:flex;gap:16px;margin:40px 0 44px}
.drow div{flex:1;border-radius:22px;background:#121623;padding:24px 20px;border:1px solid rgba(255,255,255,.08)}
.drow small{display:block;font:700 18px 'JetBrains Mono';letter-spacing:2px;color:#7d869b;margin-bottom:8px}
.drow b{font:700 44px 'JetBrains Mono'}
.pill{display:inline-block;font:700 40px 'DM Sans';color:#07080d;padding:28px 46px;border-radius:80px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff,#e08cff)}
.mq{position:absolute;left:-200px;right:-200px;top:900px;white-space:nowrap;font:700 26px 'JetBrains Mono';letter-spacing:4px;color:#5d6578;border-top:1px solid rgba(255,255,255,.07);border-bottom:1px solid rgba(255,255,255,.07);padding:22px 0}
.mq span{margin:0 26px}.mq em{font-style:normal;color:#b48cff}
"""
dias=['SEG','TER','QUA','QUI','SEX','SÁB']
tipos=[('INSTALAÇÃO','split 12k','b-am'),('INSTALAÇÃO','multi split','b-am'),('CORRETIVA','não gela','b-co'),('INSTALAÇÃO','cassete','b-am'),('VISITA','orçamento','b-li')]
cells=''
n=0
for r in range(4):
    for d in range(6):
        tp=tipos[(r*7+d*3+(r*d)%4)%5]
        cells+=f'<div class=c><b class="{tp[2]}" data-d="{0.7+n*0.09:.2f}" data-m=pop data-v=.3>{tp[0]}<small>{tp[1]}</small></b></div>'; n+=1
S0=f"""<div class=k data-d=.0>01 · Alta temporada</div>
<div class=h data-d=.15>Dezembro. A agenda <i class=g>lotou.</i></div>
<div class=win style="margin-top:56px" data-d=.5><div class=bar><span class=d style="background:#ff5f57"></span><span class=d style="background:#febc2e"></span><span class=d style="background:#28c840"></span>&nbsp;agenda · semana 49<span class=sp></span><span class=am>LOTADA</span></div>
<div class=cal>{''.join(f'<div class=hd2>{d}</div>' for d in dias)}{cells}</div>
<div class=occ><span class="mono" style="font-size:20px;color:#7d869b">OCUPAÇÃO</span><div class=tr><div class=fi data-w=100 data-t0=1.0 data-du=2.8></div></div><div class=n><span data-cnt=100 data-t0=1.0 data-du=2.8 data-suf="%">0</span></div></div></div>"""
rows=[('0231','Split 12.000 BTUs · residencial','MANUTENÇÃO VENCIDA · 214 DIAS','b-co',1.2),
      ('0874','Clínica · 6 aparelhos','PMOC VENCE 12/12','b-am',2.0),
      ('1102','Split 9.000 BTUs · residencial','HIGIENIZAÇÃO · 9 MESES','b-am',3.3),
      ('0459','Escritório · contrato anual','CONTRATO ENCERROU','b-li',4.4),
      ('1337','Cassete 36.000 · loja','ORÇAMENTO PARADO · 23 DIAS','b-co',6.3)]
S1="""<div class=k>02 · A carteira</div>
<div class=h data-d=.1>E a carteira fica <i class=g>esquecida.</i></div>
<div class=win style="margin-top:56px" data-d=.4><div class=bar><span class=d style="background:#ff5f57"></span><span class=d style="background:#febc2e"></span><span class=d style="background:#28c840"></span>&nbsp;carteira · 412 clientes<span class=sp></span><span class=co>SEM RETORNO</span></div>"""+''.join(
 f'<div class=row data-d={d} data-m=right><div class=av>{c[:2]}</div><div class=t><b>Cliente <span class=blur>Fulano</span> · {c}</b><small>{s}</small></div><span class="badge {cl}">{bd}</span></div>' for c,s,bd,cl,d in rows)+"""
<div class=row style="justify-content:center" data-d=7.0><span class=mono style="font-size:20px;color:#6b7386">ÚLTIMA CONVERSA COM ESSES CLIENTES: HÁ MESES</span></div></div>"""
S2="""<div style="text-align:center;margin-top:20px"><div class="k co">03 · A pergunta</div>
<div class=h data-d=.1>Quem chama esses clientes <i class=g>de volta?</i></div>
<div class=big data-d=.4 data-m=pop><span data-cnt=38 data-t0=.4 data-du=1.6>0</span></div>
<div class="mono am" style="font-size:28px;letter-spacing:4px" data-d=.8>CLIENTES ESPERANDO ESTA SEMANA</div>
<div class=dots style="margin:40px auto 0">"""+''.join(f'<u data-on={0.5+j*0.04:.2f}></u>' for j in range(38))+"""</div>
<div class=nota data-d=1.2>simulação · empresa fictícia</div></div>"""
MSG="Oi, Carla! Aqui é da Refrigeração Exemplo. A manutenção do seu split venceu em maio. Quer que a gente passe aí essa semana?"
S3=f"""<div class="k gr">04 · A Reativa trabalhando</div>
<div class="h md" data-d=.1>Lê, prepara e <i class=g>conversa.</i></div>
<div style="margin-top:44px" data-d=.4><div class=pipe><div data-on=1.1>CARTEIRA</div><div data-on=2.5>MENSAGEM</div><div data-on=5.0>SUA APROVAÇÃO</div><div data-on=6.2>WHATSAPP</div></div></div>
<div class="win gb" data-d=.6 data-m=up><div class=bar><span class=d style="background:#ff5f57"></span><span class=d style="background:#febc2e"></span><span class=d style="background:#28c840"></span>&nbsp;reativa · fila de hoje<span class=sp></span><span class=ok>● 12 OPORTUNIDADES</span></div>
<div class=split><div class=fila>
<div class="it gb" data-bg="#121623" data-d=1.1 data-m=left><b>Carla <span class=blur>Souza</span></b><small class=co>MANUTENÇÃO · 214 D</small></div>
<div class=it data-d=1.3 data-m=left><b>Clínica <span class=blur>Boa Vida</span></b><small class=am>PMOC · 12/12</small></div>
<div class=it data-d=1.5 data-m=left><b>Escritório <span class=blur>Lima</span></b><small class=li>CONTRATO</small></div>
<div class=it data-d=1.7 data-m=left><b>Loja <span class=blur>Centro</span></b><small class=co>ORÇAMENTO</small></div></div>
<div class=msgbox><div class="mono" style="font-size:19px;color:#7d869b">RASCUNHO · AGUARDANDO VOCÊ</div>
<div class=wa><span data-typ="{MSG}" data-t0=2.5 data-cps=40></span></div>
<div class="btn pulse" data-rgb="61,220,151" data-on=5.5><span class=a>APROVAR E ENVIAR</span><span class=b>✓✓ ENVIADO 07:03</span></div></div></div></div>"""
S4="""<div class="k gr">05 · O resultado</div>
<div class=phone data-d=.1 data-m=up><div class=ph-top><div class=av>RE</div><div><b>Refrigeração Exemplo</b><small>online</small></div></div>
<div class=chat><div class="bub me">Oi, Carla! A manutenção do seu split venceu em maio. Quer que a gente passe aí essa semana?<small>07:03 ✓✓</small></div>
<div class="bub ele" data-d=.8 data-m=pop data-v=.35>Pode sim! Quinta de manhã dá?<small style="text-align:left;color:#7d869b">07:41</small></div>
<div class="bub me" data-d=1.9 data-m=pop data-v=.35>Fechado: quinta, 8h. ✅<small>07:42 ✓✓</small></div></div></div>
<div class=won data-d=2.6 data-m=pop><u class=pulse data-rgb="61,220,151"></u>CLIENTE VOLTOU · QUI 8H</div>
<div class=nota style="text-align:center" data-d=2.8>simulação · empresa e cliente fictícios</div>"""
S5="""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=.0 data-m=pop><div class=cta>
<div class=k>[ Apresentação ao vivo · Google Meet ]</div>
<div class=h>Veja a Reativa <i class=g>funcionando.</i></div>
<div class=drow><div data-d=.5><small>QUINTA</small><b class=am>17/12</b></div><div data-d=.8><small>HORÁRIO</small><b class=cy>19H30</b></div><div data-d=1.1><small>INSCRIÇÃO</small><b class=gr>SEM CUSTO</b></div></div>
<div class=pill data-d=1.6 data-m=pop>Inscreva-se · link na bio →</div></div></div>
<div class=mq data-d=.3><span class=mq-in>"""+('<span>CLIMATIZAÇÃO</span><em>◆</em><span>OFICINAS</span><em>◆</em><span>ESTÉTICA</span><em>◆</em><span>POUSADAS</span><em>◆</em><span>ENERGIA SOLAR</span><em>◆</em>'*4)+"""</span></div>"""
JS="""function anim(t){const m=document.querySelector('.mq-in');if(m)m.parentElement.style.transform='translateX('+(-(t*90)%900)+'px)';}"""
CENAS=[dict(t=0,html=S0,tr='fade'),
 dict(t='Enquanto isso',html=S1,tr='wipe',sfx='entrada_reveal'),
 dict(t='Quem chama',html=S2,tr='zoom',sfx='entrada_glitch'),
 dict(t='A Reativa lê',html=S3,tr='push',sfx='meio_swish'),
 dict(t='WhatsApp E',html=S4,tr='iris',sfx='entrada_tambor'),
 dict(t='ao vivo quinta',html=S5,tr='flash',sfx='impacto_titulo')]
EV=[(0,'impacto_titulo',.1,.45),(0,'contador',1.0,.25),(2,'contador',.4,.35),(3,'digitacao_etiqueta',2.5,.35),(3,'pop_card',5.5,.5),
    (4,'meio_bolha',.8,.5),(4,'meio_bolha',1.9,.45),(4,'fecho_sucesso',2.6,.5),(5,'chime_cta',1.6,.55)]
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='previa':
        fs,c=fazer('AoVivo_AltaTemporada',VOZ,CENAS,extra_css=EXTRA_CSS,js=JS,troca={'P-MOC':'PMOC'},
                   previa=[(0,4.0),(1,7.2),(2,2.2),(3,6.0),(4,3.2),(5,2.6)])
        print([str(f) for f in fs]);print([round(x['t'],2) for x in c])
    else:
        fazer('AoVivo_AltaTemporada',VOZ,CENAS,ev_extra=EV,trilha=TRILHA,extra_css=EXTRA_CSS,js=JS,troca={'P-MOC':'PMOC'})
