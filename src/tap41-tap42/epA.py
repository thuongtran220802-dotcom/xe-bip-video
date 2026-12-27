"""Tập 41: Xe Bíp nhỏ – Hết xăng rồi! (hết xăng giữa đường -> xe bồn xăng; mèo con kẹt cột đèn -> xe thang)."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out, ease_in_out

BX = 330
BIP = R.VEH['car']
FX = 930


def headlight(c, x, y):
    c.el(x, y, 9, 12, (255, 245, 160), OL, 3)


def cab(c, x0, y0, x1, y1, col, blink):
    c.rr(x0, y0, x1, y1, 26, col)
    c.rr(x0 + 22, y0 + 18, x1 - 18, y0 + 78, 16, GLASS, OL, 4)
    c.ln([(x0 + 40, y0 + 66), (x0 + 70, y0 + 28)], (235, 248, 255), 7)
    c.rr(x0, y0, x1, y1, 26, None, OL, 5)
    cx = (x0 + x1) / 2 + 8
    eyes(c, [(cx - 22, y0 + 48), (cx + 20, y0 + 48)], 15, blink)
    smile(c, cx, y0 + 108, 12)
    headlight(c, x1 - 4, y1 - 45)


def v_tanker():        # xe bồn xăng
    col = (240, 200, 40); tank = (235, 235, 240)
    def d(c, blink, light):
        c.rr(30, 250, 690, 290, 10, (80, 80, 95), OL, 5)
        c.rr(30, 95, 500, 255, 75, tank, OL, 6)
        c.rr(30, 150, 500, 185, 6, (230, 60, 60), None)
        c.rr(30, 95, 500, 255, 75, None, OL, 6)
        for x in (150, 270, 390):
            c.rr(x - 22, 78, x + 22, 98, 6, (170, 170, 185), OL, 4)
        c.poly([(265, 192), (245, 228), (265, 245), (285, 228)], (60, 150, 230), OL, 4)
        c.rr(20, 225, 60, 255, 6, (200, 200, 210), OL, 4)        # hose reel
        cab(c, 510, 70, 700, 290, col, blink)
    return 720, 360, [(130, 315, 42), (260, 315, 42), (600, 315, 42)], d


def v_lift():          # xe thang (xe nâng người)
    col = (40, 160, 200)
    def d(c, blink, light):
        c.rr(30, 200, 470, 290, 14, col, OL, 6)
        c.rr(30, 235, 470, 250, 4, (255, 255, 255), None)
        c.rr(30, 200, 470, 290, 14, None, OL, 6)
        c.rr(130, 160, 220, 205, 10, (255, 170, 40), OL, 5)
        c.ln([(175, 165), (430, 120)], OL, 30); c.ln([(175, 165), (430, 120)], (255, 205, 50), 20)
        c.el(175, 165, 22, 22, (90, 90, 105), OL, 4)
        c.rr(410, 95, 480, 140, 8, (255, 120, 60), OL, 5)       # bucket resting
        c.rr(20, 270, 60, 300, 6, (255, 205, 50), OL, 4)          # outrigger foot
        cab(c, 470, 70, 660, 290, col, blink)
    return 680, 360, [(140, 315, 42), (560, 315, 42)], d


B = dict(tanker=v_tanker, lift=v_lift)
BUILDERS.update(B)
for k in B:
    R.VEH[k] = Veh(k)


def F(kind, name, short, rgb, land, roof, pitch, l0='', alarm='', hero='', hero_v='', act='', fl='', bye='',
      qt=('', ''), qv=('', ''), tag=None):
    return dict(kind=kind, name=name, short=short, job=short, tag=tag or name, rgb=rgb, land=land, roof=roof, pitch=pitch,
                l0=l0, l1=l0, alarm=alarm, hero=hero, hero_v=hero_v, act=act, fl=fl, bye=bye, qt=qt, qv=qv)


FRIENDS = [
    F('tanker', 'XE BỒN XĂNG', 'xe bồn xăng', (240, 190, 30), 'TRẠM XĂNG', (240, 200, 40), 0.84,
      'Ối! Đèn xăng nháy, xe tắt máy rồi!', 'HẾT XĂNG RỒI!', 'XE BỒN XĂNG ĐẾN!', 'Xe bồn xăng đến rồi!',
      'Xe bồn nối vòi, rót xăng cho Bíp: một, hai, ba!',
      'Một xe bồn chở hai mươi nghìn lít, đổ đầy năm trăm ô tô!',
      'Thấy đèn xăng là ghé trạm, đừng cố thêm tí nữa!',
      ('AI MANG XĂNG', 'ĐẾN CHO BÍP?'),
      ('Đố cả nhà: ai mang xăng cho Bíp?', 'Đúng rồi! Xe bồn xăng! Cả nhà giỏi quá!'), 'CHỞ XĂNG'),
    F('lift', 'XE THANG', 'xe thang', (40, 160, 200), 'KHU PHỐ', (60, 170, 210), 0.95,
      'Ối! Mèo con kẹt trên cột đèn kìa!', 'MÈO KẸT RỒI!', 'XE THANG ĐẾN!', 'Xe thang đến rồi!',
      'Xe thang vươn cao, đón mèo con xuống: một, hai, ba!',
      'Mèo leo lên rất giỏi, nhưng móng cong nên leo xuống rất vụng!',
      'Mèo ơi, lần sau leo vừa thôi nhé!',
      ('AI ĐÓN MÈO', 'XUỐNG CỘT ĐÈN?'),
      ('Đố cả nhà: ai đón mèo xuống cột đèn?', 'Đúng rồi! Xe thang! Cả nhà giỏi quá!'), 'CỨU MÈO CON'),
    F('fire', 'XE CỨU HỎA', 'xe cứu hỏa', (230, 50, 50), 'TRẠM CỨU HỎA', (225, 60, 55), 0.86),
    F('amb', 'XE CỨU THƯƠNG', 'xe cứu thương', (230, 70, 95), 'BỆNH VIỆN', (240, 100, 120), 1.05),
    F('police', 'XE CẢNH SÁT', 'xe cảnh sát', (50, 100, 210), 'ĐỒN CẢNH SÁT', (60, 110, 210), 0.9),
]
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


# ---------------- props ----------------
_items = {}
def item(name):
    if name in _items: return _items[name]
    c = Cv(160, 160, 2)
    if name == 'drop':
        c.poly([(80, 18), (44, 88), (116, 88)], (255, 200, 40), OL, 5)
        c.el(80, 100, 40, 40, (255, 200, 40), OL, 5)
        c.poly([(80, 22), (48, 88), (112, 88)], (255, 200, 40), None)
        c.el(80, 100, 35, 35, (255, 200, 40), None)
        c.el(65, 95, 9, 16, (255, 245, 190), None)
    elif name == 'heart':
        c.el(56, 64, 34, 34, (240, 80, 110), OL, 5); c.el(104, 64, 34, 34, (240, 80, 110), OL, 5)
        c.poly([(26, 78), (80, 140), (134, 78)], (240, 80, 110), OL, 5)
        c.el(56, 66, 30, 30, (240, 80, 110), None); c.el(104, 66, 30, 30, (240, 80, 110), None)
        c.poly([(30, 76), (80, 134), (130, 76)], (240, 80, 110), None)
        c.el(52, 56, 9, 9, (255, 200, 210), None)
    elif name == 'kitten':
        fur = (250, 170, 80)
        c.ln([(118, 125), (145, 95), (140, 70)], OL, 12); c.ln([(118, 125), (145, 95), (140, 70)], fur, 6)
        c.el(80, 112, 44, 36, fur, OL, 5)
        c.poly([(42, 50), (50, 15), (72, 40)], fur, OL, 4); c.poly([(118, 50), (110, 15), (88, 40)], fur, OL, 4)
        c.el(80, 62, 42, 34, fur, OL, 5)
        c.el(80, 76, 20, 12, (255, 235, 210), None)
        eyes(c, [(66, 58), (94, 58)], 8, 0)
        c.el(80, 70, 5, 4, (240, 110, 130), None)
        for s in (-1, 1):
            c.ln([(80 + s * 16, 74), (80 + s * 38, 70)], OL, 2); c.ln([(80 + s * 16, 78), (80 + s * 38, 82)], OL, 2)
    elif name == 'gauge':
        c.pie(80, 100, 72, 180, 360, (40, 40, 55)); c.arc(80, 100, 72, 180, 360, OL, 6)
        c.ln([(8, 100), (152, 100)], OL, 6)
        c.pie(80, 100, 60, 180, 215, (235, 60, 60))
        c.pie(80, 100, 60, 325, 360, (90, 200, 90))
        c.pie(80, 100, 44, 180, 360, (40, 40, 55))
    im = c.img(); _items[name] = im
    return im


def gauge(frame, lvl, t, x=1480, y=470):
    """fuel gauge prop; lvl 0 = E (blinking), 1 = F"""
    g = item('gauge').copy()
    d = ImageDraw.Draw(g)
    s = g.width / 160
    ang = math.radians(180 - 165 * lvl - 8)
    cx, cy = 80 * s, 100 * s
    d.line([(cx, cy), (cx + 52 * s * math.cos(ang), cy - 52 * s * math.sin(ang))], fill=(255, 255, 255), width=int(7 * s))
    d.ellipse([cx - 9 * s, cy - 9 * s, cx + 9 * s, cy + 9 * s], fill=(255, 205, 50))
    paste_scaled(frame, g, x, y, 1.6)
    if lvl < 0.2 and int(t * 4) % 2 == 0:
        paste_scaled(frame, text_img('E', 70, (255, 70, 60), OL, 7), x - 120, y + 10, 1)
    if lvl > 0.8:
        paste_scaled(frame, text_img('F', 70, (110, 220, 110), OL, 7), x + 120, y + 10, 1)


def smoke(frame, t, x, y):
    d = ImageDraw.Draw(frame, 'RGBA')
    for k in range(4):
        ph = (t * 0.9 + k / 4) % 1
        r = 14 + 26 * ph
        d.ellipse([x - 40 * ph - r, y - 90 * ph - r, x - 40 * ph + r, y - 90 * ph + r],
                  fill=(150, 150, 160, int(200 * (1 - ph))))


POST_X = 1810
POST_TOP = GROUND - 470
KIT0 = (POST_X - 70, POST_TOP - 30)


def lamppost(frame):
    d = ImageDraw.Draw(frame)
    d.rectangle([POST_X - 14, POST_TOP, POST_X + 14, GROUND + 5], fill=(90, 95, 115), outline=OL, width=5)
    d.rectangle([POST_X - 32, GROUND - 20, POST_X + 32, GROUND + 5], fill=(90, 95, 115), outline=OL, width=5)
    d.line([(POST_X, POST_TOP + 6), (POST_X - 110, POST_TOP + 6)], fill=OL, width=16)
    d.line([(POST_X, POST_TOP + 6), (POST_X - 110, POST_TOP + 6)], fill=(90, 95, 115), width=8)
    d.ellipse([POST_X - 150, POST_TOP - 8, POST_X - 90, POST_TOP + 34], fill=(255, 240, 150), outline=OL, width=5)


def boom(frame, bx, by, fx):
    d = ImageDraw.Draw(frame)
    p0 = (fx + 175, GROUND - 360 + 165)
    d.line([p0, (bx, by + 30)], fill=OL, width=30)
    d.line([p0, (bx, by + 30)], fill=(255, 205, 50), width=20)
    d.ellipse([p0[0] - 22, p0[1] - 22, p0[0] + 22, p0[1] + 22], fill=(90, 90, 105), outline=OL, width=4)
    d.rounded_rectangle([bx - 45, by, bx + 45, by + 60], 8, fill=(255, 120, 60), outline=OL, width=5)


def bucket_pos(ta, fx):
    p1 = (fx + 445, GROUND - 360 + 95)
    top = (KIT0[0] - 10, KIT0[1] + 30)
    low = (POST_X - 190, GROUND - 170)
    if ta < 2.4:
        e = ease_in_out(ta / 2.4); return p1[0] + (top[0] - p1[0]) * e, p1[1] + (top[1] - p1[1]) * e, False
    if ta < 3.2:
        return top[0], top[1], ta >= 2.8
    if ta < 6.0:
        e = ease_in_out((ta - 3.2) / 2.8); return top[0] + (low[0] - top[0]) * e, top[1] + (low[1] - top[1]) * e, True
    return low[0], low[1], True


_seg0 = R.scene_seg


def scene_seg2(fi, t, cache):
    ti = t + 6 if t >= 18 else t          # internal scene time (same shift as render.scene_seg)
    kind = R.FRIENDS[fi]['kind']
    frame = _seg0(fi, t, cache)
    if ti >= 45: return frame
    if kind == 'tanker':
        if ti < 6:
            gauge(frame, 0.0, ti)
            smoke(frame, ti, BX + 20, GROUND - 60)
    if kind == 'lift':
        lamppost(frame)
        ta = ti - 26
        k = item('kitten')
        if ti < 26:
            paste_scaled(frame, k, KIT0[0], KIT0[1] + 3 * math.sin(ti * 6), 1.0)
            if int(ti * 2) % 3 == 0:
                paste_scaled(frame, text_img('MEO!', 56, (255, 255, 255), OL, 6), KIT0[0] + 20, KIT0[1] - 95, 1)
        elif ta < 6.5:
            bx, by, has = bucket_pos(ta, FX)
            if not has: paste_scaled(frame, k, KIT0[0], KIT0[1], 1.0)
            boom(frame, bx, by, FX)
            if has: paste_scaled(frame, k, bx, by - 20, 0.85)
        else:
            hop = abs(math.sin(ti * 5)) * 18 if ta < 12 else 0
            paste_scaled(frame, k, POST_X - 190, GROUND - 60 - hop, 1.0)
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
    if kind == 'tanker':
        if ta < 7:
            d = ImageDraw.Draw(frame)
            hx, hy = fx + 40, GROUND - 120
            bx, by = BX + 60, GROUND - 120
            pts = [(hx, hy), ((hx + bx) / 2 + 60, GROUND - 30), (bx + 80, GROUND - 40), (bx, by)]
            d.line(pts, fill=OL, width=14, joint='curve')
            d.line(pts, fill=(60, 60, 70), width=8, joint='curve')
        count_items(frame, ta, 'drop', 1250, 360)
        if 6.0 <= ta < 9:
            gauge(frame, 1.0, ta, 1760, 420)
        snd_text(frame, 'ĐẦY BÌNH RỒI!', 1400, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'ĐÈN XĂNG SÁNG: ĐỔ NGAY!', 1300, 175, ta, 8.4, (255, 255, 255), 72)
        return True
    if kind == 'lift':
        count_items(frame, ta, 'heart', 1150, 300, sc=0.95)
        snd_text(frame, 'MEO! CẢM ƠN NHÉ!', 1350, 175, ta, 6.3, (255, 215, 60))
        snd_text(frame, 'THẤY MÈO KẸT: GỌI NGƯỜI LỚN!', 1250, 175, ta, 8.4, (255, 255, 255), 68)
        return True
    return False


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 215, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return f['qt'][0], f['qt'][1], ORANGE


def quiz_voice(f):
    return f['qv']


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    hook='CÓ BIẾN RỒI!', vq='Hết xăng rồi! Ai cứu Bíp?', teaser='TẬP 41: AI SẼ ĐẾN CỨU BÍP?',
    title1='XE BÍP NHỎ', title2='HẾT XĂNG RỒI!',
    subtitle='Hết xăng giữa đường, mèo kẹt cột đèn… ai đến cứu?',
    preview_title='HÔM NAY AI ĐẾN CỨU BÍP?',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Đi thôi!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Hết xăng giữa đường, ai cứu Bíp đây?'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Hết xăng rồi!'),
                 (7.7, 'B', 'Bíp bíp!')],
    review_voice=lambda f: cap(f['short']) + '!',
    parade_title='CẢM ƠN CÁC BẠN CỨU TINH!', parade_voice='Cảm ơn các bạn cứu tinh!',
    parade_line=lambda f: {'tanker': 'Xe bồn xăng: hết xăng có tớ!',
                           'lift': 'Xe thang: cao mấy cũng với tới!'}.get(f['kind'], cap(f['short']) + '!'),
    grid_title='CÁC BẠN CỨU TINH!', grid_voice='Các bạn cứu tinh đây rồi!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Hết xăng giữa đường • Mèo kẹt cột đèn', 'TẬP 41', ['tanker', 'lift'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()
