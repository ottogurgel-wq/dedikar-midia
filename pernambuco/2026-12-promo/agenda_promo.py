#!/usr/bin/env python3
# Promoção relâmpago 10 a 20/12/2026: baixa os vídeos para /midia/ig e reprograma a agenda do Instagram.
# Troca o feed/story de 11/12 (site 3 passos) e de 14/12 (Natal) pela promoção, move o Natal para 16/12
# e põe 1 story por dia até 19/12. Faz backup da agenda antes. Rodar de novo não duplica nada.
import json, datetime, shutil, urllib.request, os, sys
B = '/opt/instagram-pernambuco/'; U = 'https://pernambucolocadora.com.br/midia/ig/'
RAW = sys.argv[1]   # base raw do GitHub (commit fixo) com os vídeos
MID = None
for raiz in ('/var/www', '/opt', '/srv'):
    for d, _, fs in os.walk(raiz):
        if 'p03_aeroporto_45.mp4' in fs and d.rstrip('/').endswith('midia/ig'): MID = d.rstrip('/') + '/'; break
    if MID: break
W = 'WhatsApp (81) 99633-2862'
HT = '\n\n#aluguelDeCarros #Recife #PortoDeGalinhas #Pernambuco #PromocaoRelampago #PernambucoRentACar'
REG = '\n\nPromoção para locações com devolução até 20/12/2026, conforme disponibilidade da frota.'
VIDS = [f'{n}_{f}.mp4' for n in ('q1_promo_relampago', 'q2_ultima_hora', 'q3_ultimos_dias') for f in ('45', '916')]

def utc(d, hm):
    h, m = map(int, hm.split(':')); return (datetime.datetime(2026, 12, d, h, m) + datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M:00Z')

# 1) vídeos
if not MID:
    sys.exit('pasta /midia/ig não encontrada; nada foi alterado')
for v in VIDS:
    dst = MID + v
    if not os.path.exists(dst) or os.path.getsize(dst) < 100000:
        urllib.request.urlretrieve(RAW + v, dst + '.tmp'); os.replace(dst + '.tmp', dst)
    os.chmod(dst, 0o644)
    r = urllib.request.urlopen(urllib.request.Request(U + v, method='HEAD'), timeout=20)
    print('video', v, r.status, os.path.getsize(dst))

# 2) agenda
ag = json.load(open(B + 'agenda.json'))
shutil.copy(B + 'agenda.json', B + 'agenda.json.bak_promo_' + datetime.datetime.now().strftime('%Y%m%d%H%M'))
tirar = {'11-1130-feed-dez', '11-1230-story-dez', '14-1130-feed-dez', '14-1230-story-dez'}
ag = [i for i in ag if i['id'] not in tirar and not i['id'].endswith('-promo')]

L1 = ("PROMOÇÃO RELÂMPAGO 🚨🚗\n\nEstamos com carros prontos para sair e preço especial na diária para quem retirar nesta semana "
      "e devolver até 20/12.\n\n✔ Retirada em Boa Viagem, pertinho do aeroporto\n✔ Pague no Pix ou no cartão\n✔ Frota limitada para a promoção\n\n"
      f"Chama agora no {W} e garanta o seu antes que acabe.")
L2 = ("Viagem de última hora? A gente resolve 😎\n\nPraia no fim de semana, família chegando para o Natal, carro reserva para o trabalho: "
      "nesta semana tem preço especial para locações com devolução até 20/12.\n\n"
      f"Fale agora com a gente no {W}. Frota limitada para a promoção.")
L3 = ("ÚLTIMOS DIAS ⏰\n\nA promoção acaba dia 20/12. Ainda dá tempo de pegar seu carro com preço especial na diária, "
      "com retirada em Boa Viagem e devolução até 20/12.\n\n"
      f"Não deixa pra depois: chama agora no {W}.")
NATAL = ("Natal e Réveillon na estrada, com a família 🎄🎆\n\nPlaneje a viagem de fim de ano com antecedência: reserve agora e retire em Boa Viagem, "
         f"pertinho do aeroporto.\n\npernambucolocadora.com.br · {W}"
         "\n\n#aluguelDeCarros #Recife #PortoDeGalinhas #Pernambuco #ViagemNordeste #PernambucoRentACar #Verao")
MUS = ' | VIDEO: ao postar, adicione uma musica em alta pelo Audio do Instagram'
it = lambda d, hm, tipo, tit, arq, leg: {'id': f'{d:02d}-{hm.replace(":","")}-{tipo}-promo', 'tipo': tipo, 'titulo': tit + MUS,
     'midias': [U + arq], 'legenda': leg, 'publicar_em': utc(d, hm), 'status': 'aprovado'}
novos = [
  it(10, '18:00', 'feed',  'P1 · Promoção relâmpago (devolução até 20/12)', 'q1_promo_relampago_45.mp4', L1 + REG + HT),
  it(10, '18:00', 'story', 'Story promoção relâmpago', 'q1_promo_relampago_916.mp4', ''),
  it(11, '11:30', 'feed',  'P2 · Viagem de última hora? (promoção até 20/12)', 'q2_ultima_hora_45.mp4', L2 + REG + HT),
  it(11, '12:30', 'story', 'Story última hora', 'q2_ultima_hora_916.mp4', ''),
  it(12, '10:00', 'story', 'Story promoção relâmpago', 'q1_promo_relampago_916.mp4', ''),
  it(13, '10:00', 'story', 'Story última hora', 'q2_ultima_hora_916.mp4', ''),
  it(14, '11:30', 'feed',  'P3 · Últimos dias da promoção (até 20/12)', 'q3_ultimos_dias_45.mp4', L3 + REG + HT),
  it(14, '12:30', 'story', 'Story últimos dias', 'q3_ultimos_dias_916.mp4', ''),
  it(15, '12:30', 'story', 'Story últimos dias', 'q3_ultimos_dias_916.mp4', ''),
  it(16, '11:30', 'feed',  '14 · Natal e Réveillon na estrada (movido de 14/12)', 'p07_natal_reveillon_45.mp4', NATAL),
  it(16, '12:30', 'story', 'Story promoção relâmpago', 'q1_promo_relampago_916.mp4', ''),
  it(17, '12:30', 'story', 'Story última hora', 'q2_ultima_hora_916.mp4', ''),
  it(18, '12:30', 'story', 'Story últimos dias', 'q3_ultimos_dias_916.mp4', ''),
  it(19, '10:00', 'story', 'Story últimos dias (véspera do fim)', 'q3_ultimos_dias_916.mp4', ''),
]
agora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
novos = [n for n in novos if n['publicar_em'] > agora]
ag += novos; ag.sort(key=lambda x: x['publicar_em'])
json.dump(ag, open(B + 'agenda.json.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(B + 'agenda.json.tmp', B + 'agenda.json')
for n in novos: print('agendado', n['publicar_em'], n['tipo'], n['midias'][0].rsplit('/', 1)[1])
print('total na agenda', len(ag))
