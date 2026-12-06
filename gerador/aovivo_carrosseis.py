"""08/12 e 09/12 sem preço: tudo leva para a inscrição da Reativa ao vivo (17/12, 19h30). Decisão do Otto em 06/12."""
from base import slide, num, chk
from semana import T, bloco

MOCK = """<style>.mk{background:rgba(20,22,32,.9);border:1px solid rgba(255,255,255,.12);border-radius:24px;padding:26px 28px;display:flex;flex-direction:column;gap:16px;box-shadow:0 30px 70px rgba(0,0,0,.5),0 0 60px rgba(67,223,175,.18)}
.mk .hd{display:flex;align-items:center;gap:12px;font:500 19px 'JetBrains Mono';letter-spacing:2px;color:#aeb2c0}.mk .hd i{width:12px;height:12px;border-radius:50%;background:#43DFAF;box-shadow:0 0 12px #43DFAF}.mk .hd u{margin-left:auto;text-decoration:none;color:#43DFAF}
.mk .cl{display:flex;align-items:center;gap:16px;padding:16px 20px;border-radius:16px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1)}
.mk .cl b{font:600 27px 'DM Sans'}.mk .cl small{display:block;font:500 16px 'JetBrains Mono';letter-spacing:1.5px;color:#F1BF79;margin-top:3px}.mk .cl em{margin-left:auto;font:500 16px 'JetBrains Mono';font-style:normal;padding:7px 12px;border-radius:30px;background:rgba(67,223,175,.16);color:#43DFAF}
.mk .bal{max-width:80%;padding:16px 20px;border-radius:20px;font:400 26px/1.32 'DM Sans'}.mk .out{align-self:flex-end;background:#0f5c49}.mk .in{align-self:flex-start;background:rgba(255,255,255,.1)}
.mk .nt{font:500 15px 'JetBrains Mono';color:#8d909c}</style>"""

def mock():
    return MOCK + '''<div class=mk><div class=hd><i></i>REATIVA · CONVERSAS<u>AO VIVO</u></div>
<div class=cl><div><b>Cliente Fulano · split 12k</b><small>MANUTENÇÃO VENCIDA · 214 DIAS</small></div><em>enviado 07:03</em></div>
<div class="bal out">Oi, Carla! A manutenção do seu split venceu em maio. Quer que a gente passe aí essa semana?</div>
<div class="bal in">Pode sim! Quinta de manhã dá?</div><div class=nt>Tela de demonstração. Empresa, nomes e números fictícios.</div></div>'''

def cta_live(foot):
    return slide(6, T, '''<div class=k>— Reativa ao vivo</div><h2>Garanta o seu <i>lugar.</i></h2>
<p>Quinta, 17 de dezembro, às 19h30. Online, pelo Google Meet. O link da sala chega no seu e-mail e no WhatsApp.</p>
<div class=pill style="font-size:42px;padding:22px 40px;letter-spacing:3px">Inscrição pelo link da bio</div>
<p style="font-size:30px;color:#9a9ca8">materiais.dedikaria.com.br/reativa</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))

AOVIVO = [
 slide(1, T, f'''<div class=k>— Reativa ao vivo · 17/12 · 19h30</div><h1 style="font-size:84px">Seus clientes antigos<br><i>de volta.</i></h1>
<p>Uma hora, online, com a Reativa funcionando. <b>Inscrição aberta.</b></p>{mock()}''', capa=True),
 slide(2, T, bloco('A conta que ninguém faz', 'Receita parada<br><i>na sua carteira.</i>', [
   num(1, 'Manutenção vencida', 'o cliente só liga quando quebra'),
   num(2, 'Retorno esquecido', 'ninguém lembrou de chamar de volta'),
   num(3, 'Orçamento parado', 'pediu preço e sumiu')])),
 slide(3, T, bloco('Como a Reativa trabalha', 'Da planilha<br><i>ao WhatsApp.</i>', [
   chk('A carteira entra', 'por planilha, sem trocar de sistema'),
   chk('As oportunidades aparecem', 'quem está vencendo, parado ou esquecido'),
   chk('Você aprova e a conversa começa', 'nada sai sem o seu ok')])),
 slide(4, T, bloco('Na apresentação', 'Uma hora.<br><i>A Reativa funcionando.</i>', [
   num(1, 'Quanto da sua carteira está parado', 'a conta feita ao vivo'),
   num(2, 'O sistema com telas reais', 'da planilha à conversa no WhatsApp'),
   num(3, 'Perguntas ao vivo', 'e, no final, as condições de cliente fundador')])),
 slide(5, T, bloco('Para quem é', 'Todo negócio que<br><i>vive de retorno.</i>', [
   chk('Climatização', 'manutenção, higienização e PMOC'),
   chk('Oficinas', 'revisão e orçamento parado'),
   chk('Estética, pousadas, energia solar', 'e todo serviço com cliente que volta')])),
 cta_live('Envie para o seu sócio'),
]

CLIMA_5 = slide(5, T, bloco('Ao vivo · 17/12', 'Veja a Reativa<br><i>funcionando.</i>', [
   chk('Quinta, 17/12, às 19h30', 'online, pelo Google Meet'),
   chk('Com telas reais', 'da carteira à conversa no WhatsApp'),
   chk('Condições de fundador ao vivo', 'apresentadas no final, com vagas reais')]))
CLIMA_6 = cta_live('Envie para quem cuida da agenda')
