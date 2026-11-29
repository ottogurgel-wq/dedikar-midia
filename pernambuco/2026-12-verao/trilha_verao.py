#!/usr/bin/env python3
# Trilha instrumental própria de verão (sem direitos de terceiros): 116 BPM, clima tropical/house leve.
# Uso: python3 trilha_verao.py <segundos> <saida.wav> [variacao]
import numpy as np, wave, sys
SR = 44100; dur = float(sys.argv[1]); out = sys.argv[2]; var = int(sys.argv[3]) if len(sys.argv) > 3 else 0
rng = np.random.default_rng(5 + var); BPM = 116; bt = 60/BPM; n = int(dur*SR)
L = np.zeros(n); R = np.zeros(n)
def put(sig, t, gl=1, gr=None):
    gr = gl if gr is None else gr; i = int(t*SR); j = min(n, i+len(sig))
    if i < n: L[i:j] += sig[:j-i]*gl; R[i:j] += sig[:j-i]*gr
def env(k, a, d): x = np.arange(k)/SR; return np.minimum(1, x/a)*np.exp(-x/d)
def kick():
    k = int(.3*SR); x = np.arange(k)/SR; f = 48 + 90*np.exp(-x*35)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(k, .001, .11)
def hat(op=False):
    k = int((.12 if op else .04)*SR); s = np.diff(np.r_[0, rng.standard_normal(k)]); return s*env(k, .001, .05 if op else .012)
def shaker():
    k = int(.06*SR); s = np.diff(np.r_[0, rng.standard_normal(k)]); x = np.arange(k)/SR; return s*np.sin(np.pi*x/x[-1])**2
def clap():
    k = int(.18*SR); s = rng.standard_normal(k)*env(k, .002, .04); return np.convolve(s, np.ones(6)/6, 'same')
def pluck(f, d=.45):   # marimba/pluck
    k = int(d*SR); x = np.arange(k)/SR
    return (np.sin(2*np.pi*f*x) + .35*np.sin(2*np.pi*f*4*x)*np.exp(-x*30) + .2*np.sin(2*np.pi*f*2*x))*env(k, .002, .16)
def baixo(f, d):
    k = int(d*SR); x = np.arange(k)/SR; s = np.sin(2*np.pi*f*x) + .3*np.sin(2*np.pi*2*f*x)
    return s*env(k, .01, .5)*np.clip((d - x)/.03, 0, 1)
def pad(fs, d):
    k = int(d*SR); x = np.arange(k)/SR; s = sum(np.sin(2*np.pi*f*x + np.sin(2*np.pi*.3*x)) for f in fs)
    return s*np.minimum(1, x/.4)*np.clip((d-x)/.4, 0, 1)
N = lambda m: 440*2**((m-69)/12)
prog = [(57, [69, 73, 76]), (54, [66, 69, 73]), (50, [62, 66, 69]), (52, [64, 68, 71])]  # A F#m D E
ritmo = [0, .75, 1.5, 2, 2.75, 3.5]           # padrão de pluck (sincopado, tropical)
barra = 4*bt; t = 0.0; k = 0
mel = [76, 78, 81, 80, 78, 76, 73, 76]
while t < dur:
    raiz, acorde = prog[k % 4]
    put(pad([N(m) for m in acorde], barra), t, .045, .045)
    for b in range(4):
        tb = t + b*bt
        put(kick(), tb, .55)
        put(hat(), tb + bt/2, .1, .14)
        if b in (1, 3): put(clap(), tb, .22)
        for s16 in range(4): put(shaker(), tb + s16*bt/4, .035*(1.4 if s16 % 2 else .8), .05*(1.4 if s16 % 2 else .8))
        put(baixo(N(raiz-12), bt*.45), tb + bt/2, .32)
    for r in ritmo:
        for j, m in enumerate(acorde):
            put(pluck(N(m+12)), t + r*bt, .07 if j % 2 else .05, .05 if j % 2 else .07)
    if k % 2 == 1:   # frase de melodia a cada 2 compassos
        for i, m in enumerate(mel):
            put(pluck(N(m+12), .3)*.9, t + i*bt/2, .05, .06)
    t += barra; k += 1
# ducking leve no kick (efeito "respirando"), fade in/out
x = np.arange(n)/SR; duck = 1 - .35*np.exp(-((x % bt)/.09))
L *= duck; R *= duck
fade = np.minimum(1, x/.8)*np.minimum(1, (dur - x)/1.2)
L *= fade; R *= fade
m = max(np.abs(L).max(), np.abs(R).max()); L, R = L/m*.8, R/m*.8
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([L, R], 1)*32767).astype('<i2').tobytes())
print('ok', out)
