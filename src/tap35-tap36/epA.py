"""Tập 35: Xe Bíp nhỏ – Sự cố giữa đường (thủng lốp -> xe cứu hộ; cây đổ -> máy xúc)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

BX = 330
BIP = R.VEH['car']


def headlight(c, x, y):
    c.el(x, y, 8, 11, (255, 245, 160), OL, 3)


def cabin(c, x0, y0, x1, y1, col, blink):
    c.rr(x0, y0, x1, y1, 28, col)
    c.rr(x0 + 22, y0 + 16, x1 - 16, y0 + 70, 16, GLASS, OL, 4)
    c.rr(x0, y0, x1, y1, 28, None, OL, 5)
    cx = (x0 + x1) / 2 + 10
    eyes(c, [(cx - 22, y0 + 43), (cx + 20, y0 + 43)], 15, blink)
    smile(c, cx, y0 + 92, 11)
    headlight(c, x1 - 6, y0 + 105)


def front(c, x0, y0, x1, col, blink, bottom):
    c.rr(x0, y0 + 80, x1 + 40, bottom, 18, col, OL, 5)
    cabin(c, x0, y0, x1, bottom, col, blink)
    headlight(c, x1 + 34, bottom - 40)


def v_tow():           # xe cứu hộ
    col = (255, 170, 30)
    def d(c, blink, light):
        c.rr(395, 78, 405, 222, 3, (90, 90, 105), OL, 3)
        c.rr(330, 40, 400, 80, 12, (255, 80, 60) if light == 1 else (200, 60, 50), OL, 4)
        c.rr(400, 40, 470, 80, 12, (255, 200, 60) if light == 2 else (200, 150, 50), OL, 4)
        c.rr(10, 220, 560, 320, 10, col, OL, 6)
        for k in range(6):
            c.poly([(30 + k * 90, 222), (70 + k * 90, 222), (40 + k * 90, 318), (0 + k * 90, 318)], (50, 45, 60), None)
        c.rr(10, 220, 560, 320, 10, None, OL, 6)
        c.ln([(420, 220), (120, 70)], OL, 26); c.ln([(420, 220), (120, 70)], (240, 240, 240), 16)
        c.ln([(120, 70), (100, 180)], OL, 5)
        c.arc(100, 200, 22, 300, 180 + 360, OL, 8)
        c.el(420, 220, 18, 18, (120, 120, 130), OL, 4)
        front(c, 575, 140, 735, col, blink, 345)
    return 790, 385, [(110, 355, 30), (450, 355, 30), (670, 355, 30)], d


def v_digger():        # máy xúc bánh xích
    col = (255, 196, 30)
    def d(c, blink, light):
        c.rr(40, 322, 520, 384, 30, (70, 65, 80), OL, 6)
        for k in range(12):
            c.ln([(70 + k * 38, 326), (60 + k * 38, 380)], (110, 105, 120), 5)
        c.rr(40, 322, 520, 384, 30, None, OL, 6)
        c.rr(30, 200, 330, 322, 20, col, OL, 6)
        c.rr(30, 230, 110, 322, 16, shade(col, 0.8), OL, 5)
        c.rr(130, 250, 300, 270, 6, (60, 55, 70), None)
        c.rr(150, 150, 172, 202, 5, (90, 90, 100), OL, 4)
        cabin(c, 300, 100, 470, 322, col, blink)
        c.ln([(430, 250), (600, 70)], OL, 34); c.ln([(430, 250), (600, 70)], col, 24)
        c.ln([(600, 70), (720, 230)], OL, 28); c.ln([(600, 70), (720, 230)], col, 18)
        c.el(600, 70, 16, 16, (120, 120, 130), OL, 4)
        c.ln([(470, 200), (590, 100)], (190, 190, 200), 10)
        c.pie(720, 250, 62, 0, 180, (150, 150, 165))
        c.arc(720, 250, 62, 0, 180, OL, 6)
        c.ln([(658, 250), (782, 250)], OL, 6)
        for k in range(4):
            x = 672 + k * 32; yb = 306 - abs(k - 1.5) * 8
            c.poly([(x - 9, yb), (x + 9, yb), (x, yb + 20)], (230, 230, 235), OL, 3)
        c.el(720, 230, 14, 14, (120, 120, 130), OL, 4)
    return 800, 388, [(95, 353, 24), (465, 353, 24)], d


B = dict(tow=v_tow, digger=v_digger)
EMERGENCY.add('tow')
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, job, tag, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye=''):
    return dict(kind=kind, name=name, short=short, job=job, tag=tag, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye)


FRIENDS = [
    F('tow', 'XE CỨU HỘ', 'xe cứu hộ', 'kéo xe bị hỏng', 'KÉO XE HỎNG', (240, 150, 20),
      'TIỆM VÁ LỐP', (255, 170, 40), 0.86,
      'Xì xì… Ôi không! Lốp tớ xẹp rồi!', 'THỦNG LỐP RỒI!', 'XE CỨU HỘ ĐẾN!', 'Xe cứu hộ đến rồi!',
      'Bật đèn khẩn cấp, vào lề, thay lốp mới: một, hai, ba con ốc!',
      'Lốp non hơi tốn xăng hơn đấy! Cả nhà kiểm tra lốp mỗi tháng nhé!',
      'Lốp mới rồi! Lần sau né đinh nhé!'),
    F('digger', 'MÁY XÚC', 'máy xúc', 'dọn cây đổ', 'DỌN CÂY ĐỔ', (235, 170, 20),
      'CÔNG VIÊN', (90, 170, 90), 0.82,
      'Ôi không! Cây đổ chắn đường rồi!', 'CÂY ĐỔ RỒI!', 'MÁY XÚC ĐẾN!', 'Máy xúc đến rồi!',
      'Máy xúc gom cây: một khúc, hai khúc, ba khúc! Đường thông rồi!',
      'Gầu tớ nâng được cả tấn! Gió to, đừng đỗ xe dưới gốc cây nhé!',
      'Hết kẹt xe rồi! Chạy đi Bíp ơi!'),
    F('fire', 'XE CỨU HỎA', 'xe cứu hỏa', 'dập lửa', 'DẬP LỬA', (230, 50, 50), 'TRẠM CỨU HỎA', (225, 60, 55), 0.86),
    F('police', 'XE CẢNH SÁT', 'xe cảnh sát', 'giữ trật tự', 'GIỮ TRẬT TỰ', (50, 100, 210), 'ĐỒN CẢNH SÁT', (60, 110, 210), 0.9),
    F('amb', 'XE CỨU THƯƠNG', 'xe cứu thương', 'chở người bệnh', 'CHỞ NGƯỜI BỆNH', (230, 70, 95), 'BỆNH VIỆN', (240, 100, 120), 1.05),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'nut':
        pts = [(80 + 50 * math.cos(math.radians(a)), 80 + 50 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        c.poly(pts, (200, 200, 215), OL, 6)
        c.el(80, 80, 22, 22, (120, 120, 135), OL, 5)
        c.el(66, 62, 10, 7, (255, 255, 255), None)
    elif name == 'log':
        c.rr(15, 55, 140, 105, 22, (160, 105, 60), OL, 5)
        c.el(140, 80, 22, 25, (225, 180, 120), OL, 5)
        c.el(140, 80, 11, 13, None, (170, 120, 70), 3)
        c.el(55, 58, 16, 10, (90, 180, 80), OL, 3)
    im = c.img(); _items[name] = im
    return im


_tree = {}
def fallen_tree():
    if 't' in _tree: return _tree['t']
    c = Cv(560, 300, 2)
    for k in range(3):
        c.ln([(120 + k * 110, 200), (90 + k * 110, 130)], (150, 98, 55), 14)
    for (x, y, r) in [(70, 150, 70), (170, 110, 80), (280, 130, 75), (360, 170, 60), (100, 210, 55), (220, 190, 60)]:
        c.el(x, y, r, r * 0.8, (85, 175, 80), OL, 5)
    for (x, y) in [(150, 90), (260, 110), (60, 140)]:
        c.el(x, y, 18, 12, (140, 215, 120), None)
    c.rr(20, 220, 480, 280, 26, (150, 98, 55), OL, 6)
    c.el(480, 250, 28, 32, (225, 180, 120), OL, 5)
    c.el(480, 250, 13, 15, None, (170, 120, 70), 3)
    im = c.img(); _tree['t'] = im
    return im


def nail_puff(frame, t):
    wx = BX + BIP.wheels[1][0]; wy = GROUND - 30
    d = ImageDraw.Draw(frame)
    for k in range(4):
        p = (t * 1.4 + k / 4) % 1
        x = wx + 40 + 120 * p; y = wy - 20 - 60 * p
        r = 14 + 26 * p
        g = 255 - int(40 * p)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, g), outline=(200, 200, 210), width=3)
    if int(t * 3) % 2 == 0:
        paste_scaled(frame, text_img('XÌ XÌ…', 64, (255, 255, 255), OL, 7), wx + 200, wy - 160, 1.0)


def hazard(frame, t):
    if int(t * 3) % 2: return
    d = ImageDraw.Draw(frame)
    top = GROUND - BIP.Hh
    for x in (BX + 10, BX + BIP.L - 10):
        d.ellipse([x - 16, top + 92, x + 16, top + 124], fill=(255, 170, 30), outline=OL, width=3)
        d.ellipse([x - 30, top + 78, x + 30, top + 138], outline=(255, 210, 90), width=4)


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    frame = _seg0(fi, t, cache)
    ti = t + 6 if t >= 18 else t          # internal scene time (same shift as render.scene_seg)
    kind = R.FRIENDS[fi]['kind']
    if ti >= 44: return frame
    if kind == 'tow':
        if ti < 26 + 4.5: nail_puff(frame, ti)
        if ti < 26 + 10: hazard(frame, ti)
    elif kind == 'digger':
        ta = ti - 26
        p = 1.0 if ta < 1.5 else clamp(1 - (ta - 1.5) / 3.2)
        if p > 0:
            sc = 0.55 + 0.45 * p
            paste_scaled(frame, fallen_tree(), 1660 + 60 * (1 - p), GROUND - 150 * sc + 10, sc)
    return frame


R.scene_seg = scene_seg2


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 900, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def count_items(frame, ta, name, x0=1300, y=420, until=6.0, sc=1.15):
    for k in range(3):
        tk = 1.5 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.5) * clamp((until - ta) / 0.4)
        if p <= 0: continue
        x = x0 + k * 200; yy = y + 8 * math.sin(ta * 4 + k)
        paste_scaled(frame, item(name), x, yy, p * sc)
        paste_scaled(frame, text_img(str(k + 1), 84, (255, 215, 60), OL, 8), x, yy - 125, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, yy, (ta - tk) / 0.6 * 0.9, n=6, r0=50, r1=130)


def action(frame, kind, ta, fx):
    if kind == 'tow':
        if ta < 10:
            d = ImageDraw.Draw(frame)
            hx, hy = fx + 100, GROUND - 385 + 222
            bx, by = BX + BIP.L - 6, GROUND - 70
            pts = [(hx, hy), ((hx + bx) / 2, max(hy, by) + 20), (bx, by)]
            d.line(pts, fill=OL, width=12, joint='curve')
            d.line(pts, fill=(240, 200, 120), width=6, joint='curve')
        count_items(frame, ta, 'nut', 1250, 390)
        snd_text(frame, 'LỐP MỚI!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'KIỂM TRA LỐP MỖI THÁNG!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
        return True
    if kind == 'digger':
        count_items(frame, ta, 'log', 1250, 390)
        snd_text(frame, 'ĐƯỜNG THÔNG!', 1450, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'GIÓ TO, TRÁNH GỐC CÂY!', 1300, 175, ta, 8.4, (255, 255, 255), 76)
        return True
    return False


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 215, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'AI ĐẾN', f['tag'] + '?', ORANGE


def quiz_voice(f):
    return ('Đố cả nhà: ai đến ' + f['job'] + '?',
            'Đúng rồi! ' + cap(f['short']) + '! Cả nhà giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    hook='CÓ BIẾN RỒI!', vq='Ai sẽ đến cứu Bíp?', teaser='TẬP 35: AI SẼ ĐẾN CỨU BÍP?',
    title1='XE BÍP NHỎ', title2='GẶP SỰ CỐ!',
    subtitle='Thủng lốp, cây đổ… ai đến cứu Bíp?',
    preview_title='HÔM NAY AI ĐẾN CỨU BÍP?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi làm thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Giờ cao điểm mà Bíp gặp nạn!'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Gặp sự cố!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CẢM ƠN CÁC BẠN XE!', parade_voice='Cảm ơn các bạn xe!',
    parade_line=lambda f: {'tow': 'Xe cứu hộ: kéo xe, thay lốp!',
                           'digger': 'Máy xúc: dọn đường thông thoáng!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN XE CỨU TINH!', grid_voice='Các bạn xe cứu tinh đây rồi!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Thủng lốp • Cây đổ • Ai đến cứu Bíp?', 'TẬP 35', ['tow', 'digger'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()
