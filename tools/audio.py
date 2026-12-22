"""python audio.py OUTDIR [names]  Original synthesised sound effects and Bulgarian-flavoured instrumental cues (no samples, no quotations)."""
import sys, os, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, lfilter
from multiprocessing import Pool
SR = 44100; OUT = sys.argv[1]; ONLY = set(sys.argv[2:]); R = np.random.default_rng(7); tt = lambda d: np.arange(int(d * SR)) / SR
def bp(x, a, b, o=2): return sosfilt(butter(o, [max(20, a), min(b, SR * .49)], 'band', fs=SR, output='sos'), x)
def lp(x, a, o=2): return sosfilt(butter(o, a, 'low', fs=SR, output='sos'), x)
def hp(x, a, o=2): return sosfilt(butter(o, a, 'high', fs=SR, output='sos'), x)
def ns(d): return R.standard_normal(int(d * SR))
def ex(d, k, a=.002): t = tt(d); return np.minimum(t / a, 1) * np.exp(-t * k)
def put(b, x, at, g=1.):
    i = int(at * SR); n = min(len(x), len(b) - i)
    if n > 0 and i >= 0: b[i:i + n] += x[:n] * g
    return b
def rev(x, d=1.2, w=.25, lo=300, hi=6000): h = bp(R.standard_normal(int(d * SR)), lo, hi) * np.exp(-tt(d) * 5.5 / d); h /= np.sqrt((h ** 2).sum()); y = np.r_[x, np.zeros(int(d * SR))]; return y + w * fftconvolve(y, h)[:len(y)]
def fm(d, f, r, i, k, a=.002): t = tt(d); return np.sin(2 * np.pi * f * t + i * np.exp(-t * k * 1.6) * np.sin(2 * np.pi * f * r * t)) * ex(d, k, a)
def modes(d, F, K, A): t = tt(d); return sum(a * np.sin(2 * np.pi * f * t + R.random() * 6) * np.exp(-t * k) for f, k, a in zip(F, K, A)) * np.minimum(t / .0008, 1)
def sweep(d, f0, f1, c=1.): t = tt(d); f = f0 * (f1 / f0) ** ((t / d) ** c); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def grains(d, n, lo, hi, k=(60, 260), g=(.2, 1), dist=1.):
    b = np.zeros(int(d * SR))
    for _ in range(n): L = .03 + R.random() * .05; f = lo * (hi / lo) ** R.random(); put(b, bp(ns(L), f * .7, f * 1.5) * ex(L, R.uniform(*k), .0006), (R.random() ** dist) * (d - .06), R.uniform(*g))
    return b
def growl(d, f, sub=.5, rough=30, vow=(300, 900, 2400), k=0):
    t = tt(d); fo = f * (1 + .10 * np.sin(2 * np.pi * 2.1 * t + 1) + .05 * lp(ns(d), 9) * 12); ph = np.cumsum(fo) / SR; s = 2 * ((ph) % 1) - 1 + sub * (2 * ((ph * .5) % 1) - 1); s *= 1 + .75 * np.sign(np.sin(2 * np.pi * rough * t + 3 * np.sin(5 * t))) * .5; s += .35 * ns(d); y = sum(bp(s, v * .8, v * 1.25) * g for v, g in zip(vow, (1, .8, .35))); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** .55; return np.tanh(y * e * 2.2)
S = {}
def sfx(f): S[f.__name__] = f; return f
for i in range(4):
    S[f'snow{i}'] = lambda i=i: grains(.30, 34, 900, 7000, dist=.8) * .8 + bp(ns(.30), 200, 1500) * np.sin(np.pi * np.clip(tt(.30) / .27, 0, 1)) ** 1.5 * .55
    S[f'wood{i}'] = lambda i=i: modes(.25, [95 + i * 9, 210 + i * 17, 420, 760], [34, 45, 70, 90], [1, .55, .3, .15]) + bp(ns(.25), 900, 3500) * ex(.25, 90) * .18
    S[f'punch{i}'] = lambda i=i: lp(ns(.25), 700 + i * 150) * ex(.25, 32) * 1.6 + sweep(.25, 170 - i * 12, 55) * ex(.25, 24) * 1.2 + bp(ns(.25), 1800, 5000) * ex(.25, 85) * .5
    S[f'squelch{i}'] = lambda i=i: sum(put(np.zeros(int(.45 * SR)), bp(ns(.16), 260 + 160 * j, 900 + 420 * j) * np.sin(np.pi * tt(.16) / .16) ** 2 * (1 + .8 * np.sin(2 * np.pi * (24 + 9 * j) * tt(.16))), .02 + .07 * j + R.random() * .03) for j in range(4 + i % 2))
for i in range(4):
    S[f'stone{i}'] = lambda i=i: lp(ns(.20), 420 + i * 60) * ex(.20, 46) * 1.1 + bp(ns(.20), 1500, 5200) * ex(.20, 120) * .30 + grains(.20, 9, 2200, 7000, (160, 420), dist=1.6) * .35
def chirp(d, f0, f1, n=1, gap=.09, vib=0.):
    b = np.zeros(int((d + gap) * n * SR) + 400)
    for i in range(n): t = tt(d); f = f0 + (f1 - f0) * (t / d) + vib * np.sin(2 * np.pi * 38 * t); put(b, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.4, i * (d + gap) * R.uniform(.9, 1.1), R.uniform(.6, 1))
    return b
@sfx
def splash(): return bp(ns(.8), 900, 6500) * ex(.8, 7, .03) * .8 + grains(.8, 60, 1200, 6000, (90, 300)) * .6
@sfx
def whoosh(): t = tt(.38); return bp(ns(.38), 350, 2600) * np.sin(np.pi * t / .38) ** 3
@sfx
def whoosh_big(): t = tt(.7); return (bp(ns(.7), 90, 700) * 1.8 + bp(ns(.7), 500, 1800) * .7) * np.sin(np.pi * t / .7) ** 3
@sfx
def pan(): return modes(1.6, [412, 1037, 1713, 2590, 3622, 4810], [4.2, 5, 7, 9, 12, 16], [1, .9, .7, .5, .35, .2]) * .8 + lp(ns(1.6), 900) * ex(1.6, 40)
@sfx
def radiator(): return rev(modes(2.2, [118, 233, 377, 611, 905, 1420, 2210], [2.2, 2.6, 3.2, 4.2, 6, 9, 13], [1.2, 1, .9, .7, .5, .35, .2]) + lp(ns(2.2), 500) * ex(2.2, 26) * 1.6, .9, .25)
@sfx
def clank(): return modes(.6, [640, 1430, 2350, 3900], [12, 15, 19, 26], [1, .7, .5, .3])
@sfx
def dish(): return sum(put(np.zeros(int(.6 * SR)), modes(.4, [2100 * r, 3480 * r, 5230 * r], [18, 24, 30], [1, .6, .3]), a) for a, r in ((0, 1), (.05, 1.17), (.11, .9), (.19, 1.05)))
@sfx
def glass(): return modes(1., [3120, 4890, 6750, 9100], [14, 18, 22, 30], [1, .7, .5, .3]) * .6 + hp(ns(1.), 4500) * ex(1., 26) + grains(1., 26, 3500, 11000, (70, 200), dist=1.6) * .8
@sfx
def crash(): return rev(lp(ns(1.6), 900) * ex(1.6, 7) * 2 + modes(1.6, [71, 143, 267, 431, 890, 1510], [6, 7, 9, 11, 14, 18], [1.4, 1.1, .9, .7, .5, .3]) + grains(1.6, 60, 1500, 9000, (40, 160), dist=1.4) * .8, .8, .2)
@sfx
def thud(): return sweep(.5, 110, 38) * ex(.5, 12) * 1.4 + lp(ns(.5), 380) * ex(.5, 20)
@sfx
def slam(): return lp(ns(.6), 1400) * ex(.6, 24) * 1.6 + modes(.6, [84, 163, 322, 590], [15, 18, 25, 32], [1.3, .9, .5, .3])
def creak_(d, f0, f1, n):
    b = np.zeros(int(d * SR)); at = 0.; i = 0
    while at < d - .05: u = at / d; f = f0 + (f1 - f0) * np.sin(np.pi * u) + R.uniform(-18, 18); put(b, modes(.05, [f, f * 2.1, f * 3.7], [60, 80, 110], [1, .7, .4]), at, .4 + .6 * np.sin(np.pi * u)); at += 1 / (n * (.6 + .9 * np.sin(np.pi * u))); i += 1
    return bp(b, 250, 5200)
@sfx
def door(): return put(put(np.zeros(int(1.1 * SR)), modes(.12, [1300, 2700], [50, 70], [1, .5]), .0, .5), creak_(.95, 420, 760, 62), .08, .8)
@sfx
def doorclose(): return put(creak_(.55, 560, 420, 50) * .5 if False else np.zeros(int(.8 * SR)), slam(), .12, .9)
@sfx
def gate(): return creak_(1.2, 780, 1420, 80) * .8 + put(np.zeros(int(1.2 * SR)), clank(), .0, .5)
@sfx
def latch(): return put(put(np.zeros(int(1.6 * SR)), clank(), 0, .7), creak_(1.35, 190, 420, 34), .15, 1.1)
@sfx
def cardoor(): return lp(ns(.5), 900) * ex(.5, 30) * 1.7 + modes(.5, [92, 188, 410, 1250], [16, 20, 34, 60], [1.4, .8, .4, .25])
@sfx
def carfall(): return put(put(crash()[:int(1.8 * SR)] * .6, clank(), .35, .7), clank(), .62, .5)
@sfx
def starter():
    d = 1.7; t = tt(d); y = bp(ns(d), 300, 1900) * (.5 + .5 * np.sin(2 * np.pi * 9.2 * t)) ** 2 + .6 * np.sign(np.sin(2 * np.pi * (88 + 20 * np.sin(2 * np.pi * 9.2 * t)) * t)) * .35; return lp(y, 2300) * np.minimum(t / .03, 1) * np.minimum((d - t) / .05, 1)
@sfx
def horn(): t = tt(.75); return np.tanh(2 * sum(np.sin(2 * np.pi * f * k * t) / k for f in (415, 523) for k in range(1, 8))) * np.minimum(t / .015, 1) * np.minimum((.75 - t) / .05, 1)
@sfx
def horn_big(): t = tt(1.3); return np.tanh(2.2 * sum(np.sin(2 * np.pi * f * k * t) / k for f in (139, 175, 208) for k in range(1, 10))) * np.minimum(t / .05, 1) * np.minimum((1.3 - t) / .12, 1)
@sfx
def burp(): return growl(.95, 72, .9, 17, (380, 720, 1700)) * np.minimum((.95 - tt(.95)) / .3, 1)
@sfx
def fart(): d = 1.7; t = tt(d); f = 88 + 26 * np.sin(2 * np.pi * 2.3 * t) + 18 * np.sin(2 * np.pi * 7.1 * t); ph = np.cumsum(f) / SR; return lp(np.tanh(3 * np.sin(2 * np.pi * ph) + 2 * np.sin(4 * np.pi * ph) + .5 * ns(d)) * (.6 + .4 * np.sin(2 * np.pi * 23 * t)), 900) * np.minimum(t / .02, 1) * np.minimum((d - t) / .5, 1)
@sfx
def gurgle():
    b = np.zeros(int(1.6 * SR))
    for _ in range(16): d = R.uniform(.05, .16); f = R.uniform(120, 420); put(b, sweep(d, f, f * R.uniform(1.3, 2.4)) * np.sin(np.pi * tt(d) / d) ** 2, R.uniform(0, 1.4), R.uniform(.3, 1))
    return b
@sfx
def slurp(): d = .7; t = tt(d); return bp(ns(d), 900, 4200) * (.5 + .5 * np.sin(2 * np.pi * (17 + 16 * t) * t)) * np.sin(np.pi * t / d) ** 1.2 + put(np.zeros(int(d * SR)), gurgle()[:int(.3 * SR)], .4, .5)
@sfx
def can(): return hp(ns(.45), 3000) * ex(.45, 11) + put(np.zeros(int(.45 * SR)), modes(.1, [2300, 4100], [50, 70], [1, .7]), 0, 1.2)
@sfx
def bite(): return grains(.28, 12, 700, 3800, (60, 140)) + lp(ns(.28), 500) * ex(.28, 30) * .4
@sfx
def cough(): return put(put(np.zeros(int(.95 * SR)), growl(.28, 160, .3, 55, (650, 1300, 2900)) + bp(ns(.28), 700, 3500) * ex(.28, 14) * 1.2, 0), growl(.3, 145, .3, 50, (600, 1200, 2700)) + bp(ns(.3), 700, 3300) * ex(.3, 13), .42, .85)
@sfx
def boing(): t = tt(.8); return np.sin(2 * np.pi * np.cumsum(180 + 130 * np.sin(2 * np.pi * (6 + 9 * t) * t) * np.exp(-t * 3)) / SR) * np.exp(-t * 4.5) + modes(.8, [330, 661], [6, 9], [.4, .2])
@sfx
def stretch(): d = .9; t = tt(d); return bp(np.sign(np.sin(2 * np.pi * np.cumsum(90 * (4.5 ** (t / d))) / SR)) * (.6 + .4 * ns(d)), 500, 3200) * np.sin(np.pi * t / d)
@sfx
def clack(): return sum(put(np.zeros(int(.5 * SR)), modes(.07, [1500 * r, 2900 * r], [70, 90], [1, .6]), i * .085) for i, r in enumerate((1, 1.12, .95, 1.07, 1)))
@sfx
def magic(): return rev(sum(put(np.zeros(int(1.3 * SR)), fm(.9, 520 * 2 ** (n / 12), 2.76, 2.2, 5), i * .06, .6) for i, n in enumerate((0, 1, 4, 5, 7, 8, 11, 12, 16))), 1.2, .4)
@sfx
def power(): d = 1.5; t = tt(d); return rev(sweep(d, 60, 420, 1.6) * np.sin(np.pi * t / d) + bp(ns(d), 300, 2500) * (t / d) ** 2 * np.minimum((d - t) / .1, 1) * .8, .8, .3)
@sfx
def curse(): d = 1.8; t = tt(d); return rev(growl(d, 58, .8, 11, (260, 620, 1900)) * .8 + sum(np.sin(2 * np.pi * f * t * (1 - .06 * t)) for f in (311, 330, 466)) * np.sin(np.pi * t / d) * .14, 1.2, .4)
@sfx
def stars(): return sum(put(np.zeros(int(1.1 * SR)), modes(.5, [2600 * r, 5210 * r], [8, 12], [1, .4]), i * .13) for i, r in enumerate((1, 1.19, .89, 1.12, 1.33)))
@sfx
def ding(): return modes(1.1, [1318, 2637, 3951], [4, 6, 9], [1, .4, .2])
@sfx
def tick(): return modes(.06, [1900, 3300], [80, 110], [1, .4])
@sfx
def select(): return put(modes(.3, [660, 1320], [16, 22], [1, .3]), modes(.22, [990, 1980], [18, 26], [1, .3]), .06)
@sfx
def fanfare(): return rev(sum(put(np.zeros(int(1.7 * SR)), sum(np.sin(2 * np.pi * 392 * 2 ** (n / 12) * k * tt(.5 if i < 3 else 1.1)) / k ** 1.3 for k in range(1, 8)) * ex(.5 if i < 3 else 1.1, 3.2, .015), i * .15) for i, n in enumerate((0, 4, 7, 12))), .9, .25)
@sfx
def fail(): return rev(sum(put(np.zeros(int(1.9 * SR)), sum(np.sin(2 * np.pi * 294 * 2 ** (n / 12) * k * tt(.45) + .4 * np.sin(2 * np.pi * 5.5 * tt(.45))) / k ** 1.2 for k in range(1, 7)) * ex(.45, 3., .02), i * .36) for i, n in enumerate((0, -1, -2, -3))), .9, .25)
@sfx
def heart(): return put(sweep(.8, 74, 42) * ex(.8, 15), sweep(.4, 66, 38) * ex(.4, 18), .22, .75)
@sfx
def spray(): t = tt(1.1); return bp(ns(1.1), 500, 6500) * np.minimum(t / .08, 1) * np.exp(-t * 2.8)
@sfx
def siren():
    d = 3.2; t = tt(d); f = np.where((t % .8) < .4, 960, 770); return np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * .8
@sfx
def portal(): d = 2.6; t = tt(d); return rev(growl(d, 38, 1., 7, (120, 290, 700)) + sweep(d, 52, 29) * np.sin(np.pi * t / d), 1.4, .45, 60, 3000)
@sfx
def click(): return modes(.05, [2600, 5200], [120, 150], [1, .5])
@sfx
def scrub(): d = .55; t = tt(d); return bp(ns(d), 1600, 6000) * (.5 + .5 * np.sin(2 * np.pi * 3.6 * t)) ** 1.5
@sfx
def pour(): return gurgle() * .8 + bp(ns(1.6), 700, 3000) * .15
@sfx
def snowfall_roof(): t = tt(1.4); return lp(ns(1.4), 900) * np.sin(np.pi * t / 1.4) ** 2 + put(np.zeros(int(1.4 * SR)), thud(), .8, .9)[:int(1.4 * SR)]
for n, a in dict(A=(66, .8, 21, (300, 700, 1700)), B=(180, .2, 44, (900, 1900, 3600)), C=(43, 1., 13, (170, 420, 1100)), D=(120, .5, 60, (520, 1500, 3100)), E=(150, .4, 33, (620, 1100, 2600)), F=(33, 1.2, 9, (130, 330, 860))).items():
    S['mon' + n] = lambda a=a: rev(growl(1.3 if a[0] > 50 else 2.1, a[0], a[1], a[2], a[3]), .9, .35, 80, 5000); S['hurt' + n] = lambda a=a: rev(growl(.5, a[0] * 1.6, a[1], a[2] * 1.7, [v * 1.35 for v in a[3]]), .5, .25)
@sfx
def clicks():
    b = np.zeros(int(1.2 * SR)); at = 0
    while at < 1.1: put(b, modes(.05, [R.uniform(900, 2600), R.uniform(2600, 5000)], [90, 120], [1, .5]), at, R.uniform(.3, 1)); at += R.uniform(.025, .14)
    return b
# ---------------------------------------------------------------- loops (periodic: noise is wrapped)
L = {}
def loop(d):
    def w(f): L[f.__name__] = (d, f); return f
    return w
def cn(d, a, b): n = int(d * SR); F = np.fft.rfft(R.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); return np.fft.irfft(F * np.exp(-.5 * (np.log2(np.maximum(f, 1) / np.sqrt(a * b)) / (np.log2(b / a) / 2)) ** 2), n) * 6
def per(d, ks, s=1.): t = tt(d); return sum(np.sin(2 * np.pi * k * t / d + p) for k, p in zip(ks, R.random(len(ks)) * 6)) / len(ks) * s
@loop(12)
def wind(): d = 12; return cn(d, 180, 900) * (.55 + .45 * per(d, (1, 2, 5), 1.6)) + cn(d, 700, 1500) * np.clip(per(d, (2, 3, 7), 1.5), 0, 1) * .8 + cn(d, 60, 200) * .6
@loop(16)
def summer():
    d = 16; t = tt(d); b = cn(d, 200, 1100) * .10 * (.6 + .4 * per(d, (1, 2, 3), 1.6)); cic = cn(d, 4300, 6400) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 31 * t)) * np.clip(np.sin(2 * np.pi * 31 * t) * 3, -1, 1)); b += cic * .11 * np.clip(per(d, (1, 2, 5), 1.8), 0, 1)
    for _ in range(26): f = R.uniform(2900, 4300); put(b, chirp(R.uniform(.045, .08), f, f * R.uniform(.82, 1.22), R.integers(1, 5), .08, 160), R.uniform(0, d - 1), R.uniform(.05, .26))
    for q in (3.2, 10.4): put(b, np.concatenate([lp(chirp(.24, 620, 640), 900), np.zeros(int(.02 * SR)), lp(chirp(.42, 610, 560), 900), np.zeros(int(.05 * SR)), lp(chirp(.22, 560, 540), 900)]), q, .16)
    return b
@loop(12)
def crickets():
    d = 12; t = tt(d); b = cn(d, 120, 700) * .05
    for f, r, g, p in ((4350, 2.25, .20, 0.), (4720, 1.75, .13, 1.1), (3980, 2.5, .10, 2.3)): b += np.sin(2 * np.pi * f * t) * np.clip(np.sin(2 * np.pi * r * t + p) * 3 - 1.2, 0, 1) * (.5 + .5 * np.sin(2 * np.pi * 58 * t)) * g
    return b
@loop(8)
def roadnoise(): return cn(8, 70, 420) + cn(8, 500, 2400) * .35
@loop(6)
def fire(): return cn(6, 60, 300) * (.7 + .3 * per(6, (5, 9, 14))) + np.roll(grains(6, 70, 900, 5000, (120, 400)), 0) * 1.2
@loop(4)
def hum(): t = tt(4); return sum(np.sin(2 * np.pi * 50 * k * t) / k for k in (1, 2, 3, 4, 6)) * .5 + cn(4, 300, 900) * .05
@loop(6)
def colony(): b = np.zeros(6 * SR); [put(b, g, a, .8) for a, g in ((.2, S['squelch1']()), (1.6, clicks()), (3.1, S['squelch2']()), (4.2, gurgle()))]; return b + cn(6, 60, 160) * (.5 + .5 * np.sin(2 * np.pi * tt(6) / 1.5)) * .8
@loop(10)
def abyss(): d = 10; t = tt(d); return cn(d, 35, 95) * 1.4 + sum(np.sin(2 * np.pi * f * t + 2 * np.sin(2 * np.pi * t * k / d)) for f, k in ((41, 1), (61.5, 2), (82.3, 3))) * .22 + cn(d, 400, 1100) * np.clip(per(d, (1, 3, 4), 1.4), 0, 1) * .35
@loop(10)
def stomach(): b = cn(10, 40, 130) * 1.2; [put(b, heart(), i * 1.0, 1.4) for i in range(10)]; [put(b, gurgle(), a, .5) for a in (1.3, 4.6, 7.2)]; return b
@loop(4)
def diesel(): t = tt(4); p = (t * 11.0) % 1; return lp(np.exp(-p * 9) * (cn(4, 80, 900) * .8 + np.sin(2 * np.pi * 55 * t)), 1800) + cn(4, 40, 160) * .7
# ---------------------------------------------------------------- instruments
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def accordion(m, d, v=1.): t = tt(d + .06); f = hz(m); y = sum((np.sin(2 * np.pi * f * k * t * 1.0026) + np.sin(2 * np.pi * f * k * t * .9975 + k)) / k ** (1.05 if k % 2 else 1.35) for k in range(1, 13) if f * k < 9000); return y * np.minimum(t / .035, 1) * np.clip((d + .06 - t) / .06, 0, 1) * v * .28
def clarinet(m, d, v=1., orn=True):
    t = tt(d + .04); f = hz(m) * (1 + .006 * np.sin(2 * np.pi * 5.6 * t) * np.clip(t * 4 - .4, 0, 1)); 
    if orn: f = f * np.where(t < .045, 2 ** (1 / 12), 1); f = lp(f, 60, 1) if len(f) > 50 else f; f[:200] = f[200]
    ph = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(ph * k) * a for k, a in ((1, 1), (2, .10), (3, .62), (4, .14), (5, .42), (7, .24), (9, .12), (11, .06))); return (y + .04 * bp(ns(d + .04), 1500, 6000)) * np.minimum(t / .02, 1) * np.clip((d + .04 - t) / .05, 0, 1) * v * .42
def pluck(m, d, v=1., br=.5):
    f = hz(m); n = int(SR / f); N = int((d + .25) * SR); x = np.zeros(N); x[:n] = lp(R.standard_normal(n), 3500 + 5000 * br, 1); y = lfilter([1], np.r_[1, np.zeros(n - 1), -.496, -.496], x); return y * np.clip((N - np.arange(N)) / (.1 * SR), 0, 1) * v * .8
def bass(m, d, v=1.): t = tt(d + .05); f = hz(m); return np.tanh(1.5 * (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .18 * np.sin(6 * np.pi * f * t))) * ex(d + .05, 2.2, .008) * np.clip((d + .05 - t) / .05, 0, 1) * v * .75
def bell(m, d, v=1.): return fm(d + 1.2, hz(m), 3.01, 1.1, 2.6) * v * .4
def pad(ms, d, v=1.): t = tt(d + 1.); y = sum(np.sin(2 * np.pi * hz(m) * q * t + 3 * R.random() + .3 * np.sin(2 * np.pi * (.2 + .07 * i) * t)) for i, m in enumerate(ms) for q in (1, 1.004, .5, 2.001)); return y * np.minimum(t / (d * .4), 1) * np.clip((d + 1 - t) / 1., 0, 1) * v * .1
def organ(m, d, v=1.): t = tt(d + .4); return sum(np.sin(2 * np.pi * hz(m) * k * t + k) * a for k, a in ((.5, .5), (1, 1), (2, .6), (3, .3), (4, .32), (8, .12))) * np.minimum(t / .12, 1) * np.clip((d + .4 - t) / .4, 0, 1) * v * .22
def tup(v=1.): return (sweep(.42, 125, 46) * ex(.42, 9) * 1.5 + lp(ns(.42), 900) * ex(.42, 45) * .5) * v
def tk(v=1.): return (bp(ns(.12), 1400, 5200) * ex(.12, 46) + modes(.12, [410], [40], [.5])) * v * .8
def dum(v=1.): return modes(.4, [92, 181], [9, 16], [1.6, .4]) * v
def tek(v=1.): return modes(.16, [540, 1130, 2100], [30, 44, 60], [1, .7, .5]) * v * .7 + bp(ns(.16), 2500, 8000) * ex(.16, 70) * v * .3
def shk(v=1.): return hp(ns(.09), 5000) * np.sin(np.pi * tt(.09) / .09) * v * .35
def song(beat, bars, parts, cyc, mix=None):
    """beat = seconds per smallest pulse, bars*cyc pulses; notes that ring past the end wrap to the start"""
    N = int(round(beat * bars * cyc * SR)); b = np.zeros(N + 4 * SR)
    for fn, seq, g in parts:
        for ev in seq:
            at, x = ev[0] * beat, fn(*ev[1:]); put(b, x, at, g)
    y = b[:N]; T = b[N:]; y[:len(T)] += T[:N] if len(T) > N else T; return y
def mel(txt, base, beat, start=0, v=1.):
    """'deg:len' tokens, '.' rest; degrees are semitones from base"""
    o = []; p = start
    for w in txt.replace('~', ' ').split():
        n, l = w.split(':'); l = float(l)
        if n != '.': o.append((p, base + int(n), l * beat * .94, v))
        p += l
    return o
M = {}
def cue(f): M[f.__name__] = f; return f
def chords(seq, cyc, hits, beat, v=.5, base=0): return [(i * cyc + h, base + n, beat * 1.4, v) for i, c in enumerate(seq) for h in hits for n in c]
Mi = lambda r: (r, r + 3, r + 7); Ma = lambda r: (r, r + 4, r + 7)
@cue
def road():   # rachenitsa, 7/8, D dorian
    b = .118; A = '0:2 2:2 3:1 5:1 7:1 9:2 7:2 5:1 3:1 2:1 3:2 5:2 3:1 2:1 0:1 2:2 -2:2 0:3 '; B = '7:2 7:2 9:1 10:1 9:1 12:2 10:2 9:1 7:1 5:1 7:1 5:1 3:2 5:1 3:1 2:1 0:2 0:2 0:3 '; C = '12:2 12:2 10:1 9:1 10:1 9:2 9:2 7:1 5:1 7:1 5:2 7:2 9:1 7:1 5:1 3:2 2:2 0:3 '
    form = A + A + B + B + C + A; n = 24; ch = [Mi(50), Ma(53), Mi(50), Ma(48)] * 2 + [Ma(53), Ma(48), Ma(55), Mi(50)] * 2 + [Ma(53), Ma(55), Mi(50), Ma(48)] + [Mi(50), Ma(53), Mi(50), Ma(48)]
    y = song(b, n, [(accordion, mel(form, 62, b), .55), (clarinet, [(p, m + 12, d, v) for p, m, d, v in mel(form, 62, b) if p >= 56 and p < 112], .30), (pluck, chords(ch, 7, (2, 4, 5), b, .4), .5), (bass, [(i * 7 + h, c[0] - 12 + o, b * 1.8, 1) for i, c in enumerate(ch) for h, o in ((0, 0), (4, 7))], .55), (tup, [(i * 7, 1.) for i in range(n)], .6), (tk, [(i * 7 + h, .8) for i in range(n) for h in (2, 4, 5, 6)], .32), (shk, [(i, .7) for i in range(n * 7)], .3)], 7); return y
@cue
def festive():   # slow 7/8 with bells
    b = .235; A = '4:2 7:2 9:3 7:2 4:2 2:3 4:2 5:2 7:3 4:2 2:2 0:3 '; B = '9:2 11:2 12:3 11:2 9:2 7:3 9:2 7:2 5:3 4:2 2:2 0:3 '; ch = [Ma(48), Mi(57), Ma(53), Ma(55)] + [Mi(57), Ma(53), Ma(55), Ma(48)] ; ch = ch + ch; return song(b, 16, [(bell, mel(A + B + A + B, 72, b), .55), (accordion, mel(A + B + A + B, 60, b), .22), (pluck, chords(ch, 7, (0, 2, 4), b, .5), .55), (bass, [(i * 7, c[0] - 12, b * 3, .7) for i, c in enumerate(ch)], .4), (shk, [(i * 7 + h, .8) for i in range(16) for h in (0, 2, 4)], .5)], 7)
@cue
def home(): b = .30; A = '0:2 3:1 5:2 7:1 5:2 3:1 2:3 0:2 2:1 3:2 5:1 3:2 2:1 0:3 '; ch = [Mi(57), Ma(53), Ma(60), Ma(55)] * 2; return song(b, 8, [(pluck, mel(A + A, 69, b), .6), (pluck, chords(ch, 6, (0, 2, 4), b, .4), .45), (accordion, [(i * 6, c[0], b * 5.6, .6) for i, c in enumerate(ch)], .22)], 6)
HZ = [0, 1, 4, 5, 7, 8, 10, 12, 13, 16]
@cue
def kyuchek():   # 9/8 (2+2+2+3), hijaz
    b = .125; d = lambda s: ' '.join(f"{HZ[int(w.split(':')[0])]}:{w.split(':')[1]}" for w in s.split()) + ' '; A = d('4:2 5:1 4:1 3:2 2:1 1:1 0:1 2:2 3:1 2:1 1:2 0:3 4:1 5:1 6:2 5:1 4:1 5:1 4:1 3:1 2:1 3:1 2:1 1:1 1:2 0:3 '); B = d('7:2 8:1 7:1 6:2 5:1 6:1 7:1 5:2 6:1 5:1 4:2 3:1 4:1 5:1 4:1 5:1 4:1 3:1 2:2 1:1 2:1 3:1 2:2 1:2 0:2 0:3 '); n = 16; ch = [(50, 57, 62)] * 2 + [Ma(51)] + [(50, 57, 62)]; ch = ch * 4; return song(b, n, [(clarinet, mel(A + B + A + B, 74, b), .62), (accordion, chords(ch, 9, (2, 4, 6, 7), b, .4, 0), .16), (bass, [(i * 9 + h, c[0] - 12, b * 1.7, 1) for i, c in enumerate(ch) for h in (0, 4, 6)], .6), (dum, [(i * 9 + h, v) for i in range(n) for h, v in ((0, 1), (4, .8))], .8), (tek, [(i * 9 + h, v) for i in range(n) for h, v in ((2, .9), (3, .4), (5, .4), (6, 1), (7, .5), (8, .8))], .55), (shk, [(i, .8) for i in range(n * 9)], .35)], 9)
@cue
def war():
    b = .112; d = lambda s: ' '.join(f"{HZ[int(w.split(':')[0])]}:{w.split(':')[1]}" for w in s.split()) + ' '; A = d('0:2 0:1 1:1 2:2 3:1 2:1 1:2 2:1 1:1 0:4 0:2 2:1 3:1 4:2 5:1 4:1 3:1 2:1 1:1 2:1 0:4 '); B = d('7:2 7:1 6:1 5:2 4:2 5:1 4:1 3:1 2:1 3:2 4:2 4:2 5:1 4:1 3:2 2:2 1:1 2:1 1:1 0:1 0:4 '); n = 16; ch = [Mi(45)] * 2 + [Ma(46), Mi(45)] ; ch = ch * 4; return song(b, n, [(clarinet, mel((A + B) * 4, 69, b), .42), (accordion, mel((A + B) * 4, 57, b), .32), (bass, [(i * 8 + h, c[0] - 12, b * 1.6, 1) for i, c in enumerate(ch) for h in (0, 3, 4, 6)], .7), (tup, [(i * 8 + h, v) for i in range(n) for h, v in ((0, 1), (3, .6), (4, .9))], .8), (tek, [(i * 8 + h, .8) for i in range(n) for h in (2, 5, 6, 7)], .5), (shk, [(i, .8) for i in range(n * 8)], .4)], 8)
@cue
def montage():   # one-shot, 30 s: fast pravo horo for the Moskvich run
    b = .098; A = '0:1 3:1 7:1 3:1 5:2 3:2 2:1 3:1 5:1 2:1 0:2 0:2 7:1 8:1 7:1 5:1 7:2 10:2 8:1 7:1 5:1 3:1 2:2 0:2 '; B = '12:2 12:1 10:1 8:2 7:2 8:1 7:1 5:1 3:1 5:2 7:2 10:2 10:1 8:1 7:2 5:2 7:1 5:1 3:1 2:1 0:4 '; n = 38; form = (A + A + B + B) * 3; ch = ([Mi(45), Ma(41), Ma(43), Mi(45)] * 10)[:n]; y = song(b, n, [(accordion, [x for x in mel(form, 69, b) if x[0] < n * 8 - 8], .42), (clarinet, [(p, m + 12, d, v) for p, m, d, v in mel(form, 69, b) if 64 <= p < n * 8 - 8], .34), (bass, [(i * 8 + h, c[0] - 12 + o, b * 1.7, 1) for i, c in enumerate(ch) for h, o in ((0, 0), (2, 7), (4, 0), (6, 7))], .75), (tup, [(i * 8 + h, 1) for i in range(n) for h in (0, 4)], .95), (tek, [(i * 8 + h, .8) for i in range(n) for h in (2, 3, 6, 7)], .5), (shk, [(i, .9) for i in range(n * 8)], .45), (pluck, chords(ch, 8, (1, 3, 5, 7), b, .5, 12), .4)], 8); t = tt(len(y) / SR); return y * np.clip((len(y) / SR - t) / 2.2, 0, 1)
@cue
def tense(): b = .5; return song(b, 24, [(pad, [(0, (45, 46, 52), 6, 1), (8, (44, 45, 51), 6, 1), (16, (45, 48, 52), 5, 1)], .9), (pluck, [(i * 4 + h, 57 + n, .8, .5) for i, n in enumerate((0, 1, 0, -1, 0, 3)) for h in (0, 1.5)], .4), (tk, [(i, .3) for i in range(24)], .25)], 1)
@cue
def siege():
    b = .30; n = 24; return song(b, n, [(pad, [(i * 16, c, 4.4, 1) for i, c in enumerate(((33, 34, 40), (32, 33, 39), (33, 36, 39), (31, 34, 38), (33, 34, 40), (30, 33, 36)))][:3], 1.2), (dum, [(i * 2 + h, v) for i in range(n) for h, v in ((0, 1), (.75, .6))], 1.1), (tup, [(i * 8, 1.2) for i in range(6)], 1.1), (tek, [(i * 4 + h, .6) for i in range(12) for h in (1.5, 2.5, 3, 3.5)], .4), (organ, [(i * 8 + h, 33 + m, .5, 1) for i in range(6) for h, m in ((0, 0), (3, 1), (5, 0), (6, -2))], .6), (clarinet, [(p, 57 + m, d, .8, False) for p, m, d in ((16, 0, 1.8), (22.5, 1, .8), (25, 0, 1.6), (32, 4, 1.5), (37, 1, 1.3), (42, 0, 1.6))], .3)], 2)
@cue
def cosmic(): b = .5; return song(b, 24, [(organ, [(i * 6 + j * .75, 45 + c + k, 2.2, .55) for i, c in enumerate((0, 5, -4, 3)) for j, k in enumerate((0, 7, 12, 14, 19, 14, 12, 7))], .5), (pad, [(i * 6, (33 + c, 45 + c, 52 + c), 2.4, 1) for i, c in enumerate((0, 5, -4, 3))], 1.), (bell, [(i * 3 + 1.5, 81 + m, 1.5, .5) for i, m in enumerate((0, 2, -3, 4, -1, 5, 0, 7))], .35)], 1)
def enc(k, y, br, loop_=0):
    y = np.asarray(y, float); y = hp(y, 28); y = y / (np.abs(y).max() + 1e-9); y = np.tanh(y * 1.25) / np.tanh(1.25) * .92
    if loop_: p = int(.12 * SR); y = np.r_[y[-p:], y, y[:p]]
    w = f'{OUT}/_{k}.wav'; sf.write(w, y.astype(np.float32), SR); subprocess.run(['/usr/bin/ffmpeg', '-v', 'error', '-y', '-i', w, '-ac', '1', '-c:a', 'libmp3lame', '-b:a', br, f'{OUT}/{k}.mp3'], check=True); os.remove(w)
def job(a):
    global R; k, kind = a; R = np.random.default_rng(sum(map(ord, k)) * 7 + len(k))
    if kind == 's': y = S[k](); y = np.r_[y, np.zeros(200)]; enc(k, y, '64k'); return k, [round(len(y) / SR, 3), 0]
    if kind == 'l': d, f = L[k]; y = f()[:int(d * SR)]; enc(k, y, '64k', 1); return k, [d, 1]
    y = M[k](); y = y if k == 'montage' else y; r = rev(y, 1.1, .16, 400, 5000); n = len(y); T = r[n:]; r = r[:n]; r[:len(T)] += T; enc('m_' + k, r, '112k', k != 'montage'); return 'm_' + k, [round(n / SR, 5), int(k != 'montage')]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); J = [(k, 's') for k in S] + [(k, 'l') for k in L] + [(k, 'm') for k in M]; J = [j for j in J if not ONLY or j[0] in ONLY]; p = f'{OUT}/audio.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    with Pool(4) as P:
        for k, v in P.imap_unordered(job, J): D[k] = v
    json.dump(dict(sorted(D.items())), open(p, 'w'), separators=(',', ':')); print(len(D), 'sounds', sum(os.path.getsize(f'{OUT}/{k}.mp3') for k in D) // 1024, 'KB'); print({k: v[0] for k, v in D.items() if k[:2] == 'm_'})
