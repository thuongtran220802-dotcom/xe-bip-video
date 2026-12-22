ROOT=196.0; BPM=112
TOPIC="guong-chieu-hau"
REP={"Jalopnik":"Gia lốp ních","Wikipedia":"Uých ki pi đi a","Marmon Wasp":"Mác môn Quớt","Indianapolis":"In đi a na pô lít","Argus":"Ác gớt","Dorothy Levitt":"Đô rô thi Lê vít","Elmer Berger":"En mơ Bơ gờ","Cop Spotter":"Cóp Sờ pót tờ","Chrysler":"Cờ rai sờ lơ","Mirror Matic":"Mi rơ Ma tích","Chester Weed":"Ches tơ Uýt","Ray Harroun":"Rây Ha run","Harroun":"Ha run","Lincoln":"Lin cơn","The Automobile":"Đi Ô tô mô bin"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
TIPS=("Chỉnh ghế và vô lăng trước, rồi mới chỉnh gương","Gương giữa: thấy trọn kính sau, không phải xoay đầu","Gương bên: chỉ thấy một phần nhỏ thân xe mình","Đổi làn: liếc gương, xi nhan, ngoái đầu nhìn nhanh","Xe máy: chỉnh để thấy làn sau, không chỉ thấy vai")
LES=("Ý tưởng nhỏ bị nghi ngờ lúc đầu có thể thành chuẩn mực","Cách bán và cách dùng quan trọng ngang phát minh","Công cụ nào cũng có giới hạn: biết điểm mù mới an toàn")
SUM=("Năm 1911, Harroun chạy đua một mình với tấm gương","Gương chiếu hậu đã có từ trước đó, từ khoảng năm 1906","Năm 1921, Cop Spotter đưa gương đến nhiều tài xế","Gương ngày đêm xuất hiện từ thập niên 1930","Đuôi xe có thể che 3–5 m mặt đường: luôn ngoái đầu")
SCENES=[
S("hook","","navy",[
 L("Bạn nhìn vào gương chiếu hậu mỗi ngày. Nhưng bạn có biết món đồ nhỏ này từng gây tranh cãi trong cuộc đua xe nổi tiếng nhất nước Mỹ?",B("GƯƠNG CHIẾU HẬU","GÂY TRANH CÃI?"),0.4),
 L("Năm một chín một một, một tay đua kiêm kỹ sư làm một chuyện chưa ai làm: bỏ người ngồi cạnh, thay bằng một tấm gương.",B("THAY NGƯỜI","BẰNG TẤM GƯƠNG"),0.4),
 L("Và nghe này, nhiều người kể sai nửa câu chuyện. Đoạn sau mình sẽ nói rõ.",("warn","NHIỀU NGƯỜI KỂ SAI"),0.4),
 L("Mình là Bíp. Hôm nay mình kể lịch sử gương chiếu hậu, và cách chỉnh gương cho đúng để bớt điểm mù.",B("GƯƠNG CHIẾU HẬU","LỊCH SỬ + CÁCH CHỈNH"),0.5),
]),
S("race","NGÀY ĐUA NĂM 1911","navy",[
 L("Ngày ba mươi tháng năm năm một chín một một, cuộc đua Indianapolis năm trăm dặm đầu tiên diễn ra.",("year","1911","Cuộc đua Indianapolis 500 đầu tiên"),0.3),
 L("Hồi đó, mỗi xe đua phải có một thợ máy ngồi cạnh, để theo dõi xe và nhìn giúp phía sau.",B("LUẬT: PHẢI CÓ","THỢ MÁY NGỒI CẠNH"),0.3),
 L("Tay đua Ray Harroun, một kỹ sư, lái chiếc Marmon Wasp màu vàng, số ba mươi hai.",("carshow","MARMON WASP SỐ 32",(255,204,30),True),0.3),
 L("Ông muốn xe nhẹ hơn, nên chạy một mình, và gắn một tấm gương để nhìn xe phía sau.",("mirror",0),0.3),
 L("Theo Jalopnik, ông tin xe đủ bền, và lấy ý tưởng từ chiếc gương trên xe ngựa.",B("CHẠY MỘT MÌNH","VỚI TẤM GƯƠNG"),0.3),
 L("Chuyện này gây tranh cãi, nhưng cuối cùng ban tổ chức vẫn cho phép.",("warn","GÂY TRANH CÃI, NHƯNG ĐƯỢC CHO PHÉP"),0.5),
]),
S("result","KẾT QUẢ","sky",[
 L("Harroun xuất phát ở vị trí thứ hai mươi tám, và phải chạy hai trăm vòng.",("stat","28","VỊ TRÍ XUẤT PHÁT","200 VÒNG ĐUA"),0.3),
 L("Ông dẫn đầu tám mươi tám vòng.",("stat","88","VÒNG DẪN ĐẦU"),0.3),
 L("Tốc độ trung bình khoảng một trăm hai mươi ki lô mét một giờ.",("stat","120","KM/H TỐC ĐỘ TRUNG BÌNH"),0.3),
 L("Và ông về nhất.",B("HA RUN","VỀ NHẤT"),0.3),
 L("Nhưng có một chi tiết thú vị: chính ông kể rằng mặt đường gạch làm gương rung mạnh, gần như vô dụng.",("warn","ĐƯỜNG GẠCH LÀM GƯƠNG RUNG"),0.5),
]),
S("before","KHÔNG PHẢI GƯƠNG ĐẦU TIÊN","green",[
 L("Thật ra, Harroun không phải người phát minh ra gương chiếu hậu.",B("KHÔNG PHẢI","NGƯỜI ĐẦU TIÊN")),
 L("Từ năm một chín không sáu, tạp chí The Automobile đã viết rằng gương nhìn phía sau đang phổ biến trên xe kín.",("year","1906","Gương nhìn sau đã có trên xe"),0.3),
 L("Năm một chín không tám, có loại gương gắn trên táp lô, chỉnh được, tên là Argus.",("year","1908","Gương Argus, chỉnh được"),0.3),
 L("Năm một chín không chín, nữ tay đua Dorothy Levitt khuyên tài xế dùng gương cầm tay để nhìn phía sau.",("year","1909","Dorothy Levitt khuyên dùng gương"),0.3),
 L("Điều Harroun làm được là mang gương lên xe đua. Theo Wikipedia, đó là chiếc gương sớm nhất được biết trên xe đua.",B("GƯƠNG SỚM NHẤT","TRÊN XE ĐUA"),0.5),
]),
S("spot","CHIÊU BÁN HÀNG NĂM 1921","red",[
 L("Vậy gương trở thành món đồ phổ biến thế nào? Nhờ một chiêu bán hàng rất khéo.",B("CHIÊU BÁN","HÀNG KHÉO")),
 L("Năm một chín hai mốt, Elmer Berger bán gương gắn trên kính chắn gió, và đặt cho nó cái tên Cop Spotter, nghĩa là máy phát hiện cảnh sát.",("year","1921","Cop Spotter: máy phát hiện cảnh sát"),0.3),
 L("Theo Jalopnik, đó là một tấm kính ba nhân bảy inch, giá khoảng bốn đô la.",("stat","~4 USD","TẤM GƯƠNG COP SPOTTER"),0.3),
 L("Wikipedia ghi rằng nó được quảng cáo như cách để tránh bị cảnh sát bắt vì chạy quá tốc độ.",B("QUẢNG CÁO:","NÉ CẢNH SÁT"),0.3),
 L("Có điều, Jalopnik cho biết chưa xác minh được bằng sáng chế của Bơ gờ, vì Chester Weed đã được cấp bằng cho một bộ gắn gương từ năm một chín mười bốn.",("warn","NGUỒN TIN CÒN KHÁC NHAU"),0.3),
 L("Dù ai đi đầu, tới năm một chín sáu sáu, theo Jalopnik, gương mới thành trang bị tiêu chuẩn trên xe sản xuất hàng loạt.",("year","1966","Gương thành trang bị tiêu chuẩn"),0.5),
]),
S("night","GƯƠNG CHỐNG CHÓI","navy",[
 L("Rồi một vấn đề mới xuất hiện: đèn xe phía sau chiếu vào mắt khi lái ban đêm.",B("ĐÈN SAU","CHÓI MẮT ĐÊM")),
 L("Giải pháp là gương ngày đêm, kính hình lăng trụ, gạt một cần nhỏ để giảm chói. Loại chỉnh tay này bắt đầu có từ thập niên một chín ba mươi.",B("GƯƠNG NGÀY/ĐÊM","CẦN GẠT NHỎ"),0.3),
 L("Đến đầu thập niên một chín bảy mươi, nó là trang bị tiêu chuẩn trên hầu hết xe con và xe tải.",B("THẬP NIÊN 1970","TRANG BỊ TIÊU CHUẨN"),0.3),
 L("Giai đoạn một chín năm chín tới một chín sáu mốt, Chrysler còn bán gương tự chống chói tên Mirror Matic. Catalog năm một chín sáu mươi ghi giá hai mươi ba đô hai mươi lăm xu.",("stat","$23,25","MIRROR-MATIC (CATALOG 1960)"),0.3),
 L("Nhưng nó chỉ bán bốn năm, và được cho là không bán chạy.",("warn","CHỈ BÁN 4 NĂM"),0.3),
 L("Ngày nay, gương tự chống chói dùng cảm biến ánh sáng và kính điện sắc, phổ biến từ cuối thập niên một chín tám mươi.",B("TỰ CHỐNG CHÓI","CẢM BIẾN + ĐIỆN SẮC"),0.5),
]),
S("blind","ĐIỂM MÙ","red",[
 L("Nhưng gương nào cũng có giới hạn. Đó là điểm mù.",B("GƯƠNG NÀO CŨNG","CÓ ĐIỂM MÙ")),
 L("Theo Wikipedia, đuôi xe hoặc cốp có thể che khuất từ ba đến năm mét mặt đường ngay phía sau xe.",("stat","3–5 M","MẶT ĐƯỜNG SAU XE BỊ CHE"),0.3),
 L("Vì vậy nhiều xe được gắn thêm camera lùi.",B("CAMERA LÙI","VÌ ĐIỂM MÙ"),0.3),
 L("Với xe tải và xe buýt, gương bên cũng để lại vùng khuất lớn phía sau.",("mirror",1),0.3),
 L("Quy tắc đơn giản: chưa thấy xe khác trong gương, đừng nghĩ chỗ đó trống.",("warn","CHƯA THẤY ≠ TRỐNG"),0.5),
]),
S("adjust","CHỈNH GƯƠNG CHO ĐÚNG","green",[
 L("Vậy chỉnh gương thế nào? Năm mẹo kinh nghiệm chung.",B("5 MẸO","CHỈNH GƯƠNG")),
 L("Một: chỉnh ghế và vô lăng trước, rồi mới chỉnh gương.",V("MẸO",TIPS,1,"ok")),
 L("Hai: gương giữa phải thấy trọn kính sau, mà không cần xoay đầu.",V("MẸO",TIPS,2,"ok")),
 L("Ba: gương bên chỉ nên thấy một phần nhỏ thân xe mình, phần còn lại là làn đường bên cạnh.",V("MẸO",TIPS,3,"ok")),
 L("Bốn: trước khi đổi làn, liếc gương, bật xi nhan, và ngoái đầu nhìn nhanh qua vai.",V("MẸO",TIPS,4,"ok")),
 L("Năm: với xe máy, chỉnh gương để thấy làn phía sau, không phải chỉ thấy vai của mình.",V("MẸO",TIPS,5,"ok"),0.4),
 L("Mỗi xe, mỗi người một khác, nên bạn thử và đọc sách hướng dẫn xe của mình.",("warn","ĐỌC SÁCH HƯỚNG DẪN XE"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Gỡ chuyện xe ra, tấm gương nhỏ để lại ba bài học.",B("3 BÀI HỌC","TỪ TẤM GƯƠNG")),
 L("Một: ý tưởng nhỏ bị nghi ngờ lúc đầu có thể thành chuẩn mực sau này.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: cách bán và cách dùng quan trọng ngang với phát minh.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: công cụ nào cũng có giới hạn, biết điểm mù mới an toàn.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Harroun thay người thợ máy ngồi cạnh bằng gì?",Q("Harroun thay thợ máy bằng gì?"),1.8),
 L("Bằng một tấm gương.",Q("Harroun thay thợ máy bằng gì?","MỘT TẤM GƯƠNG"),0.5),
 L("Gương Cop Spotter ra đời năm nào?",Q("Cop Spotter ra đời năm nào?"),1.8),
 L("Năm một chín hai mốt.",Q("Cop Spotter ra đời năm nào?","NĂM 1921"),0.5),
 L("Đuôi xe có thể che khuất mấy mét mặt đường phía sau?",Q("Đuôi xe che mấy mét mặt đường?"),1.8),
 L("Khoảng ba đến năm mét.",Q("Đuôi xe che mấy mét mặt đường?","3–5 MÉT"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: năm một chín một một, Harroun chạy đua một mình với tấm gương.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: gương chiếu hậu đã có từ trước, từ khoảng năm một chín không sáu.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: năm một chín hai mốt, Cop Spotter đưa gương tới nhiều tài xế.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: gương ngày đêm xuất hiện từ thập niên một chín ba mươi.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: đuôi xe che ba đến năm mét mặt đường, nên luôn ngoái đầu.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn chỉnh gương xe mình theo cách nào? Kể trong phần bình luận nhé.",("ask","Bạn chỉnh gương thế nào?")),
 L("Gửi cho người hay đi xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
