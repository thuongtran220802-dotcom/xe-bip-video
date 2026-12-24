"""Khung dọc 1080x1920 theo kiểu video luật giao thông:
nhãn tên loạt ở góc trên, cảnh hoạt hình ở giữa (nảy nhẹ mỗi câu mới), nền mờ,
dải tối dưới cùng với phụ đề chữ to chạy theo từng chữ (chữ đang đọc tô màu người nói).
usage: EP=epA python3 vert.py epA   (cần OUT/final.mp4 và OUT/lines.json)"""
import sys, os, json, math, subprocess, importlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
EPN = sys.argv[1]
os.environ.setdefault('EP', EPN)
e = importlib.import_module(EPN)
CFG = e.CFG; OUT = CFG['out']
W, H, VW, VH, FPS = 1920, 1080, 1080, 1920, 30
FONT = '/home/claude/fontdl/package/800ExtraBold/Baloo2_800ExtraBold.ttf'
_f = {}
def font(sz):
    if sz not in _f: _f[sz] = ImageFont.truetype(FONT, sz)
    return _f[sz]

L = json.load(open(f'{OUT}/lines.json'))
COL = {'N': (90, 208, 122), 'B': (255, 160, 40)}
for f in CFG['friends']: COL[f['kind']] = tuple(f.get('rgb', (90, 160, 255)))
HEAD = CFG.get('vhead') or f"{e.COVER[0]} • {e.COVER[2]}"
DARK = (20, 10, 40)


def ease(x): x = max(0., min(1., x)); return 1 - (1 - x) ** 3


# ---------- static overlays ----------
def make_static():
    ov = Image.new('RGBA', (VW, VH), (0, 0, 0, 0))
    # bottom gradient
    g = np.zeros((VH, VW), np.uint8)
    ramp = np.linspace(0, 0.55, VH - 1200) ** 1.2 * 255
    g[1200:] = ramp[:, None].astype(np.uint8)
    dark = Image.new('RGBA', (VW, VH), (0, 0, 0, 255)); dark.putalpha(Image.fromarray(g))
    ov.alpha_composite(dark)
    d = ImageDraw.Draw(ov)
    fh = font(40); tw = d.textlength(HEAD, font=fh)
    d.rounded_rectangle([40, 96, 40 + tw + 56, 158], 31, fill=DARK + (200,))
    d.text((68, 127), HEAD, font=fh, fill=(255, 216, 58), anchor='lm')
    q = CFG.get('vq', '')
    if q:
        fq = font(64)
        d.text((VW / 2, 245), q, font=fq, fill=(255, 255, 255), anchor='mm', stroke_width=7, stroke_fill=DARK)
    return ov


STATIC = make_static()
import render as _R
TOTAL = _R.TOTAL                        # cover still is shown after TOTAL
def card_spec(box, srcw):
    cw, ch = box[2] - box[0], box[3] - box[1]
    m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 40, fill=255)
    return dict(box=box, cw=cw, ch=ch, mask=m, srcw=srcw)
SCENE = card_spec((20, 320, 1060, 1184), 1300)      # 1040x864, crop 1300x1080 from the scene
COVERC = card_spec((20, 560, 1060, 1145), 1920)     # whole 16:9 cover


def words_timing(l):
    ws = l['text'].split()
    n = [len(w) + 2 + (3 if w[-1] in ',.!?' else 0) for w in ws]; tot = sum(n); acc = 0; tm = []
    for w, k in zip(ws, n):
        tm.append((l['t'] + l['d'] * acc / tot, l['t'] + l['d'] * (acc + k) / tot)); acc += k
    return ws, tm


for l in L: l['ws'], l['tm'] = words_timing(l)


def groups(ws, maxc=22):
    out = [[]]
    for i, w in enumerate(ws):
        cur = out[-1]
        if cur and sum(len(ws[j]) + 1 for j in cur) + len(w) > maxc: out.append([]); cur = out[-1]
        cur.append(i)
        if w[-1] in '.!?' and i < len(ws) - 1: out.append([])
    return [g for g in out if g]


for l in L: l['gr'] = groups(l['ws'])


def subs(img, T):
    cur = [l for l in L if l['t'] - 0.05 <= T <= l['t'] + l['d'] + 0.35]
    if not cur: return
    l = cur[-1]; ws, tm = l['ws'], l['tm']
    A = [g for g in l['gr'] if tm[g[0]][0] <= T + 0.05]; g = (A or l['gr'][:1])[-1]
    col = COL.get(l['who'], (90, 160, 255))
    sz = 84; f = font(sz); d = ImageDraw.Draw(img)
    rows = [[]]; x = 0
    for i in g:
        w = d.textlength(ws[i], font=f) + 26
        if x + w > 900 and rows[-1]: rows.append([]); x = 0
        rows[-1].append((i, w)); x += w
    k = 1 + 0.12 * (1 - ease((T - tm[g[0]][0]) / 0.14))
    lay = Image.new('RGBA', (VW, 260 * len(rows) // 2 + 200), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    for r, row in enumerate(rows):
        x = VW / 2 - sum(w for _, w in row) / 2; y = 100 + r * 96
        for i, w in row:
            act = tm[i][0] <= T < tm[i][1]
            if act: ld.rounded_rectangle([x + 2, y - 48, x + w - 2, y + 44], 18, fill=col)
            ld.text((x + w / 2, y), ws[i], font=f, fill=(255, 255, 255), anchor='mm',
                    stroke_width=5 if act else 9, stroke_fill=tuple(int(c * .7) for c in col) if act else DARK)
            x += w
    if k != 1:
        lay = lay.resize((int(lay.width * k), int(lay.height * k)), Image.BILINEAR)
    img.alpha_composite(lay, (int(VW / 2 - lay.width / 2), int(1330 - 100 * k)))


def compose(fr, T):
    # background: blurred zoom of the frame (cheap: blur small)
    sm = fr.resize((240, 135), Image.BILINEAR)
    bw = int(135 * VW / VH)
    bg = sm.crop(((240 - bw) // 2, 0, (240 - bw) // 2 + bw, 135)).filter(ImageFilter.GaussianBlur(4))
    bg = bg.resize((VW, VH), Image.BILINEAR)
    bg = Image.eval(bg, lambda v: int(v * 0.72)).convert('RGBA')
    cover = T >= TOTAL - 0.02
    cs = COVERC if cover else SCENE
    CARD, CW, CH, MASK = cs['box'], cs['cw'], cs['ch'], cs['mask']
    # scene card with punch-in at each new line
    st = max([l['t'] for l in L if l['t'] <= T] or [0])
    z = 1.0 if cover else 1.0 + 0.06 * (1 - ease((T - st) / 0.28))
    sw, sh = cs['srcw'] / z, H / z
    cx = W / 2 + CFG.get('vcx', -40)
    x0 = max(0, min(W - sw, cx - sw / 2)); y0 = (H - sh) / 2
    card = fr.resize((CW, CH), Image.BILINEAR, box=(x0, y0, x0 + sw, y0 + sh))
    sh_ = Image.new('RGBA', (CW + 60, CH + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh_).rounded_rectangle([30, 40, CW + 30, CH + 40], 44, fill=(0, 0, 0, 120))
    bg.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(14)), (CARD[0] - 30, CARD[1] - 30))
    bg.paste(card, CARD[:2], MASK)
    ImageDraw.Draw(bg).rounded_rectangle(CARD, 44, outline=(255, 255, 255), width=6)
    if cover:
        d = ImageDraw.Draw(bg)
        d.text((VW / 2, 330), CFG.get('vq', '') or e.COVER[1], font=font(72), fill=(255, 215, 60), anchor='mm', stroke_width=8, stroke_fill=DARK)
        d.text((VW / 2, 1300), 'Xem ngay!', font=font(80), fill=(255, 255, 255), anchor='mm', stroke_width=8, stroke_fill=DARK)
        return bg.convert('RGB')
    bg.alpha_composite(STATIC)
    subs(bg, T)
    return bg.convert('RGB')


def main():
    src = f'{OUT}/final.mp4'; dst = f'{OUT}/final_doc.mp4'
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{VW}x{VH}', '-r', str(FPS),
                            '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast',
                            '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', dst], stdin=subprocess.PIPE)
    n = 0; sz = W * H * 3
    while True:
        b = dec.stdout.read(sz)
        if len(b) < sz: break
        fr = Image.frombuffer('RGB', (W, H), b)
        enc.stdin.write(compose(fr, n / FPS).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print('frames', n)


if __name__ == '__main__':
    if len(sys.argv) > 2:          # preview: vert.py epA 12.5 30 ...
        for t in sys.argv[2:]:
            T = float(t)
            fr = subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', f'{OUT}/final.mp4', '-frames:v', '1', '-f', 'rawvideo',
                                 '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            compose(Image.frombuffer('RGB', (W, H), fr), T).save(f'{OUT}/vprev_{t}.png')
    else:
        main()
