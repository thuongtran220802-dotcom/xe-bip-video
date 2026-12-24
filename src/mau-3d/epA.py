"""Tập 33: Xe Bíp nhỏ học tiếng kêu của xe."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import *
import render as R
import common as C
from PIL import Image, ImageDraw
from render import paste_scaled, back_out, clamp, ease_out

BASE_ACTION = R.action


def F(kind, name, short, snd, rgb, land, roof, pitch, l0, l1, fl, bye, tip):
    return dict(kind=kind, name=name, short=short, snd=snd, tag=snd + '!', rgb=rgb, land=land, roof=roof,
                pitch=pitch, l0=l0, l1=l1, fl=fl, bye=bye, tip=tip,
                job='kêu ' + snd.lower(),
                act=short[0].upper() + short[1:] + ' kêu: ' + ' '.join([snd[0] + snd[1:].lower() + '!'] * 3))


FRIENDS = [
    F('fire', 'XE CỨU HỎA', 'xe cứu hỏa', 'Ò Í E', (230, 50, 50), 'TRẠM CỨU HỎA', (225, 60, 55), 0.86,
      'Bíp bíp! Ồ, tiếng gì kêu to thế nhỉ?', 'Tiếng còi từ trạm cứu hỏa kìa!',
      'Nghe tiếng ò í e, mọi người nhường đường cho tớ nhé!', 'Ò í e! Hẹn gặp lại!', 'NHƯỜNG ĐƯỜNG!'),
    F('amb', 'XE CỨU THƯƠNG', 'xe cứu thương', 'Ò E', (230, 70, 95), 'BỆNH VIỆN', (240, 100, 120), 1.05,
      'Bíp bíp! Ồ, lại có tiếng còi nữa!', 'Ai có dấu cộng màu đỏ kia nhỉ?',
      'Tớ chở người bệnh đến bệnh viện thật nhanh!', 'Ò e ò e! Hẹn gặp lại!', 'NHƯỜNG ĐƯỜNG!'),
    F('police', 'XE CẢNH SÁT', 'xe cảnh sát', 'Í U', (50, 100, 210), 'ĐỒN CẢNH SÁT', (60, 110, 210), 0.9,
      'Bíp bíp! Đến ngã tư rồi!', 'Ai có đèn nhấp nháy kia nhỉ?',
      'Đèn đỏ thì dừng lại, đèn xanh mới được đi nhé!', 'Í u í u! Hẹn gặp lại!', 'ĐÈN ĐỎ DỪNG LẠI!'),
    F('bus', 'XE BUÝT', 'xe buýt', 'BIM BIM', (235, 165, 20), 'TRẠM XE BUÝT', (250, 180, 40), 0.95,
      'Bíp bíp! Ồ, trạm xe buýt kìa!', 'Ai to dài chở nhiều bạn thế kia?',
      'Các bạn lên xe xếp hàng và ngồi ngay ngắn nhé!', 'Bim bim! Hẹn gặp lại!', 'XẾP HÀNG NHÉ!'),
    F('garbage', 'XE CHỞ RÁC', 'xe chở rác', 'RẦM RẦM', (60, 150, 80), 'KHU PHỐ', (80, 170, 90), 0.88,
      'Bíp bíp! Sáng sớm rồi!', 'Ai đang kêu rầm rầm thế kia?',
      'Bé nhớ bỏ rác vào thùng cho phố sạch đẹp nhé!', 'Rầm rầm! Hẹn gặp lại!', 'BỎ RÁC ĐÚNG CHỖ!'),
    F('ice', 'XE BÁN KEM', 'xe bán kem', 'LENG KENG', (235, 95, 165), 'CÔNG VIÊN', (255, 140, 190), 1.14,
      'Bíp bíp! Ồ, có tiếng nhạc vui quá!', 'Ai đang kêu leng keng kia nhỉ?',
      'Kem lạnh lắm, bé ăn từ từ thôi nhé!', 'Leng keng! Hẹn gặp lại!', 'ĂN TỪ TỪ NHÉ!'),
    F('delivery', 'XE GIAO HÀNG', 'xe giao hàng', 'TIN TIN', (230, 125, 40), 'BƯU ĐIỆN', (240, 150, 50), 0.97,
      'Bíp bíp! Đến bưu điện rồi!', 'Ai chở nhiều thùng hàng thế kia?',
      'Tớ mang quà đến tận nhà cho các bạn đó!', 'Tin tin! Hẹn gặp lại!', 'QUÀ ĐẾN RỒI!'),
    F('dump', 'XE BEN', 'xe ben', 'ẦM ẦM', (225, 150, 20), 'CÔNG TRƯỜNG', (240, 170, 30), 0.82,
      'Bíp bíp! Ồ, công trường xây nhà!', 'Ai đang kêu ầm ầm thế kia?',
      'Công trường nguy hiểm lắm, bé đứng thật xa nhé!', 'Ầm ầm! Hẹn gặp lại!', 'ĐỨNG XA RA NHÉ!'),
]
FRIENDS[0].update(l0='Ôi không! Có khói bốc lên kìa!', l1='Cháy rồi! Ai giúp với?!', alarm='CHÁY RỒI!', hero='XE CỨU HỎA ĐẾN!',
                  fl='Lửa tắt rồi! Thấy cháy, bé gọi người lớn ngay nhé!')
FRIENDS[1].update(l0='Ôi không! Có bạn nhỏ bị ngã xe đạp!', alarm='CÓ BẠN BỊ NGÃ!', hero='XE CỨU THƯƠNG ĐẾN!',
                  fl='Bạn ấy được chăm sóc rồi! Đi xe đạp, bé nhớ đội mũ bảo hiểm nhé!')
FBY = {f['kind']: f for f in FRIENDS}


def cap(s): return s[0].upper() + s[1:]


_burst = {}
def burst(s, col):
    key = (s, col)
    if key in _burst: return _burst[key]
    c = Cv(420, 260, 2)
    pts = []
    for i in range(28):
        a = math.pi * 2 * i / 28
        r = 1.0 if i % 2 == 0 else 0.8
        pts.append((210 + 200 * r * math.cos(a), 130 + 120 * r * math.sin(a)))
    c.poly(pts, (255, 255, 255), OL, 6)
    im = c.img()
    t = C.fit_text(s + '!', 78, col, 340, 8)
    im.alpha_composite(t, (210 - t.width // 2, 130 - t.height // 2))
    _burst[key] = im
    return im


def snd_text(frame, s, x, y, ta, t0, col=(255, 255, 255), sz=84):
    if ta < t0: return
    tl = ta - t0
    if tl > 2.2: return
    paste_scaled(frame, C.fit_text(s, sz, col, 760, 9), x, y - 40 * tl, back_out(tl / 0.3) * (1 if tl < 1.9 else clamp((2.2 - tl) / 0.3)))


def action(frame, kind, ta, fx):
    if kind not in FBY: return False
    BASE_ACTION(frame, kind, ta, fx)
    f = FBY[kind]
    im = burst(f['snd'], f['rgb'])
    for k in range(3):
        tk = 1.3 + 1.0 * k
        if ta < tk: continue
        p = back_out((ta - tk) / 0.4) * clamp((6.0 - ta) / 0.4)
        if p <= 0: continue
        x = 990 + k * 310; y = 390 + 12 * math.sin(ta * 5 + k) - (30 if k == 1 else 0)
        paste_scaled(frame, im, x, y, p * (1 + 0.05 * math.sin(ta * 12 + k)))
        paste_scaled(frame, text_img(str(k + 1), 72, (255, 215, 60), OL, 8), x - 150, y - 110, p)
        if ta - tk < 0.6:
            R.stars_burst(frame, x, y, (ta - tk) / 0.6 * 0.9, n=6, r0=90, r1=200)
    snd_text(frame, f['snd'] + '!', 1250, 300, ta, 6.3, f['rgb'], 110)
    snd_text(frame, f['tip'], 1250, 300, ta, 8.4, (255, 215, 60))
    return True


def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 330, 170)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'XE NÀO KÊU', '“' + f['snd'] + '”?', ORANGE


def quiz_voice(f):
    s = f['snd'].lower()
    return ('Đố các bạn: xe nào kêu ' + s + '?',
            'Đúng rồi! ' + cap(f['short']) + ' kêu ' + s + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    hook='CÓ BIẾN RỒI!', vq='Ai sẽ đến cứu Bíp?', teaser='TẬP 33: AI SẼ ĐẾN CỨU BÍP?', title1='XE BÍP NHỎ', title2='TIẾNG KÊU CỦA XE',
    subtitle='Ò í e, bim bim, leng keng… bé nói theo nhé!',
    preview_title='HÔM NAY NGHE TIẾNG CÁC BẠN XE!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp màu cam đây!'),
                   (22, 26.8, 'Mình đi nghe tiếng tám bạn xe nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Có biến rồi! Ai sẽ đến cứu Bíp đây?'),
                 (4.6, 'N', 'Xe Bíp nhỏ!'), (6.0, 'N', 'Học tiếng kêu của xe!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp màu cam đây!'),
                 (17.2, 'N', 'Mỗi bạn xe có một tiếng kêu riêng! Bé lắng nghe và nói theo nhé!'),
                 (22, 'B', 'Mình đi nghe tiếng tám bạn xe nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' kêu: ' + f['snd'].lower() + '!',
    parade_title='CÁC BẠN XE CÙNG KÊU NÀO!', parade_voice='Các bạn xe cùng diễu hành và kêu thật to nào!',
    parade_line=lambda f: cap(f['short']) + ': ' + f['snd'].lower() + '!',
    grid_title='TẤT CẢ CÁC BẠN XE!', grid_voice='Tất cả các bạn xe đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A', short=True,
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Học tiếng kêu của xe • Ò í e • Bim bim', 'TẬP 33', ['ice', 'police', 'fire'])

if __name__ == '__main__':
    os.makedirs(CFG['out'], exist_ok=True)
    C.main()
HORN3 = True
