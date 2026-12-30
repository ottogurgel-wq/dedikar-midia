"""Sistema de símbolos do Hub Dedikar (proposta de estudo). Grade 48, traço 2.75, cantos arredondados.
Cada símbolo: traço principal (cor base) + um elemento de destaque (cor da família)."""
NAVY = '#0a3979'; CIANO = '#38D9EC'
COR = {'com': '#38D9EC', 'rea': '#43DFAF', 'ges': '#649DFF', 'int': '#B29AFF', 'tra': '#F1BF79', 'edu': '#F19EAF', 'foo': '#FF8A4C'}
NOME = {'com': 'Dedikar Comercial', 'rea': 'Dedikar Reativa', 'ges': 'Dedikar Gestão', 'int': 'Dedikar Intelligence', 'tra': 'Transformação Inteligente', 'edu': 'Dedikar Educação', 'foo': 'Dedikar Food'}
ARQ = {'com': 'comercial', 'rea': 'reativa', 'ges': 'gestao', 'int': 'intelligence', 'tra': 'transformacao', 'edu': 'educacao', 'foo': 'food'}
SW = 2.75

def _p(base, acc):
    b = f'fill="none" stroke="{base}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round"'
    a = f'fill="none" stroke="{acc}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round"'
    return b, a

def corpo(k, base, acc):
    b, a = _p(base, acc)
    if k == 'com':   # funil inteligente + crescimento
        return (f'<path d="M7 10h26l-10 12v10l-6 4V22z" {b}/>'
                f'<path d="M27 38l7-7 4 4 6-8" {a}/><path d="M39 27h5v5" {a}/>')
    if k == 'rea':   # retorno circular + moeda
        return (f'<path d="M38.5 17A16 16 0 1 0 40 30" {b}/><path d="M40 9v8h-8" {b}/>'
                f'<circle cx="24" cy="24" r="7.5" {a}/><path d="M24 28V20.5M20.8 23.6 24 20.4l3.2 3.2" {a} stroke-width="2.4"/>')
    if k == 'ges':   # painel + gráfico ascendente
        return (f'<rect x="6" y="9" width="36" height="28" rx="5" {b}/><path d="M17 42h14M24 37v5" {b}/>'
                f'<path d="M12 30l7-7 5 4 10-10" {a}/><path d="M29 17h5v5" {a}/>')
    if k == 'int':   # núcleo de nós conectados
        pts = [(24, 7), (38.5, 15.5), (38.5, 32.5), (24, 41), (9.5, 32.5), (9.5, 15.5)]
        ring = ' '.join(f'{"M" if i == 0 else "L"}{x} {y}' for i, (x, y) in enumerate(pts)) + 'Z'
        spokes = ''.join(f'<path d="M24 24L{x} {y}" {b} stroke-width="{SW*.75}"/>' for x, y in pts)
        nodes = ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{base}"/>' for x, y in pts)
        return f'<path d="{ring}" {b} stroke-width="{SW*.75}"/>{spokes}{nodes}<circle cx="24" cy="24" r="6" fill="{acc}"/>'
    if k == 'tra':   # bússola estratégica + nó tecnológico
        ticks = ''.join(f'<path d="M24 {5}v4" {b} transform="rotate({a_} 24 24)"/>' for a_ in (0, 90, 180, 270))
        return (f'<circle cx="24" cy="24" r="17" {b}/>{ticks}'
                f'<path d="M30.5 17.5l-4 10-9 3 4-10z" {a}/><circle cx="24" cy="24" r="1.8" fill="{acc}"/>'
                f'<circle cx="38" cy="10" r="3" fill="{acc}"/><path d="M33.5 14.5l2.4-2.4" {a} stroke-width="2"/>')
    if k == 'edu':   # livro aberto + rede de conhecimento
        return (f'<path d="M24 40c-5-3-11-4-18-3V15c7-1 13 0 18 3 5-3 11-4 18-3v22c-7-1-13 0-18 3z" {b}/><path d="M24 18v22" {b}/>'
                f'<path d="M15 11l9-5 9 5" {a}/><circle cx="15" cy="11" r="2.6" fill="{acc}"/><circle cx="24" cy="6" r="2.6" fill="{acc}"/><circle cx="33" cy="11" r="2.6" fill="{acc}"/>')
    if k == 'foo':   # tampa de servir (a loja) + linha de resultado (a gestão)
        return (f'<path d="M7 34a17 19 0 0 1 34 0z" {b}/><path d="M4 41h40" {b}/>'
                f'<path d="M15.5 28.5l4.5-4.5 4 3 6-6" {a}/><path d="M26 21h4v4" {a}/><circle cx="24" cy="9.4" r="3" fill="{acc}"/>')
    raise KeyError(k)

def svg(k, variante='claro', px=96):
    """variante: claro (marinho+cor), escuro (branco+cor), mono_marinho, mono_branco"""
    base, acc = {'claro': (NAVY, COR[k]), 'escuro': ('#FFFFFF', COR[k]), 'mono_marinho': (NAVY, NAVY), 'mono_branco': ('#FFFFFF', '#FFFFFF')}[variante]
    if variante == 'claro' and k in ('com', 'tra', 'edu'):  # ciano/dourado ficam fracos no branco: destaque um tom mais escuro
        acc = {'com': '#13B5CB', 'tra': '#D9993F', 'edu': '#E0768E'}[k]
    if variante == 'claro' and k == 'foo': acc = '#E86A2A'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="{px}" height="{px}">{corpo(k, base, acc)}</svg>'

KEYS = ['com', 'rea', 'ges', 'int', 'tra', 'edu']
KEYS7 = KEYS + ['foo']  # Dedikar Food entrou no Hub em 04/01/2027

if __name__ == '__main__':
    import pathlib, asyncio, sys
    from playwright.async_api import async_playwright
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    async def run():
        async with async_playwright() as pw:
            b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': 512, 'height': 512})
            for k in (sys.argv[2:] or KEYS7):
                for v in ('claro', 'escuro', 'mono_marinho', 'mono_branco'):
                    s = svg(k, v, 512); (out/f'{ARQ[k]}_{v}.svg').write_text(s)
                    await pg.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>')
                    await pg.screenshot(path=str(out/f'{ARQ[k]}_{v}.png'), omit_background=True, clip={'x': 0, 'y': 0, 'width': 512, 'height': 512})
            await b.close()
    asyncio.run(run()); print('ok')
