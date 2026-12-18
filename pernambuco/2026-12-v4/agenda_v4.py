#!/usr/bin/env python3
# Agenda 18 a 31/12/2026 (padrão v4: fotos Gemini, trilha e efeitos novos, sem narração).
# 1 reels ou carrossel + 1 story por dia. Baixa as mídias do GitHub para /midia/ig e grava a agenda (com backup). Rodar de novo não duplica.
import json, datetime, shutil, urllib.request, os, sys
B = '/opt/instagram-pernambuco/'; U = 'https://pernambucolocadora.com.br/midia/ig/'
RAW = sys.argv[1]
MID = None
for raiz in ('/var/www', '/opt', '/srv'):
    for d, _, fs in os.walk(raiz):
        if 'p03_aeroporto_45.mp4' in fs and d.rstrip('/').endswith('midia/ig'): MID = d.rstrip('/') + '/'; break
    if MID: break
if not MID: sys.exit('pasta /midia/ig não encontrada; nada foi alterado')

W = 'WhatsApp (81) 99633-2862'; S = 'pernambucolocadora.com.br'
IA = '\n\nImagens ilustrativas geradas por IA.'
HT = '\n\n#aluguelDeCarros #Recife #Pernambuco #PortoDeGalinhas #ViagemNordeste #PernambucoRentACar'
def utc(d, hm):
    h, m = map(int, hm.split(':')); return (datetime.datetime(2026, 12, d, h, m) + datetime.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M:00Z')

L = {
 'r01_pov_recife': f"POV: você chegou no Recife e o carro já tá te esperando ✈️🚗\n\nDo aeroporto pra beira-mar de Boa Viagem, e em cerca de uma hora você tá em Porto de Galinhas.\n\n✔ Retirada em Boa Viagem, pertinho do aeroporto\n✔ Frota revisada\n✔ Pix ou cartão\n\nReserve: {W} ou {S}",
 'c01_praias': f"3 praias pra ir de carro saindo do Recife 🏖️ Salva pra montar seu fim de semana!\n\n📍 Porto de Galinhas · cerca de 60 km\n📍 Carneiros · cerca de 110 km\n📍 Maragogi · cerca de 130 km\n\nQual vai ser a sua? Comenta aqui 👇\n\nReserve: {W}",
 'r02_olinda': f"Domingo em Olinda, no seu tempo ☀️\n\nLadeiras e casarões, o mirante do Alto da Sé e uma tapioca no fim da tarde. Sem depender de ninguém.\n\nReserve: {W} ou {S}",
 'r03_checklist': f"Checklist antes de pegar a estrada ✅ Salva e manda pra quem vai viajar com você!\n\n☑ CNH dentro da validade\n☑ Documentos à mão\n☑ Fotos do carro na retirada\n☑ Roteiro definido\n☑ Protetor solar e água\n☑ Sair cedo e fugir do trânsito\n\nSó falta o carro: {W}",
 'c02_natal_dicas': f"Natal na estrada: 4 dicas pra viajar tranquilo 🎄🚗\n\n1. Saia cedo e fuja do trânsito da véspera\n2. Documentos à mão\n3. Presentes no porta-malas, nada solto no banco\n4. Reserve antes: a frota de fim de ano acaba\n\nReserve: {W}",
 'r04_natal_urgencia': f"Ainda dá tempo pro Natal 🎄\n\nFamília chegando, presentes no porta-malas e um carro revisado te esperando. A frota de fim de ano tá acabando, então garante o seu agora.\n\nChama no {W}",
 'r05_feliz_natal': "Feliz Natal! 🎄✨\n\nQue o seu Natal tenha estrada boa, gente querida e muita história pra contar. Da família Pernambuco Rent a Car para a sua.",
 'c03_pos_natal': f"Pós-Natal: 3 bate-voltas saindo do Recife 🚗\n\n📍 Olinda · a 20 minutos\n📍 Porto de Galinhas · cerca de 1 hora\n📍 Carneiros · menos de 2 horas\n\nAproveita o feriado e vai no seu tempo. Reserve: {W}",
 'r06_carneiros': f"Já foi nos Carneiros? ⛪🌴\n\nÁgua calma e morna, coqueiral, a igrejinha e passeio de catamarã, a cerca de 110 km do Recife. Sábado perfeito pra ir de carro.\n\nReserve: {W} ou {S}",
 'c04_onde_virada': f"Onde ver a virada em Pernambuco 🎆\n\n📍 Praia de Boa Viagem · fogos na beira-mar\n📍 Porto de Galinhas · vá cedo e volte no seu tempo\n📍 Recife Antigo · clima de festa no Marco Zero\n\nE pra chegar sem estresse, vá de carro. Reserve: {W}",
 'r07_reveillon': f"Virada em Pernambuco? Vá de carro 🎆🚗\n\nSem transfer lotado, no seu horário e voltando quando quiser. Garante já o carro da virada.\n\nReserve: {W} ou {S}",
 'c05_checklist_virada': f"Checklist da virada na estrada ✅ Salva esse post!\n\n🧳 Na mala: roupa branca, protetor e chapéu, carregador\n🚗 No carro: tanque cheio, rota e estacionamento, quem dirige na volta\n📋 Na reserva: data e horário, condutor adicional, devolução combinada\n\nReserve: {W}",
 'r08_falta_um_dia': f"Falta 1 dia pra 2027! ⏳\n\nMala pronta? Roteiro feito? Carro garantido? Ainda dá tempo.\n\nChama agora no {W}",
 'r09_feliz_2027': "Feliz Ano Novo! 🎆\n\nObrigado por cada quilômetro com a gente em 2026. Que 2027 venha com muita estrada boa. Nos vemos em 2027!",
}
NS = {'c01_praias': 5, 'c02_natal_dicas': 6, 'c03_pos_natal': 5, 'c04_onde_virada': 5, 'c05_checklist_virada': 5}
PLANO = [(18, '18:30', 'r01_pov_recife'), (19, '11:30', 'c01_praias'), (20, '11:30', 'r02_olinda'), (21, '11:30', 'r03_checklist'),
         (22, '11:30', 'c02_natal_dicas'), (23, '11:30', 'r04_natal_urgencia'), (24, '18:00', 'r05_feliz_natal'), (25, '11:30', 'c03_pos_natal'),
         (26, '11:30', 'r06_carneiros'), (27, '11:30', 'c04_onde_virada'), (28, '11:30', 'r07_reveillon'), (29, '11:30', 'c05_checklist_virada'),
         (30, '11:30', 'r08_falta_um_dia'), (31, '11:30', 'r09_feliz_2027')]

arqs = []
for d, hm, n in PLANO:
    arqs += [f'{n}_{i}.jpg' for i in range(1, NS[n] + 1)] + [f'{n}_story_916.mp4'] if n in NS else [f'{n}_916.mp4']
for a in arqs:
    dst = MID + 'v4_' + a
    if not os.path.exists(dst) or os.path.getsize(dst) < 20000:
        urllib.request.urlretrieve(RAW + a, dst + '.tmp'); os.replace(dst + '.tmp', dst)
    os.chmod(dst, 0o644)
    st = urllib.request.urlopen(urllib.request.Request(U + 'v4_' + a, method='HEAD'), timeout=20).status
    if st != 200: sys.exit('mídia não acessível: ' + a)
print('mídias ok:', len(arqs))

ag = json.load(open(B + 'agenda.json'))
shutil.copy(B + 'agenda.json', B + 'agenda.json.bak_v4_' + datetime.datetime.now().strftime('%Y%m%d%H%M'))
ag = [i for i in ag if not i['id'].endswith('-v4')]
agora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
novos = []
for d, hm, n in PLANO:
    leg = L[n] + IA + HT
    if n in NS:
        feed = {'tipo': 'carrossel', 'midias': [U + f'v4_{n}_{i}.jpg' for i in range(1, NS[n] + 1)]}
        story = U + f'v4_{n}_story_916.mp4'; shm = '12:30' if hm == '11:30' else hm
    else:
        feed = {'tipo': 'reels', 'midias': [U + f'v4_{n}_916.mp4']}
        story = U + f'v4_{n}_916.mp4'; shm = '12:30' if hm == '11:30' else hm
    novos.append({'id': f'{d:02d}-{hm.replace(":","")}-{feed["tipo"]}-v4', 'tipo': feed['tipo'], 'titulo': f'v4 · {n}', 'midias': feed['midias'],
                  'legenda': leg, 'publicar_em': utc(d, hm), 'status': 'aprovado'})
    novos.append({'id': f'{d:02d}-{shm.replace(":","")}-story-v4', 'tipo': 'story', 'titulo': f'Story v4 · {n}', 'midias': [story],
                  'legenda': '', 'publicar_em': utc(d, shm), 'status': 'aprovado'})
novos = [x for x in novos if x['publicar_em'] > agora]
ag += novos; ag.sort(key=lambda x: x['publicar_em'])
json.dump(ag, open(B + 'agenda.json.tmp', 'w'), ensure_ascii=False, indent=1); os.replace(B + 'agenda.json.tmp', B + 'agenda.json')
for x in novos: print('agendado', x['publicar_em'], x['tipo'], len(x['midias']))
print('total na agenda', len(ag))
