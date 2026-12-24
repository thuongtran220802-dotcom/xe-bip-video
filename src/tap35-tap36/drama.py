"""Dramatic beats for every friend segment (local seg time t, 0..51 s):
  0.2–3.0  SỰ CỐ: red alarm pulse at screen edges, shaking camera, big warning text (f['alarm'])
  6.0–6.7  CỨU TINH: friend rushes in, zoom punch + speed lines + hero text (f['hero'])
  20–30    HÀNH ĐỘNG: slow push-in (camera dolly)
  30–32.5  THÀNH CÔNG: 'HOAN HÔ!' burst, confetti, zoom bounce
  42–46    ĐẾM NGƯỢC: heartbeat zoom pulse each count
Intro 0–4.3: shake on 'BÉ ƠI!'."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ALARMS = ['ÔI KHÔNG!', 'CÓ CHUYỆN RỒI!', 'CỨU VỚI!', 'NGUY RỒI!']
HEROES = ['TỚ ĐẾN ĐÂY!', 'ĐỪNG LO!', 'CÓ TỚ ĐÂY!', 'ĐỂ TỚ GIÚP!']
_red = {}


def red_edges(W, H):
    if 'r' not in _red:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((x - W / 2) / (W * 0.55)) ** 2 + ((y - H / 2) / (H * 0.55)) ** 2)
        _red['r'] = np.clip((r - 0.6) / 0.5, 0, 1)[..., None]
    return _red['r']


def alarm_tint(frame, a):
    arr = np.asarray(frame, np.float32)
    m = red_edges(*frame.size) * a
    arr = arr * (1 - m) + np.array([235, 30, 40], np.float32) * m
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def zoom(frame, z, cx=None, cy=None):
    if abs(z - 1) < 1e-3: return frame
    W, H = frame.size
    cx = W / 2 if cx is None else cx; cy = H / 2 if cy is None else cy
    w, h = W / z, H / z
    x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
    return frame.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


def shake(frame, amp, t):
    if amp < 0.5: return frame
    dx = int(amp * math.sin(t * 61)); dy = int(amp * 0.7 * math.cos(t * 47))
    out = frame.copy()
    out.paste(frame, (dx, dy))
    return out


def speed_lines(frame, a, seed=3):
    d = ImageDraw.Draw(frame, 'RGBA')
    W, H = frame.size
    import random
    rnd = random.Random(seed)
    for _ in range(40):
        ang = rnd.uniform(0, 2 * math.pi)
        r0 = rnd.uniform(0.55, 0.7) * W; r1 = r0 + rnd.uniform(150, 400)
        d.line([(W / 2 + r0 * math.cos(ang), H / 2 + r0 * math.sin(ang) * 0.6),
                (W / 2 + r1 * math.cos(ang), H / 2 + r1 * math.sin(ang) * 0.6)],
               fill=(255, 255, 255, int(170 * a)), width=rnd.randint(4, 10))


def install(R, C, art):
    rf0 = R.render_frame
    W, H = art.W, art.H

    def big(frame, s, col, tl, y=300, sz=150, x=None):
        im = C.fit_text(s, sz, col, 1700, 14)
        sc = R.back_out(tl / 0.25) * (1 + 0.06 * math.sin(tl * 18))
        R.paste_scaled(frame, im, W / 2 if x is None else x, y, sc)

    def rf(si, t, cache):
        kind, dur, arg = R.SCENES[si]
        frame = rf0(si, t, cache)
        if kind == 'intro':
            if 0.15 < t < 1.2: frame = shake(frame, 14 * (1.2 - t), t)
            return frame
        if kind != 'seg': return frame
        f = R.FRIENDS[arg]
        if hasattr(R, 'SEG_N2O'): t = R.SEG_N2O(t)
        al = f.get('alarm') or ALARMS[arg % len(ALARMS)]
        he = f.get('hero') or HEROES[arg % len(HEROES)]
        z = 1.0
        if 0.2 <= t < 3.0:
            tl = t - 0.2
            a = (0.55 + 0.45 * math.sin(tl * 11)) * min(1, tl / 0.2) * min(1, (2.8 - tl) / 0.4)
            frame = alarm_tint(frame, 0.95 * a)
            big(frame, al, (255, 70, 60), tl, y=330, sz=160)
        if 6.0 <= t < 6.9:
            p = (t - 6.0) / 0.9
            speed_lines(frame, 1 - p, seed=int(t * 30))
            z = 1 + 0.10 * (1 - p) ** 2
        if 6.3 <= t < 8.8:
            big(frame, he, (255, 215, 60), t - 6.3, y=250, sz=120)
        if 20 <= t < 30:
            z = max(z, 1 + 0.05 * R.ease_in_out((t - 20) / 10))
        if 31 <= t < 33.6:
            tl = t - 31
            z = 1.05 - 0.05 * R.ease_in_out(tl / 2.6) + 0.04 * math.exp(-tl * 5)
            R.confetti(frame, tl * 2, n=70, seed=11 + arg)
            big(frame, 'HOAN HÔ!', (255, 215, 60), tl, y=330, sz=150, x=520)
        if 42 <= t < 46:
            ph = ((t - 42) % 1.34) / 1.34
            z = 1 + 0.035 * math.exp(-ph * 6)
        frame = zoom(frame, z, W / 2, H * 0.55)
        if 0.2 <= t < 2.2:
            frame = shake(frame, 16 * (2.2 - t) / 2, t)
        if 31 <= t < 31.5:
            frame = shake(frame, 10, t)
        return frame
    return rf
