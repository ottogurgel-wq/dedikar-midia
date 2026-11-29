#!/usr/bin/env python3
# Ajusta o avisos.py para o modo automático: com IG_TOKEN no keys.env, o pacote das 7h30 vira só um resumo
# ("hoje sai sozinho: ...") sem mandar vídeos, e os lembretes de 30 min deixam de ser enviados (quem publica é o publicador).
# Lembretes de tarefa (ex.: fixar post) continuam saindo pelo publicador na hora marcada.
import shutil
B = '/opt/instagram-pernambuco/'; f = B + 'avisos.py'
s = open(f).read()
if 'AUTO =' in s: print('já estava em modo automático'); raise SystemExit
shutil.copy(f, f + '.bak_antes_auto')
s = s.replace("NOMES = {", "AUTO = bool(K.get('IG_TOKEN'))\nNOMES = {", 1)
s = s.replace("def pacote(dia, itens):\n", "def pacote(dia, itens):\n    if AUTO:\n        itens = [i for i in itens if i['tipo'] != 'lembrete']\n        if not itens: return\n        resumo = '\\n'.join(f\"• {local(i).strftime('%H:%M')} · {NOMES[i['tipo']]} · {i['titulo'].split(' | ')[0]}\" for i in itens)\n        texto(f\"📅 *Instagram @pernambucorent · hoje {dia.strftime('%d/%m')}*\\nSai tudo sozinho, com legenda. Você recebe o link de cada post quando ele for publicado.\\n\\n{resumo}\")\n        return\n", 1)
s = s.replace("    for it in por_dia.get(hoje, []):\n", "    for it in ([] if AUTO else por_dia.get(hoje, [])):\n", 1)
open(f, 'w').write(s)
import py_compile; py_compile.compile(f, doraise=True); print('avisos em modo automático: ok')
