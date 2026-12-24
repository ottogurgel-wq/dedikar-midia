"""CTA a partir de 24/12/2026 (decisão do Otto): sem preço, sem a palavra diagnóstico.
Convite para uma reunião sem custo para conhecer os produtos e serviços da Dedikar."""
from base import slide
from semana import T

PILL = 'Agende uma reunião · link na bio'


def cta_car(h2, texto, foot, k='Agende uma reunião', i=6, tot=None):
    return slide(i, tot or T, f'''<div class=k>— {k}</div><h2>{h2}</h2>
<p>{texto}</p>
<div class=pill style="font-size:40px;padding:22px 40px;letter-spacing:2px">{PILL}</div>
<p style="font-size:30px;color:#9a9ca8">Uma conversa de 45 minutos, sem custo, para conhecer o que a Dedikar faz.</p>''', foot=('@dedikar.ia · dedikaria.com.br', foot))


def cta_reel(h='Comece 2027 <i class=g>pelo certo.</i>', k='[ Agende uma reunião ]'):
    return f"""<div class="gb" data-bg="#0d1018" style="border-radius:40px" data-d=0 data-m=pop><div class=of>
<div class=k>{k}</div><div class=h style="margin-bottom:30px">{h}</div>
<div class=dp data-d=.3>Uma conversa de <b>45 minutos</b>, sem custo,<br>para conhecer o que a Dedikar faz.</div>
<div class=pill data-d=1.0 data-m=pop style="font-size:34px">{PILL}</div></div></div>"""
