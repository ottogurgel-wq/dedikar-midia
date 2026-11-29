#!/usr/bin/env python3
# Biblioteca de efeitos sonoros próprios, temática de estrada (sintetizados, sem direitos de terceiros)
import numpy as np, wave, os
SR = 44100; rng = np.random.default_rng(11); OUT = os.path.dirname(os.path.abspath(__file__)) + '/sfx/'
def t_(d): return np.arange(int(d*SR))/SR
def env(n, a=.005, d=.2, s=0.0, r=None):
    x = np.arange(n)/SR; e = np.minimum(1, x/max(a,1e-4)) * (s + (1-s)*np.exp(-x/d))
    if r: e *= np.clip((n/SR - x)/r, 0, 1)
    return e
def lp(x, a):   # passa-baixa de 1 polo (a: 0..1, menor = mais grave)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += a*(x[i]-acc); y[i] = acc
    return y
def lpv(x, avec):
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += avec[i]*(x[i]-acc); y[i] = acc
    return y
def hp(x, a): return x - lp(x, a)
def salvar(nome, L, R=None, g=.9):
    R = L if R is None else R
    m = max(np.abs(L).max(), np.abs(R).max(), 1e-9); L, R = L/m*g, R/m*g
    pcm = (np.stack([L, R], 1)*32767).astype('<i2')
    with wave.open(OUT + nome + '.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# 1. seta (pisca): tic-tac metálico, 4 ciclos
def seta(ciclos=4):
    n = int((ciclos*.42+.1)*SR); y = np.zeros(n)
    for k in range(ciclos*2):
        i = int(k*.21*SR); L = int(.035*SR); x = np.arange(L)/SR
        f = 2400 if k % 2 == 0 else 1900
        click = (np.sin(2*np.pi*f*x) + .6*np.sin(2*np.pi*f*2.7*x) + .4*rng.standard_normal(L)) * env(L, .0005, .006)
        y[i:i+L] += click * (1 if k % 2 == 0 else .75)
    return y
salvar('seta', seta())
# 2. ronco: motor acelerando (harmônicos da rotação + ruído de admissão)
def ronco(d=1.6, r0=900, r1=5200):
    x = t_(d); rpm = r0 + (r1-r0)*(1-np.exp(-x*2.2)); f = rpm/60*2   # 4 cilindros: 2 explosões/volta
    ph = 2*np.pi*np.cumsum(f)/SR
    s = sum((1/h)*np.sin(h*ph + h*.7) for h in range(1, 9))
    s *= 1 + .35*np.sin(ph*.5)                        # irregularidade
    s += .25*lp(rng.standard_normal(len(x)), .08)
    s = np.tanh(s*1.8)
    s = lpv(s, np.clip(.05 + .25*(rpm-r0)/(r1-r0), .05, .35))
    return s * env(len(x), .05, 9, r=.35)
salvar('ronco', ronco())
# 3. ignição + motor pegando
def ignicao():
    st = t_(.55); arr = np.sin(2*np.pi*(14+6*np.sin(2*np.pi*3*st))*st*8)*.4 + .3*lp(rng.standard_normal(len(st)), .2)
    arr *= (1+np.sign(np.sin(2*np.pi*9*st)))*.5*.9 + .1
    return np.concatenate([lp(arr, .25)*env(len(st), .01, 5), ronco(1.0, 1500, 2600)*.9])
salvar('ignicao', ignicao())
# 4. passagem: carro passando (doppler + pan esquerda→direita)
def passagem(d=1.4):
    x = t_(d); c = d/2; v = 3.5
    dop = 1 + .18*np.tanh(-(x-c)*v)                   # agudo chegando, grave indo
    f = 95*dop; ph = 2*np.pi*np.cumsum(f)/SR
    mot = sum((1/h)*np.sin(h*ph) for h in range(1, 7))
    vento = lpv(rng.standard_normal(len(x)), np.clip(.05+.4*np.exp(-((x-c)*3)**2), .05, .5))
    s = (mot*.7 + vento*1.2) * (np.exp(-((x-c)*2.4)**2)*.95 + .05)
    pan = np.clip(.5 + .5*np.tanh((x-c)*3), 0, 1)
    return s*np.sqrt(1-pan), s*np.sqrt(pan)
salvar('passagem', *passagem())
# 5. buzina dupla curta (bi-bi)
def buzina():
    def bip(d):
        x = t_(d); s = np.sign(np.sin(2*np.pi*415*x)) + np.sign(np.sin(2*np.pi*520*x))
        return lp(s, .18)*env(len(x), .006, 3, r=.02)
    gap = np.zeros(int(.07*SR)); return np.concatenate([bip(.11), gap, bip(.2)])
salvar('buzina', buzina(), g=.7)
# 6. porta batendo (grave seco)
def porta():
    x = t_(.45); s = np.sin(2*np.pi*(70*np.exp(-x*3))*x)*env(len(x), .001, .09)
    s += lp(rng.standard_normal(len(x)), .15)*env(len(x), .0005, .02)*.8
    return s
salvar('porta', porta())
# 7. impacto (boom de subgrave para a palavra que bate)
def impacto():
    x = t_(.9); f = 120*np.exp(-x*6)+38; s = np.sin(2*np.pi*np.cumsum(f)/SR)*env(len(x), .001, .28)
    s += lp(rng.standard_normal(len(x)), .3)*env(len(x), .0005, .03)*.6
    return np.tanh(s*1.6)
salvar('impacto', impacto())
# 8. whoosh curto (troca de cena)
def whoosh(d=.55, sobe=True):
    x = t_(d); k = np.linspace(.03, .55, len(x)) if sobe else np.linspace(.55, .03, len(x))
    s = lpv(rng.standard_normal(len(x)), k); s = hp(s, .02)
    return s*np.sin(np.pi*x/d)**2
w = whoosh(); salvar('whoosh', w*np.linspace(1.2, .6, len(w)), w*np.linspace(.6, 1.2, len(w)))
# 9. riser (tensão antes do CTA)
def riser(d=1.3):
    x = t_(d); s = lpv(rng.standard_normal(len(x)), np.linspace(.02, .6, len(x)))
    tom = np.sin(2*np.pi*np.cumsum(200+900*(x/d)**2)/SR)*.3
    return (s+tom)*(x/d)**1.6
salvar('riser', riser())
# 10. brilho (acorde cintilante para o logo/CTA)
def brilho():
    x = t_(1.2); s = np.zeros(len(x))
    for i, f in enumerate([1046.5, 1318.5, 1568, 2093]):
        o = int(i*.06*SR); xx = x[:len(x)-o]
        s[o:] += (np.sin(2*np.pi*f*xx) + .3*np.sin(2*np.pi*f*2.01*xx))*env(len(xx), .002, .35)
    return s
salvar('brilho', brilho(), g=.6)
# 11. tique (UI/check)
def tique():
    x = t_(.09); return (np.sin(2*np.pi*1800*x)+.5*np.sin(2*np.pi*3600*x))*env(len(x), .0005, .018)
salvar('tique', tique(), g=.6)
# 12. freada curta (pneu)
def freada(d=.7):
    x = t_(d); f = 2600 + 250*np.sin(2*np.pi*23*x) - 500*x/d
    s = np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*rng.standard_normal(len(x))*.3)
    s = s*env(len(x), .02, 9, r=.2)
    return s
salvar('freada', freada(), g=.45)
print(sorted(os.listdir(OUT)))
