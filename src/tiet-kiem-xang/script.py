ROOT=185.0; BPM=116
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def T(a,b): return ("throttle",a,b)
def Q(q,a=None): return ("quiz",q,a)
H=("Đề-pa đột ngột","Đi sai số","Lốp non","Chở đồ thừa","Nổ máy chờ lâu","Bỏ quên bảo dưỡng")
SUM=("Ga đều, không thốc ga","Đúng số, tốc độ ổn định","Nhìn xa, nhả ga sớm","Chờ lâu thì tắt máy","Lốp đủ hơi","Bảo dưỡng đúng hẹn")
def V(t,i,n,m="num"): return ("list",t,i,n,m)
SCENES=[
S("hook","","green",[
 L("Cùng một chiếc xe máy, cùng một quãng đường, sao có người đổ xăng ít hơn bạn?",("race",),0.4),
 L("Nhiều khi không phải do xe. Mà do tay ga, đôi chân và vài thói quen nhỏ.",B("DO THÓI QUEN?","không chỉ do chiếc xe")),
 L("Sáu thủ phạm sau đây đang âm thầm uống xăng của bạn. Đếm xem bạn dính mấy cái nhé.",B("6 THỦ PHẠM","uống xăng thầm lặng"),0.5),
]),
S("list","DANH SÁCH THỦ PHẠM","navy",[
 L("Mình là Bíp. Đây là danh sách, nhìn nhanh một lượt.",B("ĐIỂM DANH")),
 L("Đề-pa đột ngột, đi sai số, lốp non.",V("THỦ PHẠM",H,3,"x")),
 L("Chở đồ thừa, nổ máy chờ lâu, và bỏ quên bảo dưỡng.",V("THỦ PHẠM",H,6,"x")),
 L("Giờ mình xử từng tên một.",B("XỬ TỪNG TÊN"),0.5),
]),
S("throttle","THỦ PHẠM 1: THỐC GA","red",[
 L("Đèn xanh vừa bật, bạn vặn ga hết cỡ để vọt lên trước. Nghe quen không?",T(0.95,"VỌT LÊN?")),
 L("Ga càng gắt, máy càng phải uống nhiều xăng để tăng tốc.",T(0.95,"UỐNG XĂNG")),
 L("Mà chạy vài trăm mét sau lại gặp đèn đỏ. Phần xăng vừa đốt coi như mất vào má phanh.",("signal",)),
 L("Hãy vặn ga từ từ, đều tay, để tốc độ tăng dần.",T(0.4,"GA ĐỀU")),
 L("Mẹo tưởng tượng: trong rổ xe có ly trà đá, đừng để nó đổ.",("cup",)),
 L("Ly không đổ thì tay ga của bạn đã đủ mượt. Chuyện này không tốn một đồng nào.",B("MIỄN PHÍ","mà hiệu quả"),0.5),
]),
S("gear","THỦ PHẠM 2: SAI SỐ","cream",[
 L("Ai đi xe số, phần này dành cho bạn.",("gear",0)),
 L("Đi số thấp mà chạy nhanh, máy gầm rú, vòng tua cao, tốn xăng.",("gear",1)),
 L("Đi số cao mà chạy quá chậm, máy ì, giật cục, cũng chẳng tiết kiệm.",("gear",2)),
 L("Nguyên tắc đơn giản: tốc độ nào thì số đó. Xe nhanh dần thì lên số dần.",("gear",3)),
 L("Đi xe tay ga thì không cần về số, nhưng càng phải giữ ga cho ổn định.",B("XE TAY GA","giữ ga ổn định"),0.5),
]),
S("speed","TỐC ĐỘ BAO NHIÊU?","navy",[
 L("Câu hỏi được hỏi nhiều nhất: chạy bao nhiêu cây số một giờ thì đỡ tốn?",("gauge",45)),
 L("Một số bài viết gợi ý trong phố nên giữ khoảng bốn mươi đến năm mươi cây số một giờ.",("gauge",45)),
 L("Đó là con số tham khảo. Xe khác nhau, đường khác nhau, mức tối ưu cũng khác.",B("THAM KHẢO","không phải con số thần kỳ")),
 L("Điều quan trọng hơn là giữ tốc độ đều, đừng vọt lên rồi phanh lại liên tục.",("wave",)),
 L("Chạy càng nhanh, gió cản càng mạnh, xe càng phải gắng sức.",("wind",)),
 L("Và tất nhiên, luôn chạy trong giới hạn tốc độ. Tiết kiệm xăng không đáng để đổi lấy an toàn.",B("AN TOÀN","luôn đứng trước"),0.5),
]),
S("look","NHÌN XA ĐỂ ĐỠ PHANH","sky",[
 L("Người lái tiết kiệm xăng thường nhìn rất xa.",("signal",)),
 L("Thấy đèn đỏ từ đằng trước, họ nhả ga sớm, để xe trôi theo đà.",("coast",)),
 L("Người khác thì giữ ga đến sát vạch rồi mới bóp phanh.",("brakehard",)),
 L("Cùng đến đèn đỏ một lúc, nhưng một người đã bỏ bớt được khoản xăng thừa.",B("NHẢ GA SỚM","đỡ xăng, đỡ phanh")),
 L("Nhớ là chỉ nhả ga thôi, vẫn giữ máy nổ và giữ số phù hợp.",B("ĐỪNG TẮT MÁY","khi xe đang chạy")),
 L("Tắt máy thả dốc là rất nguy hiểm, đừng bao giờ làm để tiết kiệm.",("warn","KHÔNG TẮT MÁY THẢ DỐC"),0.5),
]),
S("idle","THỦ PHẠM 3: NỔ MÁY CHỜ","red",[
 L("Đèn đỏ còn hơn nửa phút, mà máy vẫn nổ đều đều.",("timer",45)),
 L("Đứng yên mà máy chạy thì quãng đường bằng không, xăng thì vẫn vơi.",B("0 MÉT","mà vẫn tốn xăng")),
 L("Nhiều nguồn khuyên: dừng trên khoảng ba mươi giây thì nên tắt máy.",("timer",30)),
 L("Dừng vài giây rồi đi ngay thì cứ để máy nổ.",("timer",8)),
 L("Một số xe tay ga đời mới có chế độ tự ngắt máy. Xe bạn có thì nên tìm hiểu cách dùng.",B("TỰ NGẮT MÁY","xem xe bạn có không")),
 L("Ngồi quán cà phê đợi bạn thì càng nên tắt máy. Bạn của bạn luôn trễ hơn lời hứa.",("warn","ĐỢI BẠN: TẮT MÁY"),0.5),
]),
S("tyre","THỦ PHẠM 4: LỐP NON","green",[
 L("Thủ phạm này rất kín tiếng: bánh xe thiếu hơi.",("tyre",0)),
 L("Lốp non bị bẹp nhiều hơn, lăn nặng hơn, máy phải gắng hơn.",("tyre",1)),
 L("Đã vậy còn mau mòn và khó điều khiển.",B("LỢI BẤT CẬP HẠI","mòn lốp, khó lái")),
 L("Áp suất đúng được hãng ghi trên tem dán ở xe hoặc trong sách hướng dẫn.",("tyre",2)),
 L("Đừng nhìn bằng mắt hay đá thử bánh. Hãy đo bằng đồng hồ.",("tyre",3)),
 L("Khoảng hai tuần kiểm tra một lần là một thói quen tốt.",B("2 TUẦN","đo hơi một lần")),
 L("Cũng đừng bơm quá căng, vì xe sẽ xóc và bám đường kém.",("warn","KHÔNG BƠM QUÁ CĂNG"),0.5),
]),
S("load","THỦ PHẠM 5: CHỞ ĐỒ THỪA","cream",[
 L("Mở cốp xe của bạn ra xem. Trong đó đang có gì?",("trunk",0)),
 L("Áo mưa thì nên giữ. Còn mớ đồ để quên từ tháng trước thì sao?",("trunk",1)),
 L("Xe chở càng nặng, máy càng phải làm việc nhiều, nhất là lúc đề-pa và leo dốc.",("trunk",2)),
 L("Bỏ bớt đồ không cần thiết, và không chở quá số người cho phép.",B("NHẸ XE","đỡ xăng"),0.5),
]),
S("care","THỦ PHẠM 6: QUÊN BẢO DƯỠNG","navy",[
 L("Cuối cùng là chuyện ai cũng hẹn để mai tính: bảo dưỡng.",B("ĐỂ MAI TÍNH?")),
 L("Lọc gió bẩn làm máy thiếu không khí, đốt xăng kém hơn.",("part",0)),
 L("Bu gi yếu khiến đánh lửa không tốt, xe khó nổ và hao xăng.",("part",1)),
 L("Dầu nhớt cũ bôi trơn kém, máy nóng và ì.",("part",2)),
 L("Xích khô, chùng hoặc quá căng cũng làm xe nặng nề hơn.",("part",3)),
 L("Lịch thay cụ thể thì xem sách hướng dẫn của xe, đừng nghe mỗi người một số.",B("XEM SÁCH XE","đúng hẹn của hãng"),0.5),
]),
S("start","BUỔI SÁNG NỔ MÁY","cream",[
 L("Sáng ra, nhiều người nổ máy rồi để đó, đi vào tìm chìa khóa nhà, soi gương, uống nước.",("warn","NỔ MÁY RỒI BỎ ĐÓ?"),0.3),
 L("Một số hướng dẫn gợi ý chỉ cần chờ máy ổn định một chút, khoảng một hai phút là cùng.",B("CHỜ NGẮN","đừng để nổ cả buổi")),
 L("Xe phun xăng đời mới thì chờ đèn báo trên mặt đồng hồ tắt rồi hãy đề.",("gauge",10)),
 L("Sau đó đi nhẹ nhàng đoạn đầu, đừng vừa ra khỏi ngõ đã kéo hết ga.",T(0.35,"ĐOẠN ĐẦU: NHẸ TAY"),0.5),
]),
S("route","ĐI ĐƯỜNG NÀO CHO ĐỠ?","green",[
 L("Còn một cách tiết kiệm mà chẳng cần động vào xe: sắp xếp chuyến đi.",B("SẮP XẾP","chuyến đi")),
 L("Đi chợ, gửi đồ, đổ xăng, gom lại một vòng thay vì chạy ba lần.",("route",0)),
 L("Đường ngắn nhất chưa chắc đỡ xăng nhất, nếu nó kẹt cứng và đầy đèn đỏ.",("route",1)),
 L("Một con đường dài hơn chút mà chạy đều có khi lại dễ chịu cho cả bạn lẫn chiếc xe.",("route",2)),
 L("Và nếu lệch được giờ cao điểm mười lăm phút, bạn đỡ được cả xăng lẫn bực mình.",B("LỆCH GIỜ","đỡ kẹt xe"),0.5),
]),
S("myth","CHUYỆN TRUYỀN MIỆNG","sky",[
 L("Quanh chuyện tiết kiệm xăng có rất nhiều lời truyền miệng.",B("NGHE ĐỒN","đúng hay sai?"),0.3),
 L("Ví dụ: tắt chìa khóa thả dốc, rồi khoe là đi mãi không hết xăng.",("warn","ĐỪNG THỬ KHI XUỐNG DỐC")),
 L("Hoặc bơm lốp thật căng cho xe lướt. Đổi lại là xóc, trơn và kém an toàn.",("warn","BƠM THẬT CĂNG? ĐỪNG")),
 L("Hay chạy rề rề thật chậm ở làn giữa. Chậm quá chưa chắc đỡ xăng, mà còn cản đường người khác.",T(0.1,"CHẬM QUÁ CŨNG KHÔNG HAY")),
 L("Cách tỉnh táo nhất: mẹo nào đánh đổi bằng an toàn thì bỏ qua luôn.",B("AN TOÀN","không đem ra đổi")),
 L("Còn mẹo nào vô hại thì cứ thử, rồi đo trên chính xe của mình.",B("THỬ VÀ ĐO","xe của bạn trả lời"),0.5),
]),
S("measure","ĐO XE BẠN ĐANG TỐN BAO NHIÊU","sky",[
 L("Muốn biết mình có tiết kiệm thật không, đừng đoán. Hãy đo.",B("ĐỪNG ĐOÁN","hãy đo")),
 L("Bước một: đổ đầy bình, ghi lại số trên đồng hồ công tơ mét.",("step",1)),
 L("Bước hai: chạy vài ngày như bình thường.",("step",2)),
 L("Bước ba: đổ đầy lại, xem hết bao nhiêu lít.",("step",3)),
 L("Lấy số cây số chia cho số lít, bạn biết mỗi lít chạy được bao xa.",("formula",)),
 L("Sau đó áp dụng các mẹo vừa rồi vài tuần, đo lại và so sánh.",B("SO SÁNH","trước và sau")),
 L("Số liệu của chính chiếc xe bạn đáng tin hơn mọi lời đồn.",B("XE CỦA BẠN","số liệu của bạn"),0.5),
]),
S("warnsign","KHI NÀO NÊN ĐI KIỂM TRA?","red",[
 L("Nếu đi đứng như cũ mà bỗng dưng hao xăng hẳn lên, đừng bỏ qua.",B("BỖNG HAO XĂNG?")),
 L("Ngửi thấy mùi xăng hoặc thấy vệt ướt dưới xe thì nên mang đi thợ ngay.",("warn","MÙI XĂNG: ĐI THỢ NGAY")),
 L("Máy nổ không đều, khói lạ, hay đề mãi mới lên cũng là dấu hiệu nên kiểm tra.",B("MÁY LẠ","khói lạ, khó nổ")),
 L("Và cẩn thận với các món đồ gắn thêm được quảng cáo tiết kiệm xăng thần kỳ.",("warn","COI CHỪNG ĐỒ THẦN KỲ")),
 L("Nếu không có kiểm chứng rõ ràng, tiền mua nó có khi còn nhiều hơn tiền xăng tiết kiệm được.",B("KIỂM CHỨNG","trước khi mua"),0.5),
]),
S("quiz","BẠN CHỌN GÌ?","green",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Đèn đỏ còn sáu mươi giây. Bạn làm gì?",Q("Đèn đỏ còn 60 giây?"),1.6),
 L("Tắt máy.",Q("Đèn đỏ còn 60 giây?","TẮT MÁY"),0.5),
 L("Phía xa đã thấy đèn đỏ. Giữ ga hay nhả ga?",Q("Thấy đèn đỏ từ xa?"),1.6),
 L("Nhả ga sớm, cho xe trôi theo đà.",Q("Thấy đèn đỏ từ xa?","NHẢ GA SỚM"),0.5),
 L("Muốn biết lốp đủ hơi chưa, đá thử hay đo?",Q("Kiểm tra lốp thế nào?"),1.6),
 L("Đo bằng đồng hồ, theo số hãng khuyến nghị.",Q("Kiểm tra lốp thế nào?","ĐO ÁP SUẤT"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, sáu việc để bớt tốn xăng.",B("6 VIỆC","nên làm")),
 L("Ga đều, không thốc ga. Đúng số, tốc độ ổn định.",V("NHỚ NHÉ",SUM,2)),
 L("Nhìn xa để nhả ga sớm. Chờ lâu thì tắt máy.",V("NHỚ NHÉ",SUM,4)),
 L("Giữ lốp đủ hơi, và bảo dưỡng đúng hẹn.",V("NHỚ NHÉ",SUM,6),0.5),
 L("Bạn dính mấy thủ phạm trong sáu cái? Trả lời thật ở phần bình luận nhé.",("ask","Bạn dính mấy trên 6?")),
 L("Gửi cho người hay than giá xăng. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
