"""Synthesize the Vietnamese voiceover and mix it with music/sfx (ducking)."""
import sys, os, wave, subprocess, io
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
EP = importlib.import_module(os.environ['EP'])
import common as C
import render as R_
SCENES, STARTS, TOTAL, FRIENDS = R_.SCENES, R_.STARTS, R_.TOTAL, R_.FRIENDS
from piper import PiperVoice
from piper.config import SynthesisConfig

MODEL = os.environ.get('VI_MODEL', '/home/claude/tts/vits-piper-vi_VN-vais1000-medium/vi_VN-vais1000-medium.onnx')
SR = 44100
V = PiperVoice.load(MODEL)

ACT = {
    'fire': 'Xe cứu hỏa phun nước dập lửa. Xì xì xì!',
    'bus': 'Xe buýt chở các bạn nhỏ đi học. Một bạn, hai bạn, ba bạn, bốn bạn!',
    'police': 'Xe cảnh sát giữ an toàn cho mọi người. Ò e ò e!',
    'garbage': 'Xe rác gom rác, giữ cho đường phố sạch sẽ. Một túi, hai túi, ba túi, bốn túi!',
    'amb': 'Xe cứu thương chở người bệnh đến bệnh viện. Ò e ò e!',
    'ice': 'Xe kem bán kem mát lạnh. Kem dâu, kem vani, kem sô cô la!',
    'delivery': 'Xe tải chở hàng đi khắp nơi. Một thùng, hai thùng, ba thùng, bốn thùng!',
    'dump': 'Xe ben chở cát để xây nhà. Ào ào ào!',
}
PITCH = {'N': 1.0, 'B': 1.22, 'fire': 0.86, 'bus': 0.95, 'police': 0.9, 'garbage': 0.88, 'amb': 1.05,
         'ice': 1.14, 'delivery': 0.97, 'dump': 0.82}
NUMS = ['Một', 'Hai', 'Ba', 'Bốn', 'Năm', 'Sáu', 'Bảy', 'Tám', 'Chín']


def lc(s): return s.lower()
def cap(s): return s[0].upper() + s[1:]


def lines_old():
    L = []  # (global_time, role, text, window)
    for si, (kind, dur, arg) in enumerate(SCENES):
        S = STARTS[si]
        if kind == 'intro':
            loc = [(0.3, 'N', 'Bé ơi! Có tám bạn xe đang chờ bé đó!'),
                   (4.6, 'N', 'Xe Bíp nhỏ đi phiêu lưu!'), (6.3, 'N', 'Cùng học màu sắc nhé!'),
                   (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là Bíp, xe con màu cam!'),
                   (17.2, 'N', 'Bíp là xe con. Bíp có màu, cam! Các bạn nói theo nào: màu cam!'),
                   (22, 'B', 'Hôm nay tớ đi tìm bạn mới. Các bạn đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')]
        elif kind == 'seg':
            f = FRIENDS[arg]; k = f['kind']; c = lc(f['color']); sh = f['short']
            loc = [(0.3, 'B', f['l0']), (3, 'B', f['l1']), (10, 'B', 'Chào bạn!'),
                   (13, k, 'Chào Bíp! Tớ là ' + sh + '!'),
                   (26.2, 'N', ACT[k]), (32, k, f['fl']), (38, k, f['bye']),
                   (42, 'B', 'Tạm biệt ' + sh + '!'), (45.2, 'N', 'Đố các bạn: ' + sh + ' màu gì?'),
                   (48, 'N', 'Ba!'), (49.34, 'N', 'Hai!'), (50.68, 'N', 'Một!'),
                   (52.3, 'N', 'Đúng rồi! Màu ' + c + '! Các bạn giỏi quá!')]
        elif kind == 'review':
            loc = [(0.2, 'N', 'Ôn bài nào!')]
            for j in range(4):
                f = FRIENDS[arg * 4 + j]
                loc.append((2 + 4 * j, 'N', cap(f['short']) + ': màu ' + lc(f['color']) + '!'))
        else:
            loc = [(0.2, 'N', 'Các bạn xe cùng đi diễu hành nào!'), (3, 'N', 'Bíp: xe con màu cam!')]
            for j, f in enumerate(FRIENDS):
                loc.append((3 + 4.5 * (j + 1), 'N', cap(f['short']) + ': màu ' + lc(f['color']) + '!'))
            loc.append((42.2, 'N', 'Tất cả các bạn xe đây rồi! Mình cùng đếm nhé!'))
            for j in range(9):
                loc.append((46 + 1.1 * j, 'N', NUMS[j] + '!'))
            loc += [(57.3, 'B', 'Cảm ơn các bạn đã đi cùng tớ hôm nay!'), (62, 'B', 'Hẹn gặp lại các bạn nhé! Bíp bíp!')]
        for (t, r, s) in loc:
            if kind == 'seg' and t >= 18: t -= 6
            L.append((S + t, r, s))
    L.sort()
    out = []
    for i, (t, r, s) in enumerate(L):
        nxt = L[i + 1][0] if i + 1 < len(L) else TOTAL - 0.3
        out.append((t, r, s, nxt - t - 0.15))
    return out


def lines():
    L = C.voice_lines()
    out = []
    for i, (t, r, s) in enumerate(L):
        nxt = L[i + 1][0] if i + 1 < len(L) else TOTAL - 0.3
        out.append((t, r, s, nxt - t - 0.15))
    return out


PITCH.update(EP.PITCH)


def synth(text, role):
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as w:
        V.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=0.95 if role == 'B' else 1.0))
    raw = buf.getvalue()
    p = PITCH.get(role, 1.0)
    sr0 = V.config.sample_rate
    af = f'asetrate={int(sr0 * p)},aresample={SR},atempo={1 / p:.4f}' if p != 1.0 else f'aresample={SR}'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'wav', '-i', '-', '-af', af, '-ac', '1', '-f', 'f32le', '-'],
                       input=raw, capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def fit(sig, window):
    dur = len(sig) / SR
    if dur <= window or window <= 0.3:
        return sig
    f = min(1.45, dur / window)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                        '-af', f'atempo={f:.4f}', '-f', 'f32le', '-'], input=sig.tobytes(), capture_output=True, check=True)
    out = np.frombuffer(r.stdout, np.float32)
    n = int(window * SR)
    if len(out) > n:
        out = out[:n].copy(); fade = min(len(out), int(0.08 * SR)); out[-fade:] *= np.linspace(1, 0, fade)
    return out


def main(bg_wav=EP.CFG['out'] + '/audio.wav', out_wav=EP.CFG['out'] + '/audio_voice.wav'):
    N = int(TOTAL * SR)
    voice = np.zeros(N, np.float32)
    report = []
    spoken = []
    for (t, r, s, win) in lines():
        sig = synth(s, r)
        d0 = len(sig) / SR
        sig = fit(sig, win)
        sig = sig / (np.max(np.abs(sig)) + 1e-6) * 0.9
        i = int(t * SR); j = min(N, i + len(sig))
        voice[i:j] += sig[:j - i]
        spoken.append(dict(t=t, who=r, text=s, d=len(sig) / SR))
        if d0 > win: report.append((round(t, 1), s, round(d0, 2), round(win, 2)))
    with wave.open(bg_wav) as w:
        bg = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32767
    bg = bg[:N]
    if len(bg) < N: bg = np.pad(bg, ((0, N - len(bg)), (0, 0)))
    # ducking envelope
    env = np.abs(voice)
    k = int(0.25 * SR)
    env = np.convolve(env, np.ones(k) / k, mode='same')
    env = np.clip(env / (env.max() * 0.25 + 1e-6), 0, 1)
    gain = 1 - 0.6 * env
    mix = bg * gain[:, None] * 0.85 + voice[:, None] * 0.95
    mix = mix / (np.max(np.abs(mix)) + 1e-6) * 0.92
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(out_wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    import json; json.dump(spoken, open(os.path.join(os.path.dirname(out_wav), 'lines.json'), 'w'), ensure_ascii=False)
    print('lines squeezed:', len(report))
    for r_ in report: print(r_)


if __name__ == '__main__':
    main()
