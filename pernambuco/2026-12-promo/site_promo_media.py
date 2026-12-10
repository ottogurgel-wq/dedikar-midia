#!/usr/bin/env python3
# Site: locação com retirada >= promo_media_de e devolução <= promo_media_ate cobra a temporada Média (mesmo na alta).
# Mexe só no site (site-dados, site-pedido e /var/www/site/index.html) e no site_config. CRM, Rê (crm-cotar) não mudam.
import shutil, time, subprocess, json, sys, os
ts = time.strftime('%Y%m%d%H%M'); BK = '/root/alta/'; os.makedirs(BK, exist_ok=True)
F = '/opt/supabase-crm/volumes/functions/'
DE, ATE = sys.argv[1], sys.argv[2]

HELPER = '''/** Promoção: devolução até site_config.promo_media_ate (e retirada a partir de promo_media_de) usa a temporada Média. */
export function promoMedia(ini: Date, fim: Date | null, cfg: Cfg): boolean {
  const ate = (cfg as any).promo_media_ate, de = (cfg as any).promo_media_de;
  if (!ate || !fim) return false;
  const a = recife(ini).iso, b = recife(fim).iso;
  return b <= ate && (!de || a >= de);
}
'''
SIG = 'export function altaTemporada(ini: Date, fim: Date | null, cfg: Cfg): string | null {\n'
for fn in ('site-dados', 'site-pedido'):
    p = F + fn + '/site.ts'; s = open(p).read()
    if 'promoMedia' in s: print(fn, 'já tinha'); continue
    shutil.copy(p, f'{BK}bak_{fn}_site_{ts}.ts')
    assert s.count(SIG) == 1
    s = s.replace(SIG, HELPER + SIG + '  if (promoMedia(ini, fim, cfg)) return null;\n', 1)
    old = 'const id = per?.temporada ?? cfg.temporada_padrao ?? "media";'
    assert s.count(old) == 1
    s = s.replace(old, 'const id = promoMedia(ini, fim ?? null, cfg) ? "media" : (per?.temporada ?? cfg.temporada_padrao ?? "media");', 1)
    open(p, 'w').write(s); print(fn, 'ok')

p = '/var/www/site/index.html'; s = open(p).read()
if 'promoSite' not in s:
    shutil.copy(p, f'{BK}bak_site_index_{ts}.html')
    assert s.count('function altaSite(){') == 1
    s = s.replace('function altaSite(){', "function promoSite(){var r=R();return !!(r.promo_media_ate&&S.dRet&&S.dDev&&S.dDev<=r.promo_media_ate&&(!r.promo_media_de||S.dRet>=r.promo_media_de));}"
                  'function altaSite(){if(promoSite())return false;', 1)
    old = "var id=per?per.temporada:(rg.temporada_padrao||'media');"
    assert s.count(old) == 1
    s = s.replace(old, "var id=promoSite()?'media':(per?per.temporada:(rg.temporada_padrao||'media'));", 1)
    open(p, 'w').write(s); print('index ok')

db = subprocess.run("docker ps --format '{{.Names}}' | grep -E 'crm.*db|db.*crm' | head -1", shell=True, capture_output=True, text=True).stdout.strip()
psql = lambda q: subprocess.run(['docker', 'exec', db, 'psql', '-U', 'postgres', '-d', 'postgres', '-At', '-c', q], capture_output=True, text=True, check=True).stdout.strip()
open(f'{BK}bak_site_config_{ts}.json', 'w').write(psql('select json_agg(t) from public.site_config t'))
novo = json.dumps({'promo_media_de': DE, 'promo_media_ate': ATE})
print('linhas', psql(f"update public.site_config set dados = coalesce(dados,'{{}}'::jsonb) || '{novo}'::jsonb returning conta_id"))
subprocess.run('docker restart crm-edge-functions >/dev/null', shell=True, check=True); time.sleep(6)
print('db', db, '| backups em', BK, ts)
