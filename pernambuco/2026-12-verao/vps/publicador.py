#!/usr/bin/env python3
# Publicador automático do Instagram @pernambucorent (roda no cron da VPS da Auto Rental a cada 5 min).
# Lê agenda.json, publica o que venceu (feed, carrossel, reels, story; vídeo ou imagem) pela API oficial do Instagram
# (Instagram API com login do Instagram, graph.instagram.com — não precisa de Facebook)
# e avisa no WhatsApp (Evolution API da própria VPS). Lembretes (ex.: fixar post) só mandam o aviso.
import json, os, sys, time, urllib.request, urllib.parse, datetime, traceback

B = '/opt/instagram-pernambuco'
AG = B + '/agenda.json'
LOG = B + '/publicador.log'

def env():
    d = {}
    for ln in open(B + '/keys.env'):
        k, _, v = ln.strip().partition('=')
        if k and not k.startswith('#'):
            d[k] = v.strip().strip('"')
    return d

K = env()
HOST = K.get('IG_API_HOST', 'graph.instagram.com')
VER = K.get('IG_API_VER', 'v23.0')
TOKEN = K.get('IG_TOKEN', '')
IGID = K.get('IG_USER_ID', '')

def log(*a):
    ln = datetime.datetime.now().strftime('%d/%m %H:%M:%S ') + ' '.join(str(x) for x in a)
    print(ln, flush=True)
    with open(LOG, 'a') as f:
        f.write(ln + '\n')

def api(metodo, caminho, params=None):
    params = dict(params or {})
    params['access_token'] = TOKEN
    url = f'https://{HOST}/{VER}/{caminho}'
    dados = urllib.parse.urlencode(params).encode()
    if metodo == 'GET':
        req = urllib.request.Request(url + '?' + dados.decode())
    else:
        req = urllib.request.Request(url, data=dados, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        corpo = e.read().decode(errors='ignore')
        raise RuntimeError(f'HTTP {e.code}: {corpo[:400]}')

def whatsapp(texto):
    if not (K.get('EVO_URL') and K.get('EVO_KEY') and K.get('EVO_INSTANCIA') and K.get('AVISO_NUMERO')):
        return
    for num in K['AVISO_NUMERO'].split(','):
        try:
            req = urllib.request.Request(f"{K['EVO_URL']}/message/sendText/{K['EVO_INSTANCIA']}",
                data=json.dumps({'number': num.strip(), 'text': texto}).encode(),
                headers={'apikey': K['EVO_KEY'], 'Content-Type': 'application/json'}, method='POST')
            urllib.request.urlopen(req, timeout=30).read()
        except Exception as e:
            log('aviso WhatsApp falhou', str(e)[:200])

def esperar(cid, limite=600):
    t0 = time.time()
    while time.time() - t0 < limite:
        st = api('GET', cid, {'fields': 'status_code,status'})
        sc = st.get('status_code')
        if sc == 'FINISHED':
            return
        if sc in ('ERROR', 'EXPIRED'):
            raise RuntimeError('mídia recusada pelo Instagram: ' + str(st.get('status')))
        time.sleep(10)
    raise RuntimeError('Instagram demorou demais para processar a mídia')

def publicar(it):
    tipo = it['tipo']; m = it['midias']; leg = it.get('legenda', '')
    video = m[0].endswith('.mp4') if m else False
    if tipo == 'carrossel':
        filhos = []
        for u in m:
            k = 'video_url' if u.endswith('.mp4') else 'image_url'
            p = {k: u, 'is_carousel_item': 'true'}
            if k == 'video_url': p['media_type'] = 'VIDEO'
            filhos.append(api('POST', f'{IGID}/media', p)['id'])
        for c in filhos:
            esperar(c, 300)
        cid = api('POST', f'{IGID}/media', {'media_type': 'CAROUSEL', 'children': ','.join(filhos), 'caption': leg})['id']
    elif tipo == 'reels' or (tipo == 'feed' and video):
        # post de feed em vídeo sai como Reels compartilhado no feed (é o que o Instagram aceita para vídeo)
        p = {'media_type': 'REELS', 'video_url': m[0], 'caption': leg, 'share_to_feed': 'true'}
        if it.get('capa'):
            p['cover_url'] = it['capa']
        else:
            p['thumb_offset'] = str(it.get('thumb_ms', 3000))   # capa = quadro com o título já na tela
        cid = api('POST', f'{IGID}/media', p)['id']
    elif tipo == 'story':
        k = 'video_url' if video else 'image_url'
        cid = api('POST', f'{IGID}/media', {'media_type': 'STORIES', k: m[0]})['id']
    else:
        cid = api('POST', f'{IGID}/media', {'image_url': m[0], 'caption': leg})['id']
    esperar(cid)
    pub = api('POST', f'{IGID}/media_publish', {'creation_id': cid})['id']
    link = ''
    try:
        link = api('GET', pub, {'fields': 'permalink'}).get('permalink', '')
    except Exception:
        pass
    return pub, link

def main():
    if not os.path.exists(AG):
        return
    ag = json.load(open(AG))
    agora = datetime.datetime.now(datetime.timezone.utc)
    mudou = False
    for it in sorted(ag, key=lambda x: x['publicar_em']):
        if it.get('status') != 'aprovado':
            continue
        quando = datetime.datetime.fromisoformat(it['publicar_em'].replace('Z', '+00:00'))
        if quando > agora:
            continue
        if it['tipo'] == 'lembrete':
            whatsapp('📌 Instagram @pernambucorent: ' + it['titulo'] + (('\n' + it['legenda']) if it.get('legenda') else ''))
            it['status'] = 'lembrete_enviado'; mudou = True; log('lembrete', it['id'])
            continue
        if not (TOKEN and IGID):
            log('sem token do Instagram em keys.env; aguardando', it['id'])
            break
        # atraso grande (ex.: token chegou depois): stories velhos não fazem sentido, pula
        if it['tipo'] == 'story' and (agora - quando).total_seconds() > 3 * 3600:
            it['status'] = 'pulado'; it['erro'] = 'story vencido há mais de 3h'; mudou = True; log('pulado', it['id'])
            continue
        it['status'] = 'publicando'; json.dump(ag, open(AG, 'w'), ensure_ascii=False, indent=1)
        try:
            pub, link = publicar(it)
            it.update(status='publicado', ig_media_id=pub, permalink=link, erro='')
            log('publicado', it['id'], it['tipo'], link)
            nome = it['titulo'].split(' | ')[0]
            whatsapp(f"✅ Publicado no @pernambucorent: {nome}" + (f"\n{link}" if link else ''))
        except Exception as e:
            n = it.get('tentativas', 0) + 1
            it['tentativas'] = n; it['erro'] = str(e)[:400]
            if n < 4:
                it['status'] = 'aprovado'
                it['publicar_em'] = (agora + datetime.timedelta(minutes=15 * n)).isoformat().replace('+00:00', 'Z')
                log('falhou, nova tentativa em', 15 * n, 'min', it['id'], str(e)[:200])
            else:
                it['status'] = 'erro'
                log('ERRO definitivo', it['id'], str(e)[:300])
                whatsapp(f"⚠️ Não consegui publicar no @pernambucorent: {it['titulo']}\nMotivo: {str(e)[:200]}\nMídias: {' '.join(it['midias'])}")
        mudou = True
        json.dump(ag, open(AG, 'w'), ensure_ascii=False, indent=1)
        break  # um post por rodada, para não atropelar a API
    if mudou:
        json.dump(ag, open(AG, 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    try:
        main()
    except Exception:
        log('falha geral', traceback.format_exc()[-500:])
