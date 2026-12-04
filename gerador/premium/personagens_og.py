"""Personagens do @ottogurgel.ofc (série "O que você faria?"): Otto em versão boneco e o elenco fixo.
Otto: cabelo grisalho curto, barba cheia grisalha, óculos retangulares escuros, blazer marinho, camisa branca, gravata verde-escura."""
DEFS = '''<defs>
<radialGradient id="opele" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#ffdcc4"/><stop offset=".65" stop-color="#f1b896"/><stop offset="1" stop-color="#d9946c"/></radialGradient>
<linearGradient id="ocab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8e9198"/><stop offset=".45" stop-color="#5f6168"/><stop offset="1" stop-color="#3a3b40"/></linearGradient>
<radialGradient id="obarba" cx="50%" cy="88%" r="75%"><stop offset="0" stop-color="#d4d6db"/><stop offset=".35" stop-color="#8d8f96"/><stop offset=".75" stop-color="#4e5056"/><stop offset="1" stop-color="#3c3d42"/></radialGradient>
<linearGradient id="oblazer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4a86"/><stop offset="1" stop-color="#162a55"/></linearGradient>
<linearGradient id="opolo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9f6b"/><stop offset="1" stop-color="#e06a45"/></linearGradient>
<linearGradient id="ocabv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a3326"/><stop offset="1" stop-color="#2a1b13"/></linearGradient>
<radialGradient id="oolho" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#4b6478"/><stop offset="1" stop-color="#162330"/></radialGradient>
<filter id="osom" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".45"/></filter>
</defs>'''

def _olhos(p, tipo, cor='url(#oolho)'):
    if tipo == 'felizes':
        return f'<g id="{p}olhos"><path d="M186 262 q30 -30 60 0 M294 262 q30 -30 60 0" stroke="#1b120c" stroke-width="10" fill="none" stroke-linecap="round"/></g>'
    if tipo == 'serios':
        return (f'<g id="{p}olhos"><ellipse cx="216" cy="258" rx="32" ry="30" fill="#fff"/><ellipse cx="324" cy="258" rx="32" ry="30" fill="#fff"/>'
                f'<ellipse cx="220" cy="262" rx="20" ry="20" fill="{cor}"/><ellipse cx="320" cy="262" rx="20" ry="20" fill="{cor}"/>'
                f'<circle cx="227" cy="254" r="7" fill="#fff"/><circle cx="327" cy="254" r="7" fill="#fff"/></g>')
    return (f'<g id="{p}olhos"><ellipse cx="216" cy="254" rx="34" ry="40" fill="#fff"/><ellipse cx="324" cy="254" rx="34" ry="40" fill="#fff"/>'
            f'<ellipse cx="222" cy="260" rx="22" ry="27" fill="{cor}"/><ellipse cx="318" cy="260" rx="22" ry="27" fill="{cor}"/>'
            f'<circle cx="230" cy="248" r="8" fill="#fff"/><circle cx="326" cy="248" r="8" fill="#fff"/></g>')

def _olhos_otto(p, tipo):
    if tipo == 'felizes':
        return f'<g id="{p}olhos"><path d="M194 262 q24 -22 48 0 M298 262 q24 -22 48 0" stroke="#1b120c" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
    ry = 20 if tipo == 'serios' else 24
    return (f'<g id="{p}olhos"><ellipse cx="218" cy="258" rx="25" ry="{ry}" fill="#fff"/><ellipse cx="322" cy="258" rx="25" ry="{ry}" fill="#fff"/>'
            f'<circle cx="221" cy="261" r="15" fill="url(#oolho)"/><circle cx="319" cy="261" r="15" fill="url(#oolho)"/>'
            f'<circle cx="226" cy="255" r="5" fill="#fff"/><circle cx="324" cy="255" r="5" fill="#fff"/></g>')

def otto(p, expr='neutro', gesto='explica', w=520):
    """expr: neutro | serio | sorriso | pensando ; gesto: explica (dedo para cima) | pensando (mão no queixo) | aberto"""
    olho = _olhos_otto(p, 'felizes' if expr == 'sorriso' else ('serios' if expr in ('serio', 'pensando') else 'abertos'))
    boca = {'neutro': '<path d="M252 346 q18 8 36 0" stroke="#5a2a1e" stroke-width="7" fill="none" stroke-linecap="round"/>',
            'serio': '<path d="M252 348 h36" stroke="#5a2a1e" stroke-width="7" stroke-linecap="round"/>',
            'pensando': '<path d="M256 350 q14 -6 28 2" stroke="#5a2a1e" stroke-width="7" fill="none" stroke-linecap="round"/>',
            'sorriso': '<path d="M240 340 q30 28 60 0 z" fill="#5a2a1e"/><path d="M248 342 q22 10 44 0" fill="#fff"/>'}[expr]
    sob = {'serio': '<path d="M184 200 q34 -10 64 4 M292 204 q30 -14 64 -4" stroke="#34353a" stroke-width="15" fill="none" stroke-linecap="round"/>',
           'pensando': '<path d="M184 196 q34 -18 64 0 M292 204 q30 -6 64 -2" stroke="#34353a" stroke-width="15" fill="none" stroke-linecap="round"/>'}.get(
        expr, '<path d="M184 194 q34 -16 64 0 M292 194 q30 -16 64 0" stroke="#34353a" stroke-width="15" fill="none" stroke-linecap="round"/>')
    if gesto == 'explica':
        braco = (f'<g id="{p}braco"><path d="M352 476 q100 -10 120 -110" stroke="url(#oblazer)" stroke-width="48" fill="none" stroke-linecap="round"/>'
                 f'<g fill="url(#opele)"><ellipse cx="474" cy="350" rx="34" ry="30"/><rect x="446" y="300" width="14" height="44" rx="7" transform="rotate(-12 453 322)"/><rect x="461" y="292" width="14" height="48" rx="7"/><rect x="476" y="292" width="14" height="48" rx="7"/><rect x="491" y="300" width="14" height="44" rx="7" transform="rotate(12 498 322)"/><rect x="500" y="338" width="14" height="34" rx="7" transform="rotate(50 507 355)"/></g></g>')
    elif gesto == 'pensando':
        braco = (f'<g id="{p}braco"><path d="M352 480 q20 -10 -40 -70" stroke="url(#oblazer)" stroke-width="48" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="306" cy="408" r="30" fill="url(#opele)"/></g>')
    else:
        braco = (f'<g id="{p}braco"><path d="M352 476 q60 0 76 64" stroke="url(#oblazer)" stroke-width="48" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="432" cy="548" r="30" fill="url(#opele)"/></g>')
    return f'''<svg id="{p}otto" width="{w}" viewBox="0 0 540 660" style="overflow:visible">{DEFS}
<ellipse cx="270" cy="648" rx="150" ry="16" fill="#000" opacity=".35"/>
<g id="{p}corpo" filter="url(#osom)">
<rect x="166" y="420" width="208" height="226" rx="92" fill="url(#oblazer)"/>
<path d="M232 422 l38 70 l38 -70 z" fill="#f2f4f8"/>
<path d="M262 444 l8 -10 l8 10 l-4 62 l-4 8 l-4 -8 z" fill="#1f5a3e"/>
<path d="M226 424 l44 96 l-30 -6 l-24 -64 z M314 424 l-44 96 l30 -6 l24 -64 z" fill="#1d3870"/>
<path d="M188 470 q-40 10 -40 72" stroke="url(#oblazer)" stroke-width="48" fill="none" stroke-linecap="round"/><circle cx="150" cy="550" r="28" fill="url(#opele)"/>
{braco}
<g id="{p}cabeca">
<ellipse cx="96" cy="262" rx="28" ry="36" fill="url(#opele)"/><ellipse cx="444" cy="262" rx="28" ry="36" fill="url(#opele)"/>
<circle cx="270" cy="240" r="180" fill="url(#opele)"/>
<path d="M100 214 q-10 -110 52 -150 q52 -36 128 -34 q88 4 124 46 q38 42 36 138 q-12 -46 -34 -66 q-22 -18 -44 -22 q-58 16 -116 8 q-56 -6 -96 8 q-30 16 -50 72 z" fill="url(#ocab)"/><path d="M150 80 q60 -60 160 -40 q60 14 80 50" stroke="#a7aab1" stroke-width="12" fill="none" opacity=".55" stroke-linecap="round"/>
<path d="M170 120 q40 -30 90 -24 M290 100 q40 -6 76 26" stroke="#b9bcc3" stroke-width="7" fill="none" opacity=".5" stroke-linecap="round"/>
{sob}
{olho}
<g fill="none" stroke="#1d2027" stroke-width="7"><rect x="166" y="222" width="100" height="72" rx="12"/><rect x="274" y="222" width="100" height="72" rx="12"/><path d="M264 244 q6 -6 12 0 M170 236 l-62 -8 M370 236 l62 -8"/></g>
<ellipse cx="270" cy="300" rx="18" ry="14" fill="#e3966c"/>
<path d="M118 282 q8 104 68 144 q42 28 84 28 q42 0 84 -28 q60 -40 68 -144 q-14 34 -38 48 q-20 20 -48 16 q-30 -6 -66 -6 q-36 0 -66 6 q-28 4 -48 -16 q-24 -14 -38 -48 z" fill="url(#obarba)"/>
<path d="M214 330 q56 -30 112 0 q-4 16 -56 12 q-52 4 -56 -12 z" fill="#45474d"/>
{boca}
</g></g></svg>'''

def rafa(p, expr='firme', w=500):
    """Rafa, o melhor vendedor: jovem, cabelo castanho, polo coral. expr: firme | sorriso | tenso"""
    olho = _olhos(p, 'felizes' if expr == 'sorriso' else ('serios' if expr == 'firme' else 'abertos'), cor='#2a1b13')
    boca = {'firme': '<path d="M250 340 h40" stroke="#5a2a1e" stroke-width="7" stroke-linecap="round"/>',
            'sorriso': '<path d="M236 330 q34 34 68 0 z" fill="#5a2a1e"/><path d="M244 332 q26 12 52 0" fill="#fff"/>',
            'tenso': '<path d="M248 346 q22 -14 44 0" stroke="#5a2a1e" stroke-width="7" fill="none" stroke-linecap="round"/>'}[expr]
    sob = ('<path d="M182 206 q36 6 66 -4 M292 202 q30 10 66 4" stroke="#2a1b13" stroke-width="13" fill="none" stroke-linecap="round"/>' if expr == 'firme'
           else '<path d="M182 196 q36 -16 66 0 M292 196 q30 -16 66 0" stroke="#2a1b13" stroke-width="13" fill="none" stroke-linecap="round"/>')
    return f'''<svg id="{p}rafa" width="{w}" viewBox="0 0 540 660" style="overflow:visible">{DEFS}
<ellipse cx="270" cy="648" rx="150" ry="16" fill="#000" opacity=".35"/>
<g id="{p}corpo" filter="url(#osom)">
<rect x="170" y="420" width="200" height="226" rx="90" fill="url(#opolo)"/>
<path d="M236 424 l34 34 l34 -34" fill="none" stroke="#fff" stroke-width="9" opacity=".85"/>
<path d="M192 470 q-40 10 -40 72" stroke="url(#opolo)" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="154" cy="550" r="28" fill="url(#opele)"/>
<path d="M348 470 q40 10 40 72" stroke="url(#opolo)" stroke-width="46" fill="none" stroke-linecap="round"/><circle cx="388" cy="550" r="28" fill="url(#opele)"/>
<g id="{p}cabeca">
<ellipse cx="96" cy="262" rx="28" ry="36" fill="url(#opele)"/><ellipse cx="444" cy="262" rx="28" ry="36" fill="url(#opele)"/>
<circle cx="270" cy="240" r="178" fill="url(#opele)"/>
<path d="M92 230 q-14 -186 188 -186 q170 6 168 168 q-30 -70 -96 -84 q-30 40 -120 34 q-70 4 -96 34 q-30 10 -44 34 z" fill="url(#ocabv)"/>
<path d="M180 70 q60 -40 150 -10" stroke="#6b4a36" stroke-width="10" fill="none" opacity=".7" stroke-linecap="round"/>
{sob}{olho}
<ellipse cx="270" cy="296" rx="17" ry="13" fill="#e3966c"/>
<ellipse cx="180" cy="316" rx="28" ry="16" fill="#ff8a7a" opacity=".35"/><ellipse cx="360" cy="316" rx="28" ry="16" fill="#ff8a7a" opacity=".35"/>
{boca}
</g></g></svg>'''

def pessoa(p, expr='firme', w=500, polo=('#ff9f6b', '#e06a45'), cabelo=('#4a3326', '#2a1b13'), bigode=False):
    """Variação do Rafa com outra roupa/cabelo (elenco: Bia, Seu Antônio...)."""
    s = rafa(p, expr, w)
    gid, cid = f'{p}polo', f'{p}cab'
    extra = (f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{polo[0]}"/><stop offset="1" stop-color="{polo[1]}"/></linearGradient>'
             f'<linearGradient id="{cid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{cabelo[0]}"/><stop offset="1" stop-color="{cabelo[1]}"/></linearGradient>')
    s = s.replace('</defs>', extra + '</defs>', 1).replace('url(#opolo)', f'url(#{gid})').replace('url(#ocabv)', f'url(#{cid})')
    if bigode:
        s = s.replace('<ellipse cx="270" cy="296" rx="17" ry="13" fill="#e3966c"/>',
                      '<ellipse cx="270" cy="296" rx="17" ry="13" fill="#e3966c"/><path d="M226 322 q44 -22 88 0 q-8 12 -44 8 q-36 4 -44 -8 z" fill="' + cabelo[0] + '"/>')
    return s
