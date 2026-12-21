ROOT=196.0; BPM=112
TOPIC="can-gat-nuoc"
REP={"Mary Anderson":"Me ri An đơ sơn","Alabama":"A la ba ma","New York":"Niu Óc","Birmingham":"Bơ ming hem","Kearns":"Kiếc","Ford":"Pho","Mercury":"Mơ kiu ri","Citroën":"Xi tờ rô en","Xi tờ rô en":"Xi tờ rô en","Bridgwood":"Brít út","Charlotte":"Sa lốt","Folberth":"Phôn bơ","Robert":"Rô bớt","Hagerty":"Hét ghơ ti","Lemelson":"Lê mơ sơn","Flash of Genius":"Phờ lét ốp Gi ni ớt","SM":"ét em"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
TIPS=("Gạt kêu, để vệt nước: nên thay lưỡi","Đừng bật gạt khi kính còn khô","Lau sạch lưỡi gạt và kính định kỳ","Băng, tuyết dày: gỡ bớt trước khi gạt")
LES=("Ý tưởng hay có thể bị từ chối lúc đầu","Vấn đề nhỏ hằng ngày là nơi phát minh nảy ra","Nhiều cải tiến nhỏ nối nhau thành thứ quen thuộc")
SUM=("Mary Anderson nghĩ ra cần gạt sau chuyến xe điện trong tuyết","Bằng sáng chế Mỹ số 743801, cấp năm 1903","Bị từ chối, bằng hết hạn năm 1920","Khoảng 1913, gạt nước cơ khí thành trang bị chuẩn","Sau đó có gạt ngắt quãng, rồi gạt tự động theo mưa")
SCENES=[
S("hook","","navy",[
 L("Bạn bật cần gạt nước mỗi khi trời mưa. Nhưng bạn có biết nó từng bị cho là vô dụng, thậm chí nguy hiểm?",B("CẦN GẠT NƯỚC","TỪNG BỊ CHÊ?"),0.4),
 L("Người nghĩ ra nó là một phụ nữ, và theo tạp chí xe Hagerty, bà chưa kiếm được đồng nào từ phát minh đó.",B("KHÔNG KIẾM ĐƯỢC","ĐỒNG NÀO"),0.4),
 L("Câu chuyện bắt đầu từ một chuyến xe điện trong tuyết.",("snowcar","MỘT CHUYẾN XE ĐIỆN TRONG TUYẾT"),0.4),
 L("Mình là Bíp. Hôm nay mình kể chuyện cần gạt nước, và vài mẹo dùng nó cho đúng.",B("LỊCH SỬ","CẦN GẠT NƯỚC"),0.5),
]),
S("before","TRƯỚC KHI CÓ CẦN GẠT","cream",[
 L("Đầu thế kỷ hai mươi, xe cộ còn rất mới, và kính chắn gió thì chưa có gì giúp lau mưa hay tuyết.",B("XE MỚI TINH","KÍNH CHƯA AI LAU"),0.3),
 L("Gặp tuyết, người lái phải làm sao? Theo các tài liệu, họ mở cửa kính, hoặc dừng xe để lau bằng tay.",("wiper","hand","KÍNH PHỦ TUYẾT, PHẢI LAU TAY"),0.3),
 L("Có người lái chậm lại và nheo mắt nhìn đường.",B("LÁI CHẬM","NHEO MẮT"),0.3),
 L("Nhìn không rõ đường thì rất dễ gặp tai nạn. Đó là một vấn đề có thật.",("warn","KÍNH MỜ LÀ NGUY CƠ"),0.5),
]),
S("anderson","BÀ MARY ANDERSON","sky",[
 L("Bà Mary Anderson sinh năm 1866 ở bang Alabama, sau đó chuyển tới thành phố Birmingham và làm nghề bất động sản.",B("MARY ANDERSON","TỪ ALABAMA, MỸ"),0.3),
 L("Vào mùa đông, khoảng năm 1902 hoặc 1903 tùy nguồn kể, bà đi thăm New York.",("year","1903","Mùa đông, tùy nguồn: 1902 hoặc 1903"),0.3),
 L("Hôm đó tuyết rơi. Bà ngồi trên một chiếc xe điện chạy bằng đường ray, và để ý người lái xe.",("snowcar","XE ĐIỆN TRONG TUYẾT"),0.3),
 L("Người lái phải mở cửa sổ, hoặc dừng lại, để gạt tuyết khỏi kính thì mới thấy đường.",B("LÁI XE PHẢI","MỞ CỬA LAU KÍNH"),0.3),
 L("Hành khách ngồi gần đó cũng bị gió lạnh thổi vào.",B("HÀNH KHÁCH","CŨNG BỊ LẠNH"),0.3),
 L("Bà nghĩ: chắc chắn phải có cách lau kính mà không cần mở cửa.",("warn","PHẢI CÓ CÁCH KHÁC"),0.5),
]),
S("invent","Ý TƯỞNG CỦA BÀ","navy",[
 L("Bà phác ra một thiết bị rất đơn giản: một cánh tay gắn lưỡi cao su, đặt bên ngoài kính chắn gió.",("wiper","sweep","LƯỠI CAO SU QUÉT KÍNH"),0.3),
 L("Người lái kéo một cần gạt bên trong xe, và cánh tay sẽ quét qua kính rồi quay về.",("wiper","lever","KÉO CẦN TRONG XE"),0.3),
 L("Theo các nguồn, cánh tay có lò xo, nên lưỡi cao su luôn ép sát mặt kính.",B("LÒ XO ÉP","SÁT MẶT KÍNH"),0.3),
 L("Trước bà cũng có vài bằng sáng chế tương tự. Nhưng bà thường được nhắc tới là người làm ra chiếc cần gạt nước hoạt động được đầu tiên.",B("THƯỜNG ĐƯỢC NHẮC","LÀ ĐẦU TIÊN"),0.3),
 L("Ngày 10 tháng 11 năm 1903, bà được Mỹ cấp bằng sáng chế số 743801.",("stat","743801","BẰNG SÁNG CHẾ MỸ","Cấp ngày 10/11/1903"),0.5),
]),
S("reject","BỊ TỪ CHỐI","red",[
 L("Nhưng ý tưởng hay chưa chắc được đón nhận ngay.",B("Ý HAY","CHƯA CHẮC ĐƯỢC NHẬN")),
 L("Theo Hagerty, bà đem ý tưởng đi chào các nhà sản xuất, và bị từ chối. Họ cho rằng nó không thực tế.",B("BỊ TỪ CHỐI","VÌ KHÔNG THỰC TẾ"),0.3),
 L("Một lý do được nhắc tới là lo cần gạt chuyển động sẽ làm người lái xao nhãng.",("warn","SỢ LÁI XE XAO NHÃNG"),0.3),
 L("Bằng sáng chế hết hạn năm 1920, và theo Hagerty, bà chưa bao giờ kiếm được tiền từ nó.",("stat","1920","BẰNG SÁNG CHẾ HẾT HẠN"),0.3),
 L("Nghe hơi tiếc. Nhưng câu chuyện chưa dừng ở đây.",B("CHƯA DỪNG","Ở ĐÂY"),0.5),
]),
S("spread","XE HƠI LAN RA","green",[
 L("Chỉ ít năm sau, xe hơi bán ngày càng nhiều, và ai cũng cần nhìn rõ đường khi trời mưa.",("drops","XE NHIỀU HƠN, MƯA VẪN RƠI"),0.3),
 L("Theo bảo tàng Lemelson của Học viện MIT, tới khoảng năm 1913, gạt nước cơ khí đã là trang bị tiêu chuẩn trên xe.",("year","1913","Gạt nước thành trang bị chuẩn"),0.3),
 L("Năm 1917, bà Charlotte Bridgwood được ghi nhận có bằng sáng chế cần gạt nước điện tự động đầu tiên.",B("1917","GẠT NƯỚC ĐIỆN"),0.3),
 L("Năm 1921, anh em nhà Folberth có bằng sáng chế hệ thống gạt chạy bằng chân không, và nó nhanh chóng phổ biến.",B("GẠT NƯỚC","CHẠY BẰNG CHÂN KHÔNG"),0.3),
 L("Loại này còn được dùng tới khoảng năm 1960.",B("DÙNG TỚI","KHOẢNG 1960"),0.3),
 L("Các nguồn không hoàn toàn thống nhất về mốc thời gian, nên mình kể theo cách phổ biến nhất.",("warn","CÁC NGUỒN CHƯA THỐNG NHẤT"),0.5),
]),
S("kearns","GẠT NGẮT QUÃNG","navy",[
 L("Còn một cải tiến bạn dùng hằng ngày: chế độ gạt ngắt quãng.",B("GẠT","NGẮT QUÃNG"),0.3),
 L("Khi mưa phùn, gạt liên tục dễ làm kính khô và kêu. Gạt ngắt quãng nghỉ vài giây giữa mỗi lượt.",("two","GẠT LIÊN TỤC","NGẮT QUÃNG","DỄ KÊU, KHÔ KÍNH","NGHỈ VÀI GIÂY"),0.3),
 L("Theo Wikipedia, ông Robert Kearns phát minh loại này vào những năm 1960, dùng linh kiện điện tử có sẵn.",("year","1963","Robert Kearns · thập niên 1960"),0.3),
 L("Hãng Ford từ chối ông, rồi tung ra loại tương tự trên dòng Mercury từ các mẫu năm 1969.",B("FORD TỪ CHỐI","RỒI TỰ LÀM"),0.3),
 L("Ông kiện và thắng sau nhiều năm. Câu chuyện được dựng thành phim Flash of Genius năm 2008.",B("KIỆN VÀ THẮNG","SAU NHIỀU NĂM"),0.3),
 L("Năm 1970, hãng Citroën giới thiệu loại gạt ngắt quãng nhạy với mưa trên mẫu SM.",B("1970","GẠT NHẠY MƯA"),0.5),
]),
S("how","NGÀY NAY HOẠT ĐỘNG THẾ NÀO","navy",[
 L("Ngày nay, cần gạt nước không còn kéo bằng tay nữa. Bên trong xe có một mô tơ điện nhỏ.",B("MÔ TƠ ĐIỆN","THAY BÀN TAY"),0.3),
 L("Mô tơ này quay tròn, và một hệ thanh nối biến chuyển động quay thành chuyển động qua lại.",B("QUAY TRÒN","THÀNH QUA LẠI"),0.3),
 L("Nhờ vậy, cánh tay gạt quét đều trên kính theo một cung tròn.",("wiper","sweep","QUÉT THEO CUNG TRÒN"),0.3),
 L("Công tắc cho bạn chọn nhanh, chậm hoặc ngắt quãng, và nhiều xe còn có cảm biến mưa tự điều chỉnh.",B("NHANH · CHẬM","NGẮT QUÃNG · TỰ ĐỘNG"),0.3),
 L("Một bộ phận nhỏ, nhưng làm việc rất nhiều mỗi khi trời mưa.",B("NHỎ NHƯNG","LÀM VIỆC NHIỀU"),0.5),
]),
S("tips","DÙNG ĐÚNG CÁCH","green",[
 L("Bốn mẹo nhỏ để cần gạt nước bền và an toàn hơn.",B("4 MẸO","GẠT NƯỚC BỀN")),
 L("Một: gạt kêu hoặc để lại vệt nước thì thường đã tới lúc thay lưỡi gạt cao su.",V("MẸO",TIPS,1,"ok")),
 L("Hai: đừng bật gạt khi kính còn khô. Xịt nước rửa kính trước.",V("MẸO",TIPS,2,"ok")),
 L("Ba: thỉnh thoảng lau sạch lưỡi gạt và kính để bớt bụi bẩn.",V("MẸO",TIPS,3,"ok")),
 L("Bốn: khi có băng hoặc tuyết dày, hãy gỡ bớt cho sạch trước, đừng để mô tơ gạt phải gồng.",V("MẸO",TIPS,4,"ok"),0.4),
 L("Mỗi xe một khác, nên xem sách hướng dẫn của xe mình.",("warn","XEM SÁCH HƯỚNG DẪN XE"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Gỡ chuyện xe cộ ra, câu chuyện này để lại ba bài học.",B("3 BÀI HỌC","TỪ CẦN GẠT NƯỚC")),
 L("Một: ý tưởng hay có thể bị từ chối lúc đầu. Đừng vội bỏ cuộc.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: vấn đề nhỏ hằng ngày chính là nơi phát minh nảy ra.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: nhiều cải tiến nhỏ nối nhau mới thành thứ quen thuộc mà ta đang dùng.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Ai là người được nhắc tới với cần gạt nước hoạt động đầu tiên?",Q("Ai nghĩ ra cần gạt nước đầu tiên?"),1.8),
 L("Bà Mary Anderson.",Q("Ai nghĩ ra cần gạt nước đầu tiên?","MARY ANDERSON"),0.5),
 L("Bà có ý tưởng khi đi trên phương tiện nào?",Q("Ý tưởng đến trên phương tiện nào?"),1.8),
 L("Một chiếc xe điện trong tuyết.",Q("Ý tưởng đến trên phương tiện nào?","XE ĐIỆN TRONG TUYẾT"),0.5),
 L("Gạt ngắt quãng hợp nhất với thời tiết nào?",Q("Gạt ngắt quãng hợp với thời tiết nào?"),1.8),
 L("Mưa phùn, mưa nhỏ.",Q("Gạt ngắt quãng hợp với thời tiết nào?","MƯA PHÙN"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: bà Mary Anderson nghĩ ra cần gạt nước sau chuyến xe điện trong tuyết.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: bằng sáng chế Mỹ số 743801, cấp năm 1903.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: bà bị từ chối, và bằng sáng chế hết hạn năm 1920.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: khoảng năm 1913, gạt nước cơ khí đã thành trang bị tiêu chuẩn.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: sau đó có gạt ngắt quãng, rồi gạt tự động theo mưa.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn đã bao giờ gặp cảnh gạt nước hỏng giữa trời mưa chưa? Kể trong phần bình luận nhé.",("ask","Gạt nước hỏng giữa mưa chưa?")),
 L("Gửi cho người thân mê xe. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
