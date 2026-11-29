#!/usr/bin/env python3
# Liga a publicação automática do @pernambucorent.
# Uso (na VPS): python3 configurar_token.py   -> cole o token gerado no painel da Meta (não aparece na tela).
# O que faz: confere o token na API do Instagram, grava IG_TOKEN e IG_USER_ID no keys.env (permissão 600),
# marca como "manual" tudo da agenda que já passou (para não republicar nada antigo) e mostra o que vai sair sozinho.
import getpass, json, os, re, shutil, urllib.request, urllib.parse, datetime, sys
B = '/opt/instagram-pernambuco/'; KE = B + 'keys.env'; AG = B + 'agenda.json'
tok = getpass.getpass('Cole o token do Instagram e tecle Enter (não aparece na tela): ').strip()
if len(tok) < 50: sys.exit('Token muito curto. Copie de novo no painel da Meta.')
def get(url):
    with urllib.request.urlopen(url, timeout=60) as r: return json.load(r)
IGID_PADRAO = '17841464634018925'   # conta comercial do @pernambucorent (mostrada no painel da Meta)
host = None
try:   # 1) token do login do Instagram
    me = get('https://graph.instagram.com/v23.0/me?' + urllib.parse.urlencode({'fields': 'user_id,username,account_type', 'access_token': tok}))
    host, igid = 'graph.instagram.com', me['user_id']
except Exception:
    try:   # 2) token de usuário do sistema (login unificado/Facebook): consulta a conta pelo ID
        me = get(f'https://graph.facebook.com/v23.0/{IGID_PADRAO}?' + urllib.parse.urlencode({'fields': 'id,username', 'access_token': tok}))
        host, igid = 'graph.facebook.com', me['id']
    except urllib.error.HTTPError as e:
        sys.exit('O Instagram recusou o token: ' + e.read().decode(errors='ignore')[:300])
print('Conta:', '@' + me.get('username', '?'), '| API:', host)
if me.get('username', '').lower() != 'pernambucorent':
    sys.exit('Esse token não é do @pernambucorent. Nada foi gravado.')
if host == 'graph.instagram.com':
    try:   # garante o token de 60 dias
        longo = get('https://graph.instagram.com/refresh_access_token?' + urllib.parse.urlencode({'grant_type': 'ig_refresh_token', 'access_token': tok}))
        tok = longo.get('access_token', tok); print('Token renovado, vale', int(longo.get('expires_in', 0))//86400, 'dias')
    except Exception:
        pass
else:
    print('Token de usuário do sistema: não expira.')
shutil.copy(KE, KE + '.bak_' + datetime.datetime.now().strftime('%Y%m%d%H%M'))
os.chmod(KE + '.bak_' + datetime.datetime.now().strftime('%Y%m%d%H%M'), 0o600)
linhas = [l for l in open(KE).read().splitlines() if not re.match(r'^(IG_TOKEN|IG_USER_ID|IG_API_HOST|IG_TOKEN_DATA)=', l)]
linhas += [f'IG_TOKEN={tok}', f'IG_USER_ID={igid}', f'IG_API_HOST={host}',
           'IG_TOKEN_DATA=' + datetime.date.today().isoformat()]
open(KE, 'w').write('\n'.join(linhas) + '\n'); os.chmod(KE, 0o600)
ag = json.load(open(AG)); shutil.copy(AG, AG + '.bak_antes_auto')
agora = datetime.datetime.now(datetime.timezone.utc); n = 0; fut = []
for it in ag:
    q = datetime.datetime.fromisoformat(it['publicar_em'].replace('Z', '+00:00'))
    if it.get('status') == 'aprovado' and q <= agora:
        it['status'] = 'manual'; n += 1
    elif it.get('status') == 'aprovado':
        fut.append(it)
json.dump(ag, open(AG, 'w'), ensure_ascii=False, indent=1)
print('Gravado. Itens antigos marcados como manual:', n)
print('Vão sair sozinhos:', len(fut), '| próximo:', min((i['publicar_em'] for i in fut), default='-'))
