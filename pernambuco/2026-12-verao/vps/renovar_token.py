#!/usr/bin/env python3
# Renova o token do Instagram (vale 60 dias). Roda pelo cron 1x por semana; avisa no WhatsApp se falhar.
import json, re, os, urllib.request, urllib.parse, datetime
B = '/opt/instagram-pernambuco/'; KE = B + 'keys.env'
K = dict(l.split('=', 1) for l in open(KE).read().splitlines() if '=' in l and not l.startswith('#'))
def zap(t):
    for n in K.get('AVISO_NUMERO', '').split(','):
        try:
            urllib.request.urlopen(urllib.request.Request(f"{K['EVO_URL']}/message/sendText/{K['EVO_INSTANCIA']}",
                data=json.dumps({'number': n.strip(), 'text': t}).encode(), headers={'apikey': K['EVO_KEY'], 'Content-Type': 'application/json'}, method='POST'), timeout=30)
        except Exception: pass
if K.get('IG_TOKEN') and K.get('IG_API_HOST', 'graph.instagram.com') == 'graph.instagram.com':   # token de usuário do sistema (graph.facebook.com) não expira
    try:
        with urllib.request.urlopen('https://graph.instagram.com/refresh_access_token?' + urllib.parse.urlencode({'grant_type': 'ig_refresh_token', 'access_token': K['IG_TOKEN']}), timeout=60) as r:
            novo = json.load(r)['access_token']
        txt = open(KE).read()
        txt = re.sub(r'(?m)^IG_TOKEN=.*$', 'IG_TOKEN=' + novo, txt)
        txt = re.sub(r'(?m)^IG_TOKEN_DATA=.*$', 'IG_TOKEN_DATA=' + datetime.date.today().isoformat(), txt)
        open(KE, 'w').write(txt); os.chmod(KE, 0o600)
        open(B + 'publicador.log', 'a').write(datetime.datetime.now().strftime('%d/%m %H:%M:%S ') + 'token renovado\n')
    except Exception as e:
        zap('⚠️ Instagram @pernambucorent: não consegui renovar o acesso automático. Os posts podem parar. Motivo: ' + str(e)[:150])
