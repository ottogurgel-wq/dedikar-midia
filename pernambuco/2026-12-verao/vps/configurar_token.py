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
try:
    me = get('https://graph.instagram.com/v23.0/me?' + urllib.parse.urlencode({'fields': 'user_id,username,account_type', 'access_token': tok}))
except urllib.error.HTTPError as e:
    sys.exit('O Instagram recusou o token: ' + e.read().decode(errors='ignore')[:300])
print('Conta:', '@' + me.get('username', '?'), '| tipo:', me.get('account_type'))
if me.get('username', '').lower() != 'pernambucorent':
    sys.exit('Esse token não é do @pernambucorent. Nada foi gravado.')
if me.get('account_type') not in ('BUSINESS', 'MEDIA_CREATOR'):
    print('ATENÇÃO: a conta não é comercial; stories pela API só funcionam em conta comercial.')
# troca por token de 60 dias, se ainda for de curta duração (o painel já costuma entregar o de 60 dias)
try:
    longo = get('https://graph.instagram.com/refresh_access_token?' + urllib.parse.urlencode({'grant_type': 'ig_refresh_token', 'access_token': tok}))
    tok = longo.get('access_token', tok); print('Token renovado, vale', int(longo.get('expires_in', 0))//86400, 'dias')
except Exception:
    pass
shutil.copy(KE, KE + '.bak_' + datetime.datetime.now().strftime('%Y%m%d%H%M'))
os.chmod(KE + '.bak_' + datetime.datetime.now().strftime('%Y%m%d%H%M'), 0o600)
linhas = [l for l in open(KE).read().splitlines() if not re.match(r'^(IG_TOKEN|IG_USER_ID|IG_API_HOST|IG_TOKEN_DATA)=', l)]
linhas += [f'IG_TOKEN={tok}', f"IG_USER_ID={me['user_id']}", 'IG_API_HOST=graph.instagram.com',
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
