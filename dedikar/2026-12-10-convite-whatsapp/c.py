import asyncio, pathlib, sys
sys.path.insert(0,'/home/claude/dedikar-midia/gerador')
from base import FONTS
G='/home/claude/dedikar-midia/gerador/'
H=f"""<!doctype html><html><head><meta charset=utf-8><style>{FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:radial-gradient(ellipse 800px 600px at 90% 0%,rgba(56,217,236,.16),transparent 70%),radial-gradient(ellipse 800px 700px at 0% 100%,rgba(180,140,255,.14),transparent 70%),#07080d;color:#f6f4ee;font-family:'DM Sans';position:relative;overflow:hidden;font-variant-numeric:lining-nums}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.03) 1px,transparent 1px);background-size:60px 60px}}
.w{{position:absolute;inset:0;padding:64px 70px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center}}
.br{{display:flex;align-items:center;gap:16px;font:600 40px 'Cormorant Garamond'}}.br b{{color:#38d9ec;font-weight:600}}
.tile{{width:60px;height:60px;background:#fff;border-radius:15px;display:flex;align-items:center;justify-content:center}}.tile img{{width:50px}}
.live{{font:700 21px 'JetBrains Mono';letter-spacing:2px;color:#cfd6e6;border:1px solid rgba(255,255,255,.16);border-radius:40px;padding:11px 20px;display:flex;gap:12px;align-items:center}}.live u{{width:12px;height:12px;border-radius:50%;background:#ff5d5d}}
.k{{font:700 23px 'JetBrains Mono';letter-spacing:4px;color:#38d9ec;margin-top:36px}}
h1{{font:600 96px/1.0 'Cormorant Garamond';margin-top:16px;letter-spacing:-1px}}
h1 i,.g{{font-style:italic;background:linear-gradient(100deg,#38d9ec,#7aa2ff 45%,#b48cff 75%,#e08cff);-webkit-background-clip:text;background-clip:text;color:transparent}}
p{{font:400 30px/1.38 'DM Sans';color:#d6d7de;margin-top:20px}}p b{{color:#fff}}
.flow{{display:grid;grid-template-columns:1fr 40px 1fr 40px 1fr;align-items:center;margin-top:34px}}
.st{{background:#10131d;border:1px solid rgba(255,255,255,.1);border-radius:20px;padding:20px 18px;height:150px}}
.st small{{display:block;font:700 16px 'JetBrains Mono';letter-spacing:2px;color:#7d869b;margin-bottom:10px}}.st b{{font:700 24px/1.25 'DM Sans'}}
.st em{{display:inline-block;margin-top:10px;font:700 15px 'JetBrains Mono';font-style:normal;padding:6px 10px;border-radius:10px}}
.ar{{text-align:center;color:#38d9ec;font-size:30px}}
.ev{{margin-top:34px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}}
.ev div{{border-radius:20px;background:#10131d;border:1px solid rgba(255,255,255,.1);padding:18px 20px}}.ev small{{display:block;font:700 16px 'JetBrains Mono';letter-spacing:2px;color:#7d869b}}.ev b{{font:700 40px 'JetBrains Mono'}}
.pill{{margin-top:24px;border-radius:24px;padding:24px 30px;background:linear-gradient(100deg,#38d9ec,#7aa2ff,#b48cff,#e08cff);color:#07080d;font:700 33px 'DM Sans';display:flex;justify-content:space-between;align-items:center}}.pill span{{font:700 22px 'JetBrains Mono'}}
.seg{{margin-top:14px;font:600 19px 'JetBrains Mono';letter-spacing:2px;color:#8a93a8;text-align:center}}
.sol{{margin-top:auto;border-top:1px solid rgba(255,255,255,.12);padding-top:26px}}
.sol .t{{font:700 19px 'JetBrains Mono';letter-spacing:3px;color:#b48cff;margin-bottom:14px}}
.hub{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}}.hub div{{padding:12px 16px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}}.hub b{{display:block;font:700 21px 'DM Sans'}}.hub small{{font:500 18px 'DM Sans';color:#9aa3b5}}
.chips{{display:flex;flex-wrap:wrap;gap:10px}}.chips span{{font:600 22px 'DM Sans';padding:10px 16px;border-radius:14px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}}
.ft{{display:flex;justify-content:space-between;margin-top:20px;font:700 23px 'JetBrains Mono';color:#38d9ec}}.ft span:nth-child(2){{color:#9aa3b5}}
</style></head><body><div class=grid></div><div class=w>
<div class=top><div class=br><div class=tile><img src="{G}logo.png"></div>Dedikar <b>IA</b></div><div class=live><u></u>AO VIVO · 17/12</div></div>
<div class=k>[ REATIVA AO VIVO · APRESENTAÇÃO ONLINE ]</div>
<h1>Seus clientes antigos <i>de volta.</i></h1>
<p>Veja funcionando o sistema que encontra na sua carteira <b>quem está com manutenção, revisão ou contrato vencido</b> e chama cada um no WhatsApp, com a sua aprovação.</p>
<div class=flow>
<div class=st><small>1 · CARTEIRA</small><b>Lê a sua lista de clientes</b><br><em style="background:rgba(255,122,107,.14);color:#ff7a6b">MANUTENÇÃO VENCIDA</em></div><div class=ar>→</div>
<div class=st><small>2 · MENSAGEM</small><b>Prepara o contato certo</b><br><em style="background:rgba(255,181,71,.14);color:#ffb547">VOCÊ APROVA</em></div><div class=ar>→</div>
<div class=st><small>3 · RESPOSTA</small><b>O cliente volta a agendar</b><br><em style="background:rgba(61,220,151,.14);color:#3ddc97">CLIENTE VOLTOU</em></div></div>
<div class=ev><div><small>QUINTA</small><b style="color:#ffb547">17/12</b></div><div><small>HORÁRIO</small><b style="color:#38d9ec">19H30</b></div><div><small>INSCRIÇÃO</small><b style="color:#3ddc97;font-size:34px">SEM CUSTO</b></div></div>
<div class=pill>Inscreva-se pelo link da mensagem<span>↓</span></div>
<div class=seg>CLIMATIZAÇÃO · OFICINAS · ESTÉTICA · POUSADAS · ENERGIA SOLAR</div>
<div class=sol><div class=t>CONHEÇA A DEDIKAR · HUB DE SOLUÇÕES</div><div class=hub>
<div><b>Dedikar Comercial</b><small>Vender mais</small></div><div><b>Dedikar Reativa</b><small>Recuperar clientes</small></div><div><b>Dedikar Gestão</b><small>Controlar o negócio</small></div>
<div><b>Dedikar Intelligence</b><small>Automatizar com IA</small></div><div><b>Transformação Inteligente</b><small>Evoluir a empresa</small></div><div><b>Dedikar Educação</b><small>Gestão escolar</small></div></div>
<div class=ft><span>dedikaria.com.br</span><span>Links na mensagem ↓</span><span>@dedikar.ia</span></div></div>
</div></body></html>"""
pathlib.Path('c.html').write_text(H)
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        await pg.goto(pathlib.Path('c.html').resolve().as_uri());await pg.wait_for_timeout(600)
        await pg.screenshot(path='Convite_Reativa_ao_vivo.png');await b.close()
asyncio.run(m())
