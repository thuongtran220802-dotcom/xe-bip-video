import numpy as np, random, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SR = 44100
import importlib
EP = importlib.import_module(os.environ['EP'])
import render as R_
SCENES, STARTS, TOTAL, FRIENDS = R_.SCENES, R_.STARTS, R_.TOTAL, R_.FRIENDS

N = int((TOTAL + 1) * SR)
music = np.zeros(N, np.float32)
sfx = np.zeros(N, np.float32)
rng = np.random.default_rng(1)

def add(buf, t, sig, gain=1.0):
    i = int(t * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[:j - i] * gain

def env(n, a=0.005, d=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / a)
    if d: e *= np.exp(-t / d)
    return e

def tone(f, dur, kind='sine', d=None, a=0.005):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == 'sine': s = np.sin(2 * np.pi * f * t)
    elif kind == 'marimba': s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t / 0.05)
    elif kind == 'square': s = np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + 0.5 * np.sin(2 * np.pi * f * t)
    elif kind == 'tri': s = 2 / np.pi * np.arcsin(np.sin(2 * np.pi * f * t))
    elif kind == 'bell': s = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.15)
    e = env(n, a, d)
    rel = min(n, int(0.02 * SR)); e[-rel:] *= np.linspace(1, 0, rel)
    return (s * e).astype(np.float32)

def noise(dur, d=None, lp=None):
    n = int(dur * SR)
    s = rng.standard_normal(n).astype(np.float32)
    if lp:  # simple one-pole lowpass
        a = math.exp(-2 * math.pi * lp / SR)
        out = np.empty_like(s); y = 0.0
        # vectorized via lfilter-like loop in chunks (acceptable lengths)
        from scipy.signal import lfilter
        out = lfilter([1 - a], [1, -a], s).astype(np.float32)
        s = out * 3
    return s * env(n, 0.005, d)

def midi(m): return 440 * 2 ** ((m - 69) / 12)

# ---------------- music ----------------
BPM = 112; beat = 60 / BPM; bar = 4 * beat
progs = [[0, 5, 7, 0], [9, 5, 7, 0], [0, 9, 5, 7], [5, 7, 0, 0]]
chord_tones = {0: [60, 64, 67], 5: [65, 69, 72], 7: [67, 71, 74], 9: [69, 72, 76]}
scale = [60, 62, 64, 67, 69, 72, 74, 76]

def phrase_melody(seed):
    r = random.Random(seed)
    notes = []
    for b in range(4):
        for k in range(8):
            if r.random() < 0.28 and k % 2 == 1: continue
            notes.append((b, k, r.choice(scale)))
    return notes

phrases = {s: phrase_melody(s) for s in range(4)}
end_music = TOTAL - 0.5
t = 0.0; barn = 0
while t < end_music:
    sec = int(t // 30) % 4
    prog = progs[(barn // 4) % 4]
    root = prog[barn % 4]
    # bass
    for k in (0, 2):
        add(music, t + k * beat, tone(midi(36 + root), beat * 1.6, 'tri', d=0.5), 0.22)
    # chord stabs (off-beats)
    for k in (1, 3):
        for m in chord_tones[root]:
            add(music, t + k * beat, tone(midi(m), 0.25, 'sine', d=0.12), 0.05)
    # drums
    for k in range(4):
        n = int(0.15 * SR); tt = np.arange(n) / SR
        kick = np.sin(2 * np.pi * (110 * np.exp(-tt * 25) + 45) * tt) * np.exp(-tt * 18)
        if k in (0, 2): add(music, t + k * beat, kick.astype(np.float32), 0.35)
        if k in (1, 3): add(music, t + k * beat, noise(0.12, d=0.04), 0.06)
        for h in (0, 0.5):
            add(music, t + (k + h) * beat, noise(0.04, d=0.008), 0.03)
    # melody
    mel = phrases[(barn // 4 + sec) % 4]
    for (b, k, m) in mel:
        if b == barn % 4:
            add(music, t + k * beat / 2, tone(midi(m + 12), beat * 0.6, 'marimba', d=0.18), 0.12)
    t += bar; barn += 1

# fade music out at end
fo0 = int((TOTAL - 3.2) * SR)
music[fo0:] *= np.linspace(1, 0, len(music) - fo0) ** 2

# ---------------- sfx ----------------
def horn(t0, g=0.32):
    for k in range(2):
        s = tone(440, 0.16, 'square', a=0.01) + tone(554, 0.16, 'square', a=0.01)
        add(sfx, t0 + k * 0.22, s, g * 0.5)

def pop(t0, g=0.25):
    n = int(0.09 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (300 + 1800 * tt / 0.09) * tt) * np.exp(-tt * 40)
    add(sfx, t0, s.astype(np.float32), g)

def tada(t0, g=0.25):
    for k, m in enumerate([72, 76, 79, 84]):
        add(sfx, t0 + k * 0.09, tone(midi(m), 0.6 if k == 3 else 0.2, 'bell', d=0.3), g)

def ding(t0, m=84, g=0.28):
    add(sfx, t0, tone(midi(m), 1.0, 'bell', d=0.35), g)

def tick(t0, g=0.3):
    add(sfx, t0, tone(1200, 0.06, 'sine', d=0.015), g)

def whoosh(t0, g=0.25, dur=0.8):
    n = int(dur * SR)
    s = noise(dur, lp=1200)
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    add(sfx, t0, s * e, g)

def siren(t0, dur, g=0.08):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = 750 + 250 * np.sign(np.sin(2 * np.pi * 1.0 * tt))
    ph = np.cumsum(2 * np.pi * f / SR)
    s = 2 / np.pi * np.arcsin(np.sin(ph))
    e = np.minimum(1, tt / 0.3) * np.minimum(1, (dur - tt) / 0.3)
    add(sfx, t0, (s * e).astype(np.float32), g)

def hiss(t0, dur, g=0.12, lp=4000):
    n = int(dur * SR)
    s = noise(dur, lp=lp)
    tt = np.arange(n) / SR
    e = np.minimum(1, tt / 0.3) * np.minimum(1, (dur - tt) / 0.5)
    add(sfx, t0, s * e, g)

def thud(t0, g=0.4):
    n = int(0.25 * SR); tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (90 * np.exp(-tt * 10) + 40) * tt) * np.exp(-tt * 14)
    add(sfx, t0, s.astype(np.float32), g)

def jingle(t0, g=0.14):
    mel = [76, 79, 84, 79, 81, 79, 76, 72, 74, 76, 79, 76]
    for k, m in enumerate(mel):
        add(sfx, t0 + k * 0.25, tone(midi(m), 0.4, 'bell', d=0.25), g)

def sting(t0, g=0.22):
    for k, m in enumerate([50, 53, 56, 59]):          # tense diminished chord, brassy
        add(sfx, t0 + 0.02 * k, tone(midi(m), 1.3, 'square', d=0.5, a=0.01), g * 0.35)
    for k in range(3): thud(t0 + 0.18 * k, 0.45)

def cheer(t0, g=0.16):
    tada(t0, 0.3)
    hiss(t0, 1.8, g, lp=3000)
    for k in range(6): pop(t0 + 0.12 * k + 0.1, 0.2)

def drumroll(t0, dur, g=0.12):
    n = int(dur / 0.06)
    for k in range(n): add(sfx, t0 + k * 0.06, noise(0.05, d=0.02, lp=900), g * (0.5 + 0.5 * k / n))
    thud(t0 + dur, 0.5)

for si, (kind, dur, arg) in enumerate(SCENES):
    S = STARTS[si]
    if hasattr(R_, 'SEG_O2N'):
        class _M(float):
            def __add__(self, x, _S0=float(S), _k=kind, _d=dur):
                if _k == 'intro': return _S0 + x if x < _d else 1e9
                if _k == 'final':
                    n = R_.FIN_O2N(x); return _S0 + n if n is not None else 1e9
                return _S0 + x
        S = _M(S)
    if kind == 'intro':
        for k in range(8): whoosh(S + 0.3 + 0.45 * k + 0.25, 0.18, 0.5)
        siren(S + 1.2, 2.5, 0.05); pop(S + 0.15, 0.35); pop(S + 1.1, 0.3)
        thud(S + 4.35, 0.6); thud(S + 4.75, 0.5); tada(S + 4.4, 0.32); whoosh(S + 5.4, 0.2, 0.6)
        horn(S + 7.6); pop(S + 9); pop(S + 13); tada(S + 17); pop(S + 22)
        horn(S + 27); whoosh(S + 27.3, dur=1.2)
    elif kind == 'seg':
        f = FRIENDS[arg]; k = f['kind']
        S0 = S
        class _S(float):
            def __add__(self, x):
                loc = x if x < 18 else x - 6
                if hasattr(R_, 'SEG_O2N'):
                    n = R_.SEG_O2N(loc); return float(S0) + n if n is not None else 1e9
                return float(S0) + loc
        S = _S(S0)
        horn(S + 0.3); pop(S + 3); pop(S + 10); pop(S + 13); whoosh(S + 24, 0.15, 0.6)
        # --- drama ---
        sting(S + 0.2); whoosh(S + 5.9, 0.3, 0.7); horn(S + 6.4, 0.3)
        cheer(S + 37.0)
        drumroll(S + 47.6, 4.4)
        if k == 'fire': hiss(S + 27, 8.5, 0.10); siren(S + 26, 10)
        if k == 'bus':
            for i in range(4): pop(S + 27 + 1.5 * i, 0.3)
            if getattr(EP, 'HORN3', False):
                for i in range(3): horn(S + 27.3 + i, 0.28)
        if k == 'delivery' and getattr(EP, 'HORN3', False):
            for i in range(3): horn(S + 27.3 + i, 0.25)
        if k == 'police': siren(S + 26, 10)
        if k == 'garbage':
            for i in range(4): whoosh(S + 27 + 2.2 * i, 0.12, 0.6); thud(S + 28.3 + 2.2 * i, 0.3)
        if k == 'amb': siren(S + 26, 10)
        if k == 'ice': jingle(S + 26.3); jingle(S + 29.5)
        if k == 'delivery':
            for i in range(4): thud(S + 27.6 + 2 * i)
        if k == 'dump': hiss(S + 27, 8, 0.12, lp=600)
        if k == 'sail':
            for i in range(3): whoosh(S + 27 + 3.2 * i, 0.2, 1.2)
        if k == 'speed': hiss(S + 26.5, 9, 0.10, lp=900)
        if k == 'ship':
            for i in range(3):
                for j in range(2):
                    add(sfx, S + 27 + 3.2 * i + 0.75 * j, tone(196, 0.6, 'square', a=0.03) + tone(247, 0.6, 'square', a=0.03), 0.12)
        if k == 'heli':
            for i in range(110): thud(S + 26.5 + i / 11, 0.12)
        if k == 'sub':
            for i in range(16): pop(S + 26.5 + 0.6 * i, 0.15)
        if k == 'fish':
            for b0 in (26.5, 34.5):
                for i in range(10): tick(S + b0 + 0.13 * i, 0.22)
            for i in range(4): pop(S + 27.5 + i, 0.3)
        if k == 'balloon': hiss(S + 26.5, 9, 0.12, lp=1500)
        if k in ('circle', 'square', 'tri', 'rect', 'star', 'heart', 'oval', 'diamond'):
            for i in range(3): pop(S + 27.8 + 1.1 * i, 0.3); ding(S + 27.85 + 1.1 * i, 79 + 3 * i, 0.15)
            tada(S + 32.6, 0.2)
        if k in ('banana', 'apple', 'orangef', 'melon', 'mango', 'grape', 'straw', 'dragon'):
            for i in range(3): pop(S + 26.5 + 0.75 * i, 0.3); ding(S + 26.55 + 0.75 * i, 79 + 3 * i, 0.15)
            tada(S + 32.6, 0.2)
        if k == 'cyclo':
            for i in range(2): ding(S + 27 + 3.2 * i, 84, 0.18); ding(S + 27.35 + 3.2 * i, 79, 0.18)
        if k == 'sweep': hiss(S + 26.5, 9, 0.09, lp=1200)
        if k == 'water': hiss(S + 26.5, 9, 0.10, lp=2500)
        if k == 'bucket':
            for i in range(3): tick(S + 27.2 + 0.4 * i, 0.3)
            tada(S + 30.5, 0.2)
        if k == 'tram':
            for i in range(2):
                for j in range(2): ding(S + 27 + 3.2 * i + 0.3 * j, 88, 0.16)
        if k in ('cat', 'dog', 'hen', 'duck', 'cow', 'pig', 'goat', 'frog'):
            for i in range(3): pop(S + 26.6 + 0.9 * i, 0.3); ding(S + 26.65 + 0.9 * i, 79 + 3 * i, 0.15)
            tada(S + 32.6, 0.2)
        if k in ('log', 'milk', 'veg', 'mail', 'bread', 'balloon'):
            for i in range(3): pop(S + 27.5 + i, 0.3); ding(S + 27.55 + i, 79 + 3 * i, 0.15)
        if k == 'jeep': hiss(S + 26.5, 9, 0.10, lp=500)
        if k == 'dozer':
            hiss(S + 26.5, 9, 0.10, lp=400)
            for i in range(3): thud(S + 27 + 3.2 * i, 0.35)
        if k == 'tow': whoosh(S + 26.3, 0.2, 1.2); thud(S + 27.6, 0.4)
        if k == 'cable':
            for i in range(24): tick(S + 26.5 + 0.45 * i, 0.12)
        if k == 'glider':
            for i in range(3): whoosh(S + 27 + 3.2 * i, 0.22, 1.4)
        # ---- Tập 19: tàu hỏa ----
        if k == 'steam':
            for i in range(3):
                for j in range(2):
                    add(sfx, S + 26.8 + 3.0 * i + 0.45 * j, tone(523, 0.4, 'square', a=0.03) + tone(659, 0.4, 'square', a=0.03), 0.10)
            for i in range(20): whoosh(S + 26.4 + 0.55 * i, 0.08, 0.3)
        if k == 'bullet':
            for i in range(3): whoosh(S + 27.4 + 1.2 * i, 0.3, 0.9)
            hiss(S + 26.3, 11, 0.06, lp=900)
        if k in ('metro', 'cargo', 'auto'):
            for i in range(3): pop(S + 27.5 + i, 0.3); ding(S + 27.55 + i, 79 + 3 * i, 0.15)
            if k == 'metro':
                for i in range(2): ding(S + 32.5 + 0.4 * i, 88 - 4 * i, 0.18)
            else:
                for i in range(3): thud(S + 32.5 + 0.5 * i, 0.3)
        if k == 'goong':
            for i in range(3): tick(S + 27.25 + 1.2 * i, 0.4); thud(S + 27.25 + 1.2 * i, 0.25)
            tada(S + 31.0, 0.2)
        if k == 'mono': hiss(S + 26.3, 11, 0.07, lp=700)
        if k == 'sleep':
            for i, m in enumerate([72, 76, 79, 76, 72, 67]): add(sfx, S + 32.5 + 0.5 * i, tone(midi(m), 0.6, 'bell', d=0.4), 0.12)
        # ---- Tập 20: nhạc cụ ----
        if k == 'trong':
            for i in range(3): thud(S + 27.5 + i, 0.7)
            for i in range(6): thud(S + 32.6 + 0.35 * i, 0.55 if i % 2 == 0 else 0.35)
        if k == 'piano':
            for i, m in enumerate([60, 62, 64]): add(sfx, S + 27.5 + i, tone(midi(m), 0.9, 'marimba', d=0.5), 0.35)
            for i, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72]): add(sfx, S + 32.6 + 0.3 * i, tone(midi(m), 0.6, 'marimba', d=0.35), 0.3)
        if k == 'ghita':
            for i, m in enumerate([52, 57, 62]): add(sfx, S + 27.5 + i, tone(midi(m), 1.2, 'tri', d=0.5), 0.35)
            for i, m in enumerate([55, 59, 62, 67, 62, 59]): add(sfx, S + 32.6 + 0.3 * i, tone(midi(m), 0.8, 'tri', d=0.4), 0.3)
        if k == 'ken':
            for i, m in enumerate([67, 67, 72]): add(sfx, S + 27.5 + i, tone(midi(m), 0.45, 'square', a=0.02), 0.10)
            for i, m in enumerate([67, 72, 76, 79, 76, 79]): add(sfx, S + 32.6 + 0.3 * i, tone(midi(m), 0.28, 'square', a=0.02), 0.09)
        if k == 'sao':
            for i, m in enumerate([79, 81, 83]): add(sfx, S + 27.5 + i, tone(midi(m), 0.7, 'sine', a=0.05), 0.2)
            for i, m in enumerate([76, 79, 81, 79, 76, 74, 76]): add(sfx, S + 32.6 + 0.3 * i, tone(midi(m), 0.32, 'sine', a=0.03), 0.18)
        if k == 'chuong':
            for i in range(3): ding(S + 27.5 + i, [84, 88, 91][i], 0.3)
            for i in range(6): ding(S + 32.6 + 0.3 * i, 84 + (i % 2) * 4, 0.22)
        if k == 'danbau':
            for i, (m0, m1) in enumerate([(60, 64), (64, 67), (67, 60)]):
                n = int(1.0 * SR); tt = np.arange(n) / SR
                f = midi(m0) + (midi(m1) - midi(m0)) * np.clip((tt - 0.25) / 0.3, 0, 1)
                sg = np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt * 2.2) * (1 + 0.15 * np.sin(2 * np.pi * 6 * tt))
                add(sfx, S + 27.5 + i, sg.astype(np.float32), 0.3)
            for i, m in enumerate([67, 69, 72, 69, 67]):
                add(sfx, S + 32.6 + 0.4 * i, tone(midi(m), 0.6, 'sine', d=0.4), 0.25)
        if k == 'dango':
            for i, m in enumerate([72, 74, 76]): add(sfx, S + 27.5 + i, tone(midi(m), 0.7, 'marimba', d=0.3), 0.35)
            for i, m in enumerate([72, 74, 76, 77, 79, 81, 83, 84]): add(sfx, S + 32.6 + 0.25 * i, tone(midi(m), 0.5, 'marimba', d=0.25), 0.3)
        # ---- Tập 21: Giáng sinh ----
        if k in ('tree', 'gift', 'cake', 'cocoa'):
            for i in range(3): pop(S + 27.5 + i, 0.3); ding(S + 27.55 + i, 79 + 3 * i, 0.15)
            for i, m in enumerate([76, 76, 76, 76, 76, 76, 76, 79, 72, 74, 76]):
                add(sfx, S + 32.4 + 0.25 * i, tone(midi(m), 0.3, 'bell', d=0.25), 0.10)
        if k == 'plow':
            for i in range(3): whoosh(S + 27.2 + 1.2 * i, 0.25, 0.7); thud(S + 27.25 + 1.2 * i, 0.3)
            tada(S + 31.2, 0.2)
        if k == 'sled':
            for i in range(3): whoosh(S + 27.4 + 1.2 * i, 0.3, 0.9)
            for i in range(30): ding(S + 26.4 + 0.3 * i, 96 + (i % 2) * 3, 0.05)
        if k == 'light':
            for i in range(8): ding(S + 26.8 + 0.4 * i, [72, 76, 79, 84][i % 4], 0.12)
        if k == 'sing':
            for i, m in enumerate([67, 69, 71, 72, 74, 76]): add(sfx, S + 27.5 + 0.5 * i, tone(midi(m), 0.45, 'marimba', d=0.3), 0.25)
            for i in range(8): ding(S + 30.8 + 0.25 * i, 91 + (i % 2) * 2, 0.10)
        # ---- Tập 22: rau củ ----
        if k in ('carrot', 'tomato', 'corn', 'pumpkin', 'cabbage', 'potato', 'cucumber', 'pepper'):
            for i in range(3): pop(S + 27.5 + i, 0.3); ding(S + 27.55 + i, 79 + 3 * i, 0.15)
            tada(S + 32.6, 0.2)
        pop(S + 32); pop(S + 38); whoosh(S + 42, 0.25, 1.0); horn(S + 42.2, 0.2); pop(S + 45)
        for i in range(3): tick(S + 48 + 1.34 * i)
        ding(S + 52); tada(S + 52.2)
    elif kind == 'review':
        tada(S + 0.2)
        for i in range(4): pop(S + 2 + 4 * i); ding(S + 2.1 + 4 * i, 79 + 2 * i, 0.18)
    else:
        tada(S + 0.2)
        for i in range(9):
            whoosh(S + 3 + 4.5 * i + 1.3, 0.12, 1.4)
            if i == 0: horn(S + 3 + 4.5 * i + 2)
        tada(S + 42)
        for i in range(9): ding(S + 46 + 1.1 * i, 72 + [0, 2, 4, 5, 7, 9, 11, 12, 14][i], 0.2)
        tada(S + 57); horn(S + 63.5)

mix = music * 0.55 + sfx
peak = np.max(np.abs(mix))
mix = mix / max(peak, 1e-6) * 0.6
mix = mix[:int(TOTAL * SR)]
stereo = np.stack([mix, mix], 1)
pcm = (np.clip(stereo, -1, 1) * 32767).astype(np.int16)
import wave
with wave.open(EP.CFG['out'] + '/audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok', TOTAL, peak)
