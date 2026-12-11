"""Tập 10: Bé học trái cây cùng xe Bíp."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

LEAF = (70, 170, 70); STEM = (120, 80, 45)
BANANA = (255, 215, 50); APPLE = (225, 45, 55); ORANGEF = (255, 150, 30); MELON = (235, 60, 75)
MANGO = (255, 185, 40); GRAPE = (140, 70, 190); STRAW = (240, 50, 80); DRAGON = (235, 60, 150)


def leaf(c, x, y, s, ang=30):
    a = math.radians(ang)
    pts = []
    for i in range(20):
        u = i / 19
        w = math.sin(u * math.pi) * 0.22 * s
        px, py = u * 0.55 * s, -w
        pts.append((x + px * math.cos(a) - py * math.sin(a), y - (px * math.sin(a) + py * math.cos(a))))
    for i in range(19, -1, -1):
        u = i / 19
        w = math.sin(u * math.pi) * 0.22 * s
        px, py = u * 0.55 * s, w
        pts.append((x + px * math.cos(a) - py * math.sin(a), y - (px * math.sin(a) + py * math.cos(a))))
    c.poly(pts, LEAF, OL, 4)


def fruit(c, k, cx, cy, s, w=6):
    """draw fruit k centred at (cx,cy), size s; returns eye centre y"""
    if k == 'banana':
        pts = []
        for i in range(31):
            a = math.radians(20 + 140 * i / 30)
            pts.append((cx + 1.45 * s * math.cos(a), cy - 0.75 * s + 1.5 * s * math.sin(a)))
        for i in range(30, -1, -1):
            a = math.radians(28 + 124 * i / 30)
            pts.append((cx + 1.2 * s * math.cos(a), cy - 0.95 * s + 1.1 * s * math.sin(a)))
        c.poly(pts, BANANA, OL, w)
        c.rr(cx + 1.2 * s, cy - 0.35 * s, cx + 1.38 * s, cy - 0.12 * s, 4, STEM, OL, 3)
        c.el(cx - 1.32 * s, cy - 0.2 * s, 0.07 * s, 0.07 * s, STEM, None)
        return cy + 0.42 * s
    if k == 'apple':
        c.ln([(cx, cy - 0.8 * s), (cx + 0.08 * s, cy - 1.15 * s)], STEM, max(4, 0.08 * s))
        leaf(c, cx + 0.06 * s, cy - 1.0 * s, s, 25)
        c.el(cx - 0.42 * s, cy + 0.05 * s, 0.62 * s, 0.82 * s, APPLE, OL, w)
        c.el(cx + 0.42 * s, cy + 0.05 * s, 0.62 * s, 0.82 * s, APPLE, OL, w)
        c.el(cx, cy + 0.1 * s, 0.7 * s, 0.75 * s, APPLE, None)
        c.el(cx - 0.55 * s, cy - 0.3 * s, 0.14 * s, 0.2 * s, (255, 150, 150), None)
        return cy - 0.05 * s
    if k == 'orangef':
        c.el(cx, cy, s, s, ORANGEF, OL, w)
        for (dx, dy) in [(-0.5, 0.3), (0.45, 0.45), (0.1, 0.65), (-0.2, 0.5), (0.6, 0.1)]:
            c.el(cx + dx * s, cy + dy * s, 0.04 * s, 0.04 * s, shade(ORANGEF, 0.8), None)
        c.el(cx - 0.5 * s, cy - 0.45 * s, 0.14 * s, 0.1 * s, (255, 210, 150), None)
        leaf(c, cx, cy - 0.95 * s, s, 35)
        return cy - 0.1 * s
    if k == 'melon':
        oy = cy - 0.45 * s
        c.pie(cx, oy, 1.22 * s, 0, 180, (60, 150, 60))
        c.pie(cx, oy, 1.06 * s, 0, 180, (190, 235, 150))
        c.pie(cx, oy, 0.96 * s, 0, 180, MELON)
        c.arc(cx, oy, 1.22 * s, 0, 180, OL, w)
        c.ln([(cx - 1.22 * s, oy), (cx + 1.22 * s, oy)], OL, w)
        for (dx, dy) in [(-0.6, 0.25), (0.6, 0.25), (-0.3, 0.6), (0.3, 0.6), (0, 0.78)]:
            c.el(cx + dx * s, oy + dy * s, 0.05 * s, 0.08 * s, OL, None)
        return oy + 0.22 * s
    if k == 'mango':
        pts = []
        for i in range(60):
            a = 2 * math.pi * i / 60
            r = 1 + 0.12 * math.cos(a - 0.6)
            pts.append((cx + 0.78 * s * r * math.cos(a), cy + 1.0 * s * math.sin(a) + 0.1 * s * math.cos(a)))
        c.poly(pts, MANGO, OL, w)
        c.el(cx + 0.35 * s, cy - 0.5 * s, 0.3 * s, 0.35 * s, (150, 200, 70), None)
        c.ln([(cx + 0.15 * s, cy - 0.98 * s), (cx + 0.2 * s, cy - 1.2 * s)], STEM, max(4, 0.07 * s))
        leaf(c, cx + 0.2 * s, cy - 1.12 * s, s, 15)
        return cy - 0.05 * s
    if k == 'grape':
        c.ln([(cx, cy - 1.0 * s), (cx + 0.05 * s, cy - 1.25 * s)], STEM, max(4, 0.07 * s))
        leaf(c, cx + 0.03 * s, cy - 1.12 * s, s, 20)
        r = 0.3 * s
        for row, n in enumerate([4, 3, 4, 3, 2]):
            for j in range(n):
                x = cx + (j - (n - 1) / 2) * 0.5 * s
                y = cy - 0.75 * s + row * 0.42 * s
                c.el(x, y, r, r, GRAPE, OL, max(3, w - 2))
                c.el(x - 0.1 * s, y - 0.1 * s, 0.07 * s, 0.07 * s, (200, 160, 240), None)
        c.el(cx, cy - 0.12 * s, 0.62 * s, 0.38 * s, GRAPE, None)
        return cy - 0.15 * s
    if k == 'straw':
        pts = []
        for i in range(61):
            u = i / 60
            y = cy - 0.75 * s + u * 1.8 * s
            hw = s * 0.98 * (1 - u) ** 0.65 * min(1, 0.55 + u * 3)
            pts.append((cx + hw, y))
        pts += [(2 * cx - x, y) for (x, y) in reversed(pts)]
        c.poly(pts, STRAW, OL, w)
        for (dx, dy) in [(-0.55, -0.4), (0, -0.45), (0.55, -0.4), (-0.6, 0.15), (0.6, 0.15), (-0.3, 0.55), (0.3, 0.55), (0, 0.8)]:
            c.el(cx + dx * s, cy + dy * s, 0.045 * s, 0.07 * s, (255, 230, 120), None)
        c.poly(star_pts(cx, cy - 0.78 * s, 0.5 * s, n=6, inner=0.45), LEAF, OL, 4)
        return cy - 0.05 * s
    if k == 'dragon':
        for i in range(10):
            a = math.radians(-90 + i * 36 + 18)
            bx, by = cx + 0.82 * s * math.cos(a), cy + 1.0 * s * math.sin(a)
            tx, ty = cx + 1.12 * s * math.cos(a + 0.25), cy + 1.3 * s * math.sin(a + 0.25)
            c.poly([(bx - 0.15 * s * math.sin(a), by + 0.15 * s * math.cos(a)), (tx, ty),
                    (bx + 0.15 * s * math.sin(a), by - 0.15 * s * math.cos(a))], (120, 200, 80), OL, 3)
        c.el(cx, cy, 0.85 * s, 1.02 * s, DRAGON, OL, w)
        for (dx, dy) in [(-0.5, -0.4), (0.5, -0.4), (-0.55, 0.45), (0.55, 0.45), (0, 0.75)]:
            c.poly([(cx + dx * s - 0.12 * s, cy + dy * s + 0.1 * s), (cx + dx * s, cy + dy * s - 0.18 * s),
                    (cx + dx * s + 0.12 * s, cy + dy * s + 0.1 * s)], (130, 205, 90), OL, 3)
        return cy - 0.05 * s


def make_char(k):
    def builder():
        def d(c, blink, light):
            cx, cy, s = 170, 168, 140
            c.el(cx - 52, 346, 36, 15, (90, 80, 100), OL, 4)
            c.el(cx + 52, 346, 36, 15, (90, 80, 100), OL, 4)
            c.ln([(cx - 52, 290), (cx - 52, 336)], OL, 7); c.ln([(cx + 52, 290), (cx + 52, 336)], OL, 7)
            ey = fruit(c, k, cx, cy, s)
            er = 13 if k == 'banana' else 17
            c.el(cx - 48, ey + 34, 13, 8, (255, 150, 170), None)
            c.el(cx + 48, ey + 34, 13, 8, (255, 150, 170), None)
            eyes(c, [(cx - 25, ey), (cx + 25, ey)], er, blink)
            c.arc(cx, ey + 16, 16, 25, 155, OL, 5)
        return 340, 362, [], d
    return builder


FRIENDS = [
    dict(kind='banana', name='QUẢ CHUỐI', short='quả chuối', rgb=(235, 185, 20), tag='MÀU VÀNG', say='màu vàng, cong cong',
         land='VƯỜN CHUỐI', roof=(235, 185, 20), pitch=1.1,
         l0='Bíp bíp! Đi hái trái cây nào!', l1='Ơ, ai cong cong màu vàng thế kia?',
         act='Một quả, hai quả, ba quả chuối!',
         fl='Tớ màu vàng, cong cong, ăn ngọt lắm!', bye='Tớ đi chơi đây! Hẹn gặp lại!'),
    dict(kind='apple', name='QUẢ TÁO', short='quả táo', rgb=APPLE, tag='MÀU ĐỎ', say='màu đỏ, giòn giòn',
         land='VƯỜN TÁO', roof=APPLE, pitch=1.0,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ai đỏ au trên cây kia nhỉ?',
         act='Một quả, hai quả, ba quả táo!',
         fl='Tớ màu đỏ, cắn giòn giòn đó!', bye='Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='orangef', name='QUẢ CAM', short='quả cam', rgb=ORANGEF, tag='MÀU CAM', say='màu cam, tròn tròn',
         land='VƯỜN CAM', roof=(240, 140, 30), pitch=1.06,
         l0='Bíp bíp! Thơm quá!', l1='Ơ, ai tròn tròn giống tớ màu cam thế?',
         act='Một quả, hai quả, ba quả cam!',
         fl='Uống nước cam cho khỏe nhé!', bye='Tớ lăn đi đây! Hẹn gặp lại!'),
    dict(kind='melon', name='DƯA HẤU', short='dưa hấu', rgb=MELON, tag='VỎ XANH, RUỘT ĐỎ', say='vỏ xanh, ruột đỏ',
         land='RUỘNG DƯA', roof=(60, 150, 60), pitch=0.9,
         l0='Bíp bíp! Trời nắng quá!', l1='Ai có vỏ xanh ruột đỏ kia nhỉ?',
         act='Một miếng, hai miếng, ba miếng dưa hấu!',
         fl='Ăn dưa hấu mát lạnh luôn!', bye='Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='mango', name='QUẢ XOÀI', short='quả xoài', rgb=MANGO, tag='CHÍN VÀNG, THƠM', say='chín vàng, thơm lừng',
         land='VƯỜN XOÀI', roof=(240, 160, 40), pitch=0.95,
         l0='Bíp bíp! Mình đi tiếp thôi!', l1='Ơ, ai thơm lừng thế kia?',
         act='Một quả, hai quả, ba quả xoài!',
         fl='Xoài chín vàng, thơm lừng đó!', bye='Tớ đi chơi đây! Hẹn gặp lại!'),
    dict(kind='grape', name='CHÙM NHO', short='chùm nho', rgb=GRAPE, tag='MÀU TÍM', say='màu tím, từng chùm',
         land='VƯỜN NHO', roof=GRAPE, pitch=1.14,
         l0='Bíp bíp! Vui quá đi!', l1='Ai có nhiều quả tròn nhỏ thế kia?',
         act='Một chùm, hai chùm, ba chùm nho!',
         fl='Tớ màu tím, mọc thành từng chùm!', bye='Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='straw', name='DÂU TÂY', short='dâu tây', rgb=STRAW, tag='CHẤM VÀNG XINH XINH', say='màu đỏ, chấm vàng',
         land='VƯỜN DÂU', roof=(255, 110, 150), pitch=1.2,
         l0='Bíp bíp! Đi tiếp nào!', l1='Ơ, ai có chấm vàng xinh xinh kia?',
         act='Một quả, hai quả, ba quả dâu tây!',
         fl='Tớ màu đỏ, có chấm vàng xinh xinh!', bye='Tớ đi đây! Hẹn gặp lại!'),
    dict(kind='dragon', name='THANH LONG', short='thanh long', rgb=DRAGON, tag='MÀU HỒNG', say='màu hồng, có tai xanh',
         land='VƯỜN THANH LONG', roof=(235, 60, 150), pitch=0.88,
         l0='Bíp bíp! Đến vườn cuối rồi!', l1='Ai màu hồng có nhiều tai xanh thế?',
         act='Một quả, hai quả, ba quả thanh long!',
         fl='Tớ màu hồng, ruột trắng chấm đen đó!', bye='Tớ đi đây! Hẹn gặp lại!'),
]

for f in FRIENDS:
    BUILDERS[f['kind']] = make_char(f['kind'])
    R.VEH[f['kind']] = Veh(f['kind'])

_mini = {}
def mini(k, sz=120):
    key = (k, sz)
    if key not in _mini:
        c = Cv(sz, sz, 2); fruit(c, k, sz / 2, sz / 2 + sz * 0.05, sz * 0.34, 4); _mini[key] = c.img()
    return _mini[key]


FBY = {f['kind']: f for f in FRIENDS}
NUMW = ['MỘT', 'HAI', 'BA']


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    f = FBY[kind]
    v = R.VEH[kind]; top = GROUND - v.Hh
    if ta < 6.6:
        for j in range(3):
            tk = 0.5 + 0.75 * j
            if ta < tk: continue
            sc = back_out((ta - tk) / 0.4) * (1 if ta < 6.2 else clamp((6.6 - ta) / 0.4))
            sc *= 1 + 0.05 * math.sin((ta - tk) * 6)
            x = 760 + j * 320; y = 380
            paste_scaled(frame, mini(kind, 240), x, y, sc)
            paste_scaled(frame, text_img(str(j + 1), 90, (255, 215, 60), OL, 9), x, y - 150, sc)
    else:
        tl = ta - 6.6
        p = back_out(tl / 0.6)
        for j in range(8):
            a = j * math.pi / 4 + tl * 1.2
            r = 250 * p
            paste_scaled(frame, mini(kind), fx + 170 + r * math.cos(a), top + 175 + r * 0.75 * math.sin(a),
                         p * (1 if tl < 5 else clamp((5.4 - tl) / 0.4)))
    return True


def quiz_icon(o):
    return mini(o['kind'], 220)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'ĐÂU LÀ', f['name'] + '?', f['rgb']


def quiz_voice(f):
    return 'Đố các bạn: đâu là ' + f['short'] + '?', 'Đúng rồi! Đây là ' + f['short'] + '! Các bạn giỏi quá!'


def cap(s): return s[0].upper() + s[1:]


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=False, quiz_voice=quiz_voice,
    teaser='TẬP 10: BÉ HỌC TRÁI CÂY!', title1='BÉ HỌC', title2='TRÁI CÂY',
    subtitle='Cùng xe Bíp đi thăm 8 vườn trái cây',
    preview_title='HÔM NAY BÉ HỌC TRÁI CÂY!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi thăm vườn trái cây. Đi cùng tớ nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Tám bạn trái cây đang chờ bé đó!'),
                 (4.6, 'N', 'Bé học trái cây!'), (5.9, 'N', 'Cùng xe Bíp đi thăm tám vườn trái cây nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Hôm nay mình gặp chuối, táo, cam, dưa hấu và nhiều bạn nữa!'),
                 (22, 'B', 'Hôm nay tớ đi thăm vườn trái cây. Đi cùng tớ nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ': ' + f['say'] + '!',
    parade_title='CÁC BẠN TRÁI CÂY DIỄU HÀNH!', parade_voice='Các bạn trái cây cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['say'] + '!',
    grid_title='TẤT CẢ CÁC BẠN TRÁI CÂY!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='name',
    out='/home/claude/work/B10',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('BÉ HỌC TRÁI CÂY', 'Chuối • Táo • Cam • Dưa hấu • Dâu tây', 'TẬP 10', ['banana', 'melon', 'straw'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()
