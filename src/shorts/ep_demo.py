"""Demo/test episode for the vertical short engine (reuses Tập 15 farm vehicles). NOT for posting."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shortlib as S
sys.path.append(os.path.join(HERE, '..', 'tap15-tap16'))
import epA as A          # registers farm vehicles + farm background strips

def F(kind, name, short, tag, rgb, l1, act, items, sound, fl, q, pitch):
    return dict(kind=kind, name=name, short=short, tag=tag, rgb=rgb, l1=l1, hello='Chào bé! Tớ là ' + short + '!',
                act=act, items=items, sound=sound, fl=fl, bye='Tớ đi làm việc đây! Tạm biệt!', q='Đố bé: ' + q,
                a='Đúng rồi! Là ' + short + '! Bé giỏi quá!', qtop='ĐỐ BÉ: AI', qmid=tag + '?', pitch=pitch)

FR = [F('cn', 'XE CÔNG NÔNG', 'xe công nông', 'CHỞ BẮP', (60, 140, 230), 'Ơ, ai chở nhiều bắp vàng thế kia?',
        'Xe công nông chở bắp: một bắp, hai bắp, ba bắp!', ['corn'] * 3, 'TẠCH TẠCH!', 'Bắp vàng ngọt lắm đó!', 'ai chở bắp về nhà?', 0.9),
      F('hay', 'XE CHỞ RƠM', 'xe chở rơm', 'CHỞ RƠM', (70, 170, 70), 'Ai chở nhiều kiện rơm thế kia?',
        'Xe chở rơm mang rơm cho bò: một, hai, ba kiện rơm!', ['bale'] * 3, 'ỤM BÒ!', 'Các bạn bò ăn no rồi!', 'ai chở rơm cho bò?', 0.86),
      F('egg', 'XE CHỞ TRỨNG', 'xe chở trứng', 'CHỞ TRỨNG', (240, 110, 150), 'Ai chở nhiều trứng thế kia?',
        'Xe chở trứng đi thật chậm: một quả, hai quả, ba quả!', ['egg'] * 3, 'CỤC TÁC!', 'Đi chậm thôi, kẻo vỡ trứng!', 'ai chở trứng gà?', 1.14),
      F('harv', 'MÁY GẶT LÚA', 'máy gặt lúa', 'GẶT LÚA', (60, 160, 70), 'Ai to to, có guồng quay kia nhỉ?',
        'Máy gặt lúa gặt lúa chín vàng: một bó, hai bó, ba bó!', ['rice'] * 3, 'XOẠT XOẠT!', 'Lúa thành gạo, nấu cơm cho bé!', 'ai gặt lúa chín vàng?', 0.8)]

S.run(dict(out='/home/claude/work/SDEMO', title1='XE BÍP NHỎ', title2='VỀ NÔNG TRẠI', subtitle='Bé đoán xem ai làm gì nhé!',
           hook='ĐỐ BÉ: AI ĐÂY?', hook_voice='Đố bé, ai đây?', title_voice='Xe Bíp nhỏ về nông trại!',
           badge='TẬP 99', cover_sub='Máy gặt lúa • Xe chở rơm', friends=FR, item=A.item,
           pitch={f['kind']: f['pitch'] for f in FR}))
