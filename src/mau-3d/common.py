"""Shared episode machinery: patches render.py (R) with a new episode config."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art
from art import *
import render as R
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

CFG = {}
_pics = {}


def pic(kind):
    """vehicle/character image cropped to its visible pixels"""
    if kind not in _pics:
        im = R.VEH[kind].compose()
        _pics[kind] = im.crop(im.getbbox())
    return _pics[kind]


def fit_img(im, mw, mh):
    s = min(mw / im.width, mh / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def fit_text(s, sz, col, maxw, sw=None):
    t = text_img(s, sz, col, OL, sw)
    if t.width > maxw:
        t = t.resize((maxw, int(t.height * maxw / t.width)), Image.LANCZOS)
    return t


# ---------------- quiz ----------------
def quiz_panels(fi):
    key = ('qz2', fi)
    if key in R._cache: return R._cache[key]
    F = CFG['friends']; f = F[fi]
    rnd = random.Random(300 + fi)
    others = [o for o in F if o['kind'] != f['kind']]
    opts = [(o['name'], o) for o in rnd.sample(others, 2)] + [(f['name'], f)]
    rnd.shuffle(opts)
    PW, PH = 1400, 760

    def base(reveal):
        c = Cv(PW, PH, 2)
        c.rr(10, 10, PW - 10, PH - 10, 50, (255, 248, 228), OL, 7)
        for k, (cn, o) in enumerate(opts):
            cx = 250 + k * 450
            if reveal and cn == f['name']:
                c.el(cx, 520, 135, 135, (255, 215, 60), OL, 5)
            c.el(cx, 520, 112, 112, (255, 255, 255), OL, 6)
        im = c.img()
        for k, (cn, o) in enumerate(opts):
            cx = 250 + k * 450
            p = CFG['quiz_icon'](o)
            im.paste(p, (cx - p.width // 2, 520 - p.height // 2), p)
            if CFG['quiz_labels'] or reveal:
                t = fit_text(cn, 46, OL if not (reveal and cn == f['name']) else (230, 60, 60), 420, 0) if False else None
                t = text_img(cn, 46, OL, None, 0)
                if t.width > 420: t = t.resize((420, int(t.height * 420 / t.width)), Image.LANCZOS)
                im.paste(t, (cx - t.width // 2, 655), t)
            if reveal and cn != f['name']:
                v = Image.new('RGBA', (250, 250), (0, 0, 0, 0))
                ImageDraw.Draw(v).ellipse([4, 4, 246, 246], fill=(255, 248, 228, 190))
                im.alpha_composite(v, (cx - 125, 395))
                tv = Image.new('RGBA', (440, 80), (0, 0, 0, 0))
                ImageDraw.Draw(tv).rectangle([0, 0, 440, 80], fill=(255, 248, 228, 170))
                im.alpha_composite(tv, (cx - 220, 645))
        top, mid, mcol = CFG['quiz_text'](f, reveal)
        t = fit_text(top, 80, (255, 215, 60) if reveal else (255, 255, 255), PW - 120, 9)
        im.paste(t, (PW // 2 - t.width // 2, 45), t)
        t = fit_text(mid, 140, mcol, PW - 200, 13)
        im.paste(t, (PW // 2 - t.width // 2, 165), t)
        return im
    res = (base(False), base(True), opts)
    R._cache[key] = res
    return res


def review_card(fr):
    key = ('rc2', fr['name'])
    if key in R._cache: return R._cache[key]
    c = Cv(820, 380, 2)
    c.rr(8, 8, 812, 372, 40, (255, 250, 235), OL, 6)
    im = c.img()
    v = fit_img(pic(fr['kind']), 520, 200)
    im.paste(v, (410 - v.width // 2, 225 - v.height), v)
    t1 = text_img(fr['name'], 52, OL, None, 0)
    if t1.width > 760: t1 = t1.resize((760, int(t1.height * 760 / t1.width)), Image.LANCZOS)
    im.paste(t1, (410 - t1.width // 2, 236), t1)
    t2 = fit_text(fr['tag'], 56, fr['rgb'], 760, 6)
    im.paste(t2, (410 - t2.width // 2, 296), t2)
    R._cache[key] = im
    return im


# ---------------- intro ----------------
def preview_card():
    if 'pv' in R._cache: return R._cache['pv']
    c = Cv(1500, 560, 2)
    c.rr(10, 10, 1490, 550, 50, (255, 248, 228), OL, 7)
    im = c.img()
    t = fit_text(CFG['preview_title'], 90, ORANGE, 1300, 10)
    im.paste(t, (750 - t.width // 2, 40), t)
    F = CFG['friends']
    for k in range(4):
        p = fit_img(pic(F[k * 2]['kind']), 300, 240)
        cx = 220 + k * 353
        im.paste(p, (cx - p.width // 2, 440 - p.height), p)
    R._cache['pv'] = im
    return im


def teaser(t):
    frame = R.world(t * 1800, t)
    F = CFG['friends']
    for k, fr in enumerate(F):
        v = R.VEH[fr['kind']]
        tk = 0.3 + 0.45 * k
        x = -v.L + 3200 * (t - tk)
        if -v.L < x < W:
            v.draw(frame, x, dist=x * 2, bob=math.sin(t * 30 + k) * 3)
            d = ImageDraw.Draw(frame)
            for j in range(4):
                yy = GROUND - v.Hh * (0.2 + 0.2 * j) if not fr.get('boat') else 770 - 60 * (j + 0.5)
                d.line([(x - 260 + 40 * j, yy), (x - 40, yy)], fill=(255, 255, 255), width=6)
    if t > 0.15:
        paste_scaled(frame, text_img(CFG.get('hook', 'BÉ ƠI!'), 190, (255, 215, 60), OL, 18), W / 2, 170,
                     back_out((t - 0.15) / 0.35) * (1 + 0.04 * math.sin(t * 9)))
    if t > 1.1:
        paste_scaled(frame, fit_text(CFG['teaser'], 104, (255, 255, 255), 1800, 11), W / 2, 360,
                     back_out((t - 1.1) / 0.35))
    if t < 0.35:
        frame = Image.blend(Image.new('RGB', (W, H), (255, 255, 255)), frame, t / 0.35)
    return frame


def intro(t, cache):
    def vf(tt): return 0 if tt < 27 else 230 * ease_in_out((tt - 27) / 2)
    if 'off' not in cache: cache['off'] = R.offsets(vf, 30)
    o = cache['off'][min(int(round(t * FPS)), len(cache['off']) - 1)]
    bip = R.VEH['car']
    x = 780 if t < 27 else 780 + 300 * (t - 27) ** 2
    if t < 4.3:
        return teaser(t)
    base = R.world(o, t)
    frame = base
    if t < 9:
        sb = R.sunburst_col(t).rotate(t * 25, resample=Image.BILINEAR)
        S = sb.width
        frame = sb.crop(((S - W) // 2, (S - H) // 2, (S - W) // 2 + W, (S - H) // 2 + H))
        R.rainbow(frame, t, 4.4)
        frame.paste(base.crop((0, 770, W, H)), (0, 770))
        R.balloons(frame, t, 4.4)
        R.confetti(frame, t)
        shake = 22 * math.exp(-(t - 4.5) * 6) * math.sin((t - 4.5) * 70) if 4.5 <= t < 5.4 else 0
        R.wave_text(frame, CFG['title1'], 190, ORANGE, 230 + shake, t, 4.35, sw=18)
        R.wave_text(frame, CFG['title2'], 165, (255, 255, 255), 455 + shake * 0.6, t, 4.75, amp=18, sw=16)
        if t > 6.2:
            paste_scaled(frame, fit_text(CFG['subtitle'], 66, (255, 255, 255), 1700, 8), W / 2, 615,
                         back_out((t - 6.2) / 0.35))
        if t > 8.5:
            frame = Image.blend(frame, base, clamp((t - 8.5) / 0.5))
    if t >= 5.4:
        lift = 420 * (1 - back_out((t - 5.4) / 0.7)) if t < 6.1 else 0
        hop = -abs(math.sin((t - 6.1) * 5)) * 22 * clamp((8.5 - t) / 1) if 6.1 <= t < 8.5 else 0
        bip.draw(frame, x, blink=R.blink(t), dist=x + o, bob=lift + hop + (math.sin(t * 14) * 2.5 if t > 27 else 0))
    bcx = x + bip.L / 2; bbot = GROUND - bip.Hh - 18
    for (a, b, s) in CFG['intro_bubbles']:
        if a <= t < b: R.draw_bubble(frame, s, bcx, bbot, t - a, b - a)
    if 17 <= t < 22:
        tl = t - 17
        a = clamp(tl / 0.3) * clamp((5 - tl) / 0.3)
        frame = R.dim(frame, 0.4 * a)
        sc = back_out(tl / 0.35) if tl < 0.35 else (1 - ease_in_out((tl - 4.7) / 0.3) if tl > 4.7 else 1)
        paste_scaled(frame, preview_card(), W / 2, H / 2 - 40, sc)
    if 4.3 <= t < 4.6:
        frame = Image.blend(frame, Image.new('RGB', (W, H), (255, 255, 255)), 1 - (t - 4.3) / 0.3)
    return frame


# ---------------- final ----------------
BIPF = dict(kind='car', name='XE BÍP', tag='BÍP BÍP!', rgb=ORANGE)


def final(t, cache):
    frame = R.world(9000 + t * 60, t)
    allv = [BIPF] + CFG.get('parade', CFG['friends'])
    if t < 42:
        if t < 3.5:
            R.caption(frame, CFG['parade_title'], t, 3.5, y=80, sz=90, col=(255, 215, 60))
        for k, fr in enumerate(allv):
            tk = 3 + 4.5 * k
            v = R.VEH[fr['kind']]
            x = W / 2 - v.L / 2 + 520 * (t - (tk + 2.25))
            if -v.L - 50 < x < W + 50:
                v.draw(frame, x, blink=R.blink(t + k), dist=x, bob=math.sin(t * 14 + k) * 2.5)
            if tk <= t < tk + 4.5:
                tl = t - tk
                a = clamp(tl / 0.25) * clamp((4.5 - tl) / 0.25)
                t1 = fit_text(fr['name'], 84, (255, 255, 255), 1800)
                t2 = fit_text(fr['tag'], 110, fr['rgb'], 1800, 11)
                for im, y in ((t1, 150), (t2, 260)):
                    if a < 1:
                        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda vv: int(vv * a)))
                    frame.paste(im, (int(W / 2 - im.width / 2), y), im)
    elif t < 57:
        tl = t - 42
        frame = R.dim(frame, 0.3 * clamp(tl / 0.4))
        R.caption(frame, CFG['grid_title'], tl, 15, y=30, sz=90, col=(255, 215, 60))
        for k, fr in enumerate(allv):
            r, c = divmod(k, 3)
            cx = 340 + c * 620; by = 380 + r * 300
            im = cache.get(('g', k))
            if im is None:
                im = fit_img(pic(fr['kind']), 430, 190); cache[('g', k)] = im
            ck = 4 + 1.1 * k
            jump = -40 * math.sin(math.pi * (tl - ck) / 0.6) if ck <= tl < ck + 0.6 else 0
            sc = back_out((tl - 0.1 * k) / 0.4)
            paste_scaled(frame, im, cx, by + jump, sc, 'bottom')
            lab = fit_text(fr[CFG['grid_label']], 44, fr['rgb'], 520, 6)
            paste_scaled(frame, lab, cx, by + 40, sc)
            if tl >= ck:
                n = text_img(str(k + 1), 70, (255, 215, 60), OL, 8)
                paste_scaled(frame, n, cx - 240, by - 150, back_out((tl - ck) / 0.3))
    else:
        tl = t - 57
        bip = R.VEH['car']
        x = W / 2 - bip.L / 2
        bob = -abs(math.sin(tl * 3)) * 18
        bip.draw(frame, x, blink=R.blink(t), dist=0, bob=bob)
        R.caption(frame, 'TẠM BIỆT!', tl, 13, y=90, sz=150, col=(255, 215, 60))
        for (a, b, s) in [(0, 4.8, 'Cảm ơn các bạn đã đi cùng tớ hôm nay!'), (5, 9.8, 'Hẹn gặp lại các bạn nhé! Bíp bíp!')]:
            if a <= tl < b: R.draw_bubble(frame, s, W / 2, GROUND - bip.Hh - 18 + bob, tl - a, b - a)
        R.confetti(frame, tl, n=40, seed=3)
        if tl > 10:
            frame = Image.blend(frame, Image.new('RGB', (W, H)), clamp((tl - 10) / 3))
    return frame


# ---------------- voice script ----------------
NUMS = ['Một', 'Hai', 'Ba', 'Bốn', 'Năm', 'Sáu', 'Bảy', 'Tám', 'Chín']


def voice_lines():
    F = CFG['friends']
    L = []
    for si, (kind, dur, arg) in enumerate(R.SCENES):
        S = R.STARTS[si]
        if kind == 'intro':
            loc = CFG['intro_voice']
        elif kind == 'seg':
            f = F[arg]; k = f['kind']; sh = f['short']
            q, a = CFG['quiz_voice'](f)
            loc = [(0.3, 'B', f['l0']), (3, 'B', f['l1']), (10, 'B', 'Chào bạn!'),
                   (13, k, 'Chào Bíp! Tớ là ' + sh + '!'),
                   (20.2, 'N', f['act']), (26, k, f['fl']), (32, k, f['bye']),
                   (36, 'B', 'Tạm biệt ' + sh + '!'), (39.2, 'N', q),
                   (42, 'N', 'Ba!'), (43.34, 'N', 'Hai!'), (44.68, 'N', 'Một!'),
                   (46.3, 'N', a)]
        elif kind == 'review':
            loc = [(0.2, 'N', 'Ôn bài nào!')]
            for j in range(4):
                loc.append((2 + 4 * j, 'N', CFG['review_voice'](F[arg * 4 + j])))
        else:
            loc = [(0.2, 'N', CFG['parade_voice']), (3, 'N', 'Xe Bíp: bíp bíp!')]
            for j, f in enumerate(F):
                loc.append((3 + 4.5 * (j + 1), 'N', CFG['parade_line'](f)))
            loc.append((42.2, 'N', CFG['grid_voice']))
            for j in range(9):
                loc.append((46 + 1.1 * j, 'N', NUMS[j] + '!'))
            loc += [(57.3, 'B', 'Cảm ơn các bạn đã đi cùng tớ hôm nay!'), (62, 'B', 'Hẹn gặp lại các bạn nhé! Bíp bíp!')]
        for (t, r, s) in loc:
            L.append((S + t, r, s))
    L.sort()
    return L


# ---------------- install ----------------
def install(cfg):
    CFG.update(cfg)
    for f in cfg['friends']: f['color'] = f['name']
    R.FRIENDS = cfg['friends']
    R.quiz_panels = quiz_panels
    R.review_card = review_card
    _old_action = R.action

    def action2(frame, kind, ta, fx):
        if not cfg['action'](frame, kind, ta, fx):
            _old_action(frame, kind, ta, fx)
    R.action = action2
    SCENES = [('intro', 30.0, None)]
    for i in range(4): SCENES.append(('seg', 51.0, i))
    SCENES.append(('review', 20.0, 0))
    for i in range(4, 8): SCENES.append(('seg', 51.0, i))
    SCENES.append(('review', 20.0, 1))
    SCENES.append(('final', 70.0, None))
    STARTS = []; s = 0.0
    for sc in SCENES:
        STARTS.append(s); s += sc[1]
    R.SCENES, R.STARTS, R.TOTAL = SCENES, STARTS, s
    _old_rf = R.render_frame

    def rf(si, t, cache):
        k = R.SCENES[si][0]
        if k == 'intro': return intro(t, cache)
        if k == 'final': return final(t, cache)
        return _old_rf(si, t, cache)
    import look3d
    if cfg.get('short'):
        import short
        short.install(R, sys.modules[__name__])
    R.render_frame = rf
    import drama
    rfd = drama.install(R, sys.modules[__name__], art)
    R.render_frame = lambda si, t, cache: look3d.grade(rfd(si, t, cache))


def make_cover(out, title, subtitle, badge, kinds, bg_world=False):
    W_, H_ = 1920, 1080
    sb = R.sunburst_col(0).rotate(8, resample=Image.BILINEAR)
    S = sb.width
    img = sb.crop(((S - W_) // 2, (S - H_) // 2, (S - W_) // 2 + W_, (S - H_) // 2 + H_))
    R.rainbow(img, 10, 0, cx=W_ / 2, cy=1000)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 900, W_, H_], fill=(95, 95, 110))
    d.rectangle([0, 890, W_, 902], fill=(230, 230, 230))
    for x in range(0, W_, 240):
        d.rounded_rectangle([x + 40, 1000, x + 170, 1014], 6, fill=(255, 255, 255))
    img = img.convert('RGBA')
    place = [(30, 330, 330), (1440, 330, 340), (330, 300, 260)]
    for k, kind in enumerate(kinds[:3]):
        x, mw, mh = place[k]
        im = fit_img(pic(kind), mw * 1.3, mh)
        if k == 1: x = W_ - 40 - im.width
        img.alpha_composite(im, (int(x), 985 - im.height))
    bip = fit_img(pic('car'), 600, 360)
    img.alpha_composite(bip, ((W_ - bip.width) // 2 + 40, 1035 - bip.height))
    d = ImageDraw.Draw(img)
    for (x, y, r, col) in [(120, 120, 40, (255, 255, 255)), (1800, 110, 34, (255, 225, 60)), (300, 560, 26, (255, 120, 180)),
                           (1640, 600, 30, (255, 255, 255))]:
        d.polygon(star_pts(x, y, r), fill=col, outline=OL)
    t1 = fit_text(title, 200, ORANGE, 1400, 20)
    img.alpha_composite(t1, (780 - t1.width // 2, 40))
    t2 = fit_text(subtitle, 76, (255, 255, 255), 1440, 9)
    img.alpha_composite(t2, (780 - t2.width // 2, 300))
    c = Cv(380, 380, 2)
    c.poly(star_pts(190, 190, 185, n=12, inner=0.82), (230, 40, 60), OL, 7)
    b = c.img()
    tb = text_img(badge, 96 if len(badge) <= 5 else 72, (255, 255, 255), OL, 10)
    b.alpha_composite(tb, ((380 - tb.width) // 2, (380 - tb.height) // 2))
    b = b.rotate(-12, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(b, (W_ - b.width + 30, 10))
    img.convert('RGB').save(out)


def main():
    if sys.argv[1] == 'preview':
        for spec in sys.argv[2:]:
            si, t = spec.split('@')
            R.render_frame(int(si), float(t), {}).save(f'{CFG["out"]}/prev_{si}_{t}.png')
    elif sys.argv[1] == 'scenes':
        for si in map(int, sys.argv[2:]):
            R.render_scene(si, outdir=CFG['out'] + '/scenes'); print('done', si, flush=True)
