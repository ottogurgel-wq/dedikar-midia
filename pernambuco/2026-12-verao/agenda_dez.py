#!/usr/bin/env python3
# Adiciona à agenda.json os itens de 01 a 14/12/2026 (vídeos v3) e troca o lembrete de desafixar de 30/11 23h para 01/12 11h45.
import json, datetime, shutil
B = '/opt/instagram-pernambuco/'; U = 'https://pernambucolocadora.com.br/midia/ig/'
S = 'pernambucolocadora.com.br'; W = 'WhatsApp (81) 99633-2862'
HT = '\n\n#aluguelDeCarros #Recife #PortoDeGalinhas #Pernambuco #ViagemNordeste #PernambucoRentACar #Verao'
MUS = ' | VIDEO: ao postar, adicione uma musica em alta pelo Audio do Instagram'
def utc(d, hm):
    h, m = map(int, hm.split(':')); return (datetime.datetime(2026, 12, d, h, m) + datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M:00Z')
POSTS = [
 (1, '11:30', 'feed', '10 · Chegou o verão: bora pra estrada (NOVO FIXO)', 'p01_verao_chegou',
  f"Chegou o verão ☀️🚗\n\nNatal, Réveillon, férias de janeiro… é tempo de pegar a estrada. Reservando antes, você escolhe o carro e a data com tranquilidade.\n\n✔ Retirada em Boa Viagem, perto do aeroporto\n✔ Pagamento no Pix ou no cartão\n✔ Reservas pelo site com mínimo de 3 diárias\n\nGaranta o seu: {S} (link na bio) ou {W}"),
 (2, '18:00', 'reels', 'R4 · Reels: roteiro de verão, 3 praias saindo do Recife', 'p02_reels_roteiro_verao',
  f"3 praias pra ir de carro saindo do Recife 🏖️ Salva pra montar seu roteiro!\n\n📍 Porto de Galinhas · cerca de 60 km\n📍 Carneiros · cerca de 110 km\n📍 Maragogi · cerca de 130 km\n\nQual delas entra no seu verão? Comenta aqui 👇\n\nReserve: {S} ou {W}"),
 (4, '11:30', 'feed', '11 · Chegou em Recife? Do avião pro volante', 'p03_aeroporto',
  f"Chegou em Recife? Do avião pro volante, sem complicação ✈️🚗\n\nRetire seu carro em Boa Viagem, pertinho do aeroporto, com a frota revisada e atendimento direto no WhatsApp.\n\nReserve antes de embarcar: {S} ou {W}"),
 (7, '11:30', 'feed', '12 · Assistência 24h: na estrada você nunca está sozinho', 'p04_assistencia_24h',
  f"Na estrada, você nunca está sozinho 🛣️\n\nCliente Pernambuco Rent a Car conta com assistência 24 horas e manutenção no (81) 99971-0020. Frota revisada e manutenção em dia para você viajar tranquilo.\n\nReserve: {S} ou {W}"),
 (9, '18:00', 'reels', 'R5 · Reels: checklist antes de pegar a estrada', 'p05_reels_checklist',
  f"Checklist de férias antes de pegar a estrada ✅ Salva e manda pra quem vai viajar com você!\n\n☑ CNH dentro da validade\n☑ Documentos à mão\n☑ Condutor adicional cadastrado\n☑ Fotos do carro na retirada\n☑ Roteiro e paradas definidos\n☑ Protetor solar e água\n☑ Sair cedo e fugir do trânsito\n\nSó falta o carro: {S} ou {W}"),
 (11, '11:30', 'feed', '13 · Reserve pelo site em 3 passos', 'p06_site_3_passos',
  f"Reservar seu carro leva 3 passos 📲\n\n1️⃣ Escolha local e datas\n2️⃣ Escolha o carro\n3️⃣ Pague no Pix ou no cartão\n\nReservas pelo site com mínimo de 3 diárias. Prefere conversar? Chama a gente no WhatsApp.\n\n{S} (link na bio) · {W}"),
 (14, '11:30', 'feed', '14 · Natal e Réveillon na estrada', 'p07_natal_reveillon',
  f"Natal e Réveillon na estrada, com a família 🎄🎆\n\nPlaneje a viagem de fim de ano com antecedência: reserve agora e retire em Boa Viagem, pertinho do aeroporto.\n\n{S} · {W}"),
]
ag = json.load(open(B + 'agenda.json'))
shutil.copy(B + 'agenda.json', B + 'agenda.json.bak_20261129')
ag = [i for i in ag if not (i['tipo'] == 'lembrete' and 'desafixar' in i['titulo'] and i['publicar_em'].startswith('2026-12-01T02'))]
ag = [i for i in ag if not i['id'].endswith('-dez')]
n = 0
for d, hm, tipo, tit, arq, leg in POSTS:
    it = {'id': f'{d:02d}-{hm.replace(":","")}-{tipo}-dez', 'tipo': tipo, 'titulo': tit + MUS, 'midias': [U + arq + ('_916' if tipo == 'reels' else '_45') + '.mp4'],
          'legenda': leg + HT, 'publicar_em': utc(d, hm), 'status': 'aprovado'}
    if tipo == 'reels': it['capa'] = U + arq + '_capa.jpg'
    ag.append(it); n += 1
    # story do dia: versão 9:16 da peça (no dia de Reels, o próprio Reels, no mesmo horário)
    shm = hm if tipo == 'reels' else '12:30'
    ag.append({'id': f'{d:02d}-{shm.replace(":","")}-story-dez', 'tipo': 'story', 'titulo': f'Story {d:02d}/12 {shm} (versão vertical do post do dia)' + MUS,
               'midias': [U + arq + '_916.mp4'], 'legenda': '', 'publicar_em': utc(d, shm), 'status': 'aprovado'}); n += 1
ag.append({'id': '01-1145-lembrete-dez', 'tipo': 'lembrete', 'titulo': 'desafixar os posts da Black e fixar o post "Chegou o verão" no topo do perfil',
           'midias': [], 'legenda': 'Toque nos 3 pontinhos de cada post da Black e em "Desafixar"; depois, no post novo, "Fixar no perfil".', 'publicar_em': utc(1, '11:45'), 'status': 'aprovado'}); n += 1
ag.sort(key=lambda x: x['publicar_em'])
json.dump(ag, open(B + 'agenda.json', 'w'), ensure_ascii=False, indent=1)
print('adicionados', n, 'total', len(ag), 'ultimo', max(i['publicar_em'] for i in ag))
