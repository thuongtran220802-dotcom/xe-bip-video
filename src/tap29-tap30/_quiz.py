def quiz_icon(o):
    return C.fit_img(C.pic(o['kind']), 215, 150)


def quiz_text(f, reveal):
    if reveal: return 'ĐÚNG RỒI!', f['name'] + '!', f['rgb']
    return 'AI', f['tag'] + '?', ORANGE


def cap(s): return s[0].upper() + s[1:]


def quiz_voice(f):
    return ('Đố các bạn: ai ' + f['job'] + '?',
            'Đúng rồi! ' + cap(f['short']) + ' ' + f['job'] + '! Các bạn giỏi quá!')


CFG = dict(
    friends=FRIENDS, action=action, quiz_icon=quiz_icon, quiz_text=quiz_text, quiz_labels=True, quiz_voice=quiz_voice,
    teaser='TẬP 27: BÍP ĐI SỞ THÚ!', title1='XE BÍP NHỎ', title2='ĐI SỞ THÚ',
    subtitle='Gặp tám bạn xe chăm sóc các bạn thú',
    preview_title='HÔM NAY BÍP ĐI SỞ THÚ!',
    intro_bubbles=[(7.6, 8.9, 'Bíp bíp!'), (9, 12.8, 'Xin chào các bạn!'), (13, 16.8, 'Tớ là xe Bíp đây!'),
                   (22, 26.8, 'Hôm nay tớ đi sở thú! Các bạn đi cùng nhé!'), (27, 29.3, 'Bíp bíp! Xuất phát!')],
    intro_voice=[(0.3, 'N', 'Bé ơi! Sở thú có rất nhiều bạn xe chăm chỉ đó!'),
                 (4.6, 'N', 'Xe Bíp nhỏ đi sở thú!'), (6.0, 'N', 'Gặp tám bạn xe chăm sóc các bạn thú nhé!'),
                 (7.7, 'B', 'Bíp bíp!'), (9, 'B', 'Xin chào các bạn!'), (13, 'B', 'Tớ là xe Bíp đây!'),
                 (17.2, 'N', 'Sở thú có khỉ, có voi, có hươu cao cổ! Mình cùng xem các bạn xe làm gì nhé!'),
                 (22, 'B', 'Hôm nay tớ đi sở thú! Các bạn đi cùng nhé!'), (27, 'B', 'Bíp bíp! Xuất phát!')],
    review_voice=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    parade_title='CÁC BẠN XE SỞ THÚ DIỄU HÀNH!', parade_voice='Các bạn xe sở thú cùng diễu hành nào!',
    parade_line=lambda f: cap(f['short']) + ' ' + f['job'] + '!',
    grid_title='TẤT CẢ CÁC BẠN XE SỞ THÚ!', grid_voice='Tất cả các bạn đây rồi! Mình cùng đếm nhé!', grid_label='tag',
    out='/home/claude/work/A27',
)
C.install(CFG)
PITCH = {f['kind']: f['pitch'] for f in FRIENDS}
COVER = ('XE BÍP NHỎ', 'Đi sở thú • Xe chở chuối • Xe tắm voi', 'TẬP 27', ['banana', 'spray'])

