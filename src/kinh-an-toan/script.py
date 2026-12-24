ROOT=196.0; BPM=112
TOPIC="kinh-an-toan"
REP={"1902":"một nghìn chín trăm lẻ hai","1903":"một nghìn chín trăm lẻ ba","1905":"một nghìn chín trăm lẻ năm","1909":"một nghìn chín trăm lẻ chín","1911":"một nghìn chín trăm mười một","1912":"một nghìn chín trăm mười hai","1927":"một nghìn chín trăm hai mươi bảy","1930":"một nghìn chín trăm ba mươi","1936":"một nghìn chín trăm ba mươi sáu","Édouard Bénédictus":"Ê đu a Bê nê đích tuýt","Bénédictus":"Bê nê đích tuýt","Triplex":"Tri plếch","PVB":"pê vê bê","John Crewe Wood":"Giôn Cru Út","Wikipedia":"Uy ki pi đi a","Road Traffic Act":"Rốt Tra phích Ách","cellulose nitrate":"xen lu lô ni trát","Matheson":"Mát thi sần","Skirrow":"Xki rô","Swindon":"Xuyn đơn"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
SUM=("Kính chắn gió ô tô là kính nhiều lớp, có lớp nhựa ở giữa","Ý tưởng bắt đầu từ một chiếc bình rơi vỡ năm 1903","Bằng sáng chế Triplex ra đời năm 1909","Lớp nhựa PVB giúp kính không vỡ thành mảnh sắc","Vết nứt nhỏ nên cho thợ xem sớm")
LES=("Nhiều phát minh lớn bắt đầu từ một tai nạn nhỏ","Một lớp mỏng ở giữa có thể cứu cả một tấm kính","Chăm sóc kính chắn gió cũng là chăm sóc an toàn")
SCENES=[
S("hook","","navy",[
 L("Kính chắn gió ô tô bị đá văng vào, nhưng vì sao nó nứt chứ không vỡ tan thành mảnh sắc?",B("KÍNH XE NỨT","CHỨ KHÔNG VỠ TAN?"),0.4),
 L("Câu trả lời bắt đầu từ một chiếc bình thủy tinh bị rơi trong phòng thí nghiệm.",("glass","web","1 CHIẾC BÌNH RƠI"),0.4),
 L("Mình là Bíp. Hôm nay mình kể chuyện kính an toàn, thứ ở ngay trước mặt bạn mỗi khi lái xe.",B("CHUYỆN KÍNH","AN TOÀN Ô TÔ"),0.5),
]),
S("old","KÍNH NGÀY XƯA","navy",[
 L("Ngày xưa, kính thường là một tấm thủy tinh đơn giản. Khi vỡ, nó vỡ thành những mảnh nhọn và sắc.",("glass","shard","KÍNH THƯỜNG VỠ"),0.3),
 L("Với người lái xe, đó là mối nguy lớn, vì mảnh vỡ bay thẳng vào mặt và mắt.",("warn","MẢNH VỠ SẮC NHỌN"),0.3),
 L("Người ta cần một loại kính khác. Một loại kính vỡ mà vẫn giữ nguyên tấm.",B("CẦN KÍNH","VỠ MÀ KHÔNG RỜI"),0.5),
]),
S("flask","CHIẾC BÌNH RƠI","sky",[
 L("Nhân vật của chuyện là ông Édouard Bénédictus, một nhà hóa học người Pháp, sinh năm 1878 và mất năm 1930.",B("ÔNG BÉNÉDICTUS","NHÀ HÓA HỌC PHÁP"),0.3),
 L("Theo Wikipedia, năm 1903 một chiếc bình thủy tinh của ông bị phủ một lớp nhựa xen lu lô ni trát.",("stat","1903","CHIẾC BÌNH PHỦ NHỰA"),0.3),
 L("Khi bình rơi xuống đất, nó nứt vỡ, nhưng các mảnh không bay tung tóe.",("glass","web","NỨT NHƯNG KHÔNG TUNG"),0.3),
 L("Các mảnh vẫn dính vào lớp nhựa khô bên trong. Một sự tình cờ thú vị.",B("MẢNH VẪN DÍNH","VÀO LỚP NHỰA"),0.3),
 L("Nhiều nguồn kể rằng ông không hề định phát minh gì vào hôm đó.",B("KHÔNG ĐỊNH","PHÁT MINH GÌ"),0.5),
]),
S("patent","BẰNG SÁNG CHẾ","navy",[
 L("Nhưng ông chưa làm gì ngay. Theo các nguồn, ông chỉ xin bằng sáng chế vào năm 1909.",("stat","1909","BẰNG SÁNG CHẾ TRIPLEX"),0.3),
 L("Theo Wikipedia, ông làm vậy sau khi nghe về một tai nạn xe, nơi hai người phụ nữ bị thương nặng vì mảnh kính.",B("SAU MỘT","TAI NẠN XE"),0.3),
 L("Kính của ông gồm hai tấm thủy tinh, ở giữa là một lớp xen lu lô.",("glass","layers","KÍNH 3 LỚP"),0.3),
 L("Ông đặt tên là Triplex, nghĩa là ba lớp. Một cái tên rất dễ nhớ.",B("TRIPLEX","= 3 LỚP"),0.3),
 L("Năm 1911, ông lập công ty Triplex ở Pháp. Năm 1912, quy trình được cấp phép cho một công ty ở Anh.",B("1911 – 1912","CÔNG TY TRIPLEX"),0.5),
]),
S("others","KHÔNG CHỈ MỘT NGƯỜI","sky",[
 L("Thực ra ông không phải người đầu tiên nghĩ tới kính nhiều lớp.",("warn","KHÔNG PHẢI NGƯỜI ĐẦU"),0.3),
 L("Năm 1902, một bằng sáng chế của Pháp đã nói về việc phủ kính bằng một lớp xen lu lô.",("stat","1902","BẰNG SÁNG CHẾ PHÁP"),0.3),
 L("Và theo Wikipedia, năm 1905 luật sư người Anh John Crewe Wood cũng xin bằng cho kính chắn gió nhiều lớp.",("stat","1905","LUẬT SƯ ANH XIN BẰNG"),0.3),
 L("Ông dùng một chất dán tên là nhựa thông Ca na đa.",B("CHẤT DÁN","NHỰA THÔNG CANADA"),0.3),
 L("Vậy nên, phát minh lớn thường là câu chuyện của nhiều người nối tiếp nhau.",B("NHIỀU NGƯỜI","NỐI TIẾP NHAU"),0.5),
]),
S("war","TỪ MẶT NẠ ĐẾN Ô TÔ","navy",[
 L("Kính nhiều lớp sớm có chỗ dùng trong thời chiến tranh thế giới thứ nhất.",B("CHIẾN TRANH","THẾ GIỚI THỨ NHẤT"),0.3),
 L("Theo Wikipedia, nó được dùng nhiều trong phần kính mắt của mặt nạ phòng độc.",B("KÍNH MẶT NẠ","PHÒNG ĐỘC"),0.3),
 L("Sau đó, ô tô mới là sân khấu chính. Năm 1930, luật giao thông của nước Anh yêu cầu xe mới phải có kính chắn gió an toàn.",("stat","1930","LUẬT ANH: KÍNH AN TOÀN"),0.3),
 L("Điều thú vị là luật khi ấy chưa nói bắt buộc phải là kính nhiều lớp.",("warn","CHƯA BẮT BUỘC NHIỀU LỚP"),0.5),
]),
S("pvb","LỚP NHỰA PVB","green",[
 L("Lớp xen lu lô ngày đầu có một nhược điểm là bị ngả màu theo thời gian.",B("LỚP ĐẦU TIÊN","BỊ NGẢ MÀU"),0.3),
 L("Năm 1927, hai nhà hóa học người Ca na đa phát minh ra một loại nhựa mới, gọi là pê vê bê.",("stat","1927","NHỰA PVB RA ĐỜI"),0.3),
 L("Đến năm 1936, các công ty Mỹ thấy rằng kính có lớp pê vê bê ở giữa hai tấm kính không bị ngả màu.",("stat","1936","PVB KHÔNG NGẢ MÀU"),0.3),
 L("Và chỉ trong khoảng năm năm, nó thay thế gần như hoàn toàn loại cũ.",B("5 NĂM","THAY LOẠI CŨ"),0.5),
]),
S("today","NGÀY NAY","sky",[
 L("Vậy kính chắn gió ngày nay trông thế nào? Theo Wikipedia, nó gồm hai lớp kính, ở giữa là một lớp nhựa, thường là pê vê bê.",("glass","layers","KÍNH + NHỰA + KÍNH"),0.3),
 L("Cả tấm kính ô tô dày khoảng sáu milimét rưỡi.",B("DÀY KHOẢNG","6,5 MM"),0.3),
 L("Khi bị va mạnh, kính nứt thành hình mạng nhện, nhưng các mảnh vẫn dính vào lớp nhựa.",("glass","web","NỨT HÌNH MẠNG NHỆN"),0.3),
 L("Chính vì vậy, kính không rơi thành những mảnh lớn và sắc vào người trong xe.",B("KHÔNG RƠI","MẢNH SẮC"),0.3),
 L("Một chi tiết vui: dải màu ở mép trên một số kính chắn gió thật ra là màu nằm trong lớp nhựa.",B("DẢI MÀU Ở MÉP","NẰM TRONG LỚP NHỰA"),0.5),
]),
S("tips","MẸO CHĂM KÍNH XE","green",[
 L("Bây giờ là vài mẹo nhỏ để chăm kính chắn gió.",B("MẸO NHỎ","CHĂM KÍNH XE")),
 L("Một: thấy vết nứt hay mẻ nhỏ, hãy cho thợ xem sớm, vì vết nhỏ có thể lan rộng.",("warn","VẾT NHỎ CÓ THỂ LAN"),0.3),
 L("Hai: giữ khoảng cách với xe phía trước, nhất là xe tải chở đá hay cát, để tránh sỏi bắn vào kính.",B("GIỮ KHOẢNG CÁCH","TRÁNH SỎI BẮN"),0.3),
 L("Ba: lau kính sạch cả trong lẫn ngoài, vì kính bẩn làm chói mắt khi lái xe ban đêm.",B("LAU SẠCH","CẢ TRONG LẪN NGOÀI"),0.3),
 L("Bốn: đừng dội nước sôi lên kính đang lạnh hay đang đóng băng, vì thay đổi nhiệt đột ngột dễ làm kính nứt.",("warn","ĐỪNG DỘI NƯỚC SÔI"),0.3),
 L("Năm: nếu kính đã nứt nhiều, đừng cố lái tiếp mà hãy sửa hoặc thay sớm.",B("NỨT NHIỀU?","SỬA HOẶC THAY SỚM"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Chuyện chiếc bình rơi cho ta ba bài học nhỏ.",B("3 BÀI HỌC","TỪ CHIẾC BÌNH")),
 L("Một: nhiều phát minh lớn bắt đầu từ một tai nạn nhỏ.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: một lớp mỏng ở giữa có thể cứu cả một tấm kính.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: chăm sóc kính chắn gió cũng là chăm sóc an toàn.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Kính chắn gió ô tô gồm mấy lớp chính?",Q("Kính chắn gió gồm mấy lớp?"),1.8),
 L("Ba lớp. Hai lớp kính và một lớp nhựa ở giữa.",Q("Kính chắn gió gồm mấy lớp?","2 KÍNH + 1 NHỰA"),0.5),
 L("Ông Bénédictus phát hiện ý tưởng vào năm nào?",Q("Ông Bénédictus phát hiện năm nào?"),1.8),
 L("Năm 1903, từ một chiếc bình rơi.",Q("Ông Bénédictus phát hiện năm nào?","1903, TỪ CHIẾC BÌNH RƠI"),0.5),
 L("Tên Triplex có nghĩa là gì?",Q("Triplex nghĩa là gì?"),1.8),
 L("Là ba lớp.",Q("Triplex nghĩa là gì?","BA LỚP"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: kính chắn gió ô tô là kính nhiều lớp, có lớp nhựa ở giữa.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: ý tưởng bắt đầu từ một chiếc bình rơi vỡ năm 1903.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: bằng sáng chế Triplex ra đời năm 1909.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: lớp nhựa pê vê bê giúp kính không vỡ thành mảnh sắc.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: vết nứt nhỏ nên cho thợ xem sớm.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Kính xe bạn đã bao giờ bị nứt chưa? Kể trong phần bình luận nhé.",("ask","Kính xe bạn từng nứt chưa?")),
 L("Gửi cho người bạn hay lái xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
