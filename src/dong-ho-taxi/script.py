ROOT=196.0; BPM=112
TOPIC="dong-ho-taxi"
REP={"1891":"một nghìn tám trăm chín mươi mốt","1894":"một nghìn tám trăm chín mươi tư","1897":"một nghìn tám trăm chín mươi bảy","1899":"một nghìn tám trăm chín mươi chín","1906":"một nghìn chín trăm lẻ sáu","1907":"một nghìn chín trăm lẻ bảy","1908":"một nghìn chín trăm lẻ tám","1980":"một nghìn chín trăm tám mươi","Friedrich Wilhelm Gustav Bruhn":"Phri đrích Vin hem Gút xtáp Bơ run","Bruhn":"Bơ run","Lübeck":"Luy bếch","Taximeter":"Tắc xi mi tơ","taximeter":"tắc xi mi tơ","Taxameter":"Tắc xa mê tơ","taximètre":"tắc xi mét","Daimler Victoria":"Đem lơ Vích to ri a","Daimler":"Đem lơ","Reinach":"Rây nắc","Le Temps":"Lờ Tăng","Taxi":"Tắc xi","taxi":"tắc xi","Wikipedia":"Uy ki pi đi a","Berlin":"Béc lin","Hamburg":"Ham bớc","London":"Lân đơn","Wayne":"Uên"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
STEPS=()
SUM=("Trước đồng hồ, giá cước hay bị cãi nhau","Đồng hồ tính theo quãng đường và thời gian chờ","Theo Wikipedia, Bruhn phát minh năm 1891","Chữ taxi bắt nguồn từ chữ taxe, nghĩa là giá cước","Ngày nay đồng hồ đã chuyển sang điện tử")
LES=("Công cụ đo đạc công bằng giúp hai bên tin nhau","Phát minh hay thường giải quyết một mối bực mình nhỏ","Hỏi trước và nhìn đồng hồ là cách đi xe không lo")
SCENES=[
S("hook","","navy",[
 L("Bạn lên taxi, và con số trên đồng hồ cứ nhảy đều đều. Bạn có biết ai nghĩ ra thứ đó, và vì sao nó ra đời không?",B("ĐỒNG HỒ TAXI","AI NGHĨ RA?"),0.4),
 L("Trước khi có nó, chuyện trả bao nhiêu tiền hay thành chuyện cãi nhau giữa khách và tài xế.",B("TRẢ BAO NHIÊU?","HAY CÃI NHAU"),0.4),
 L("Và chính chữ taxi cũng bắt nguồn từ một chữ có nghĩa là giá cước.",("warn","TAXI = GIÁ CƯỚC?"),0.4),
 L("Mình là Bíp. Hôm nay mình kể chuyện chiếc đồng hồ nhỏ đã thay đổi nghề lái taxi.",B("CHUYỆN ĐỒNG HỒ","TÍNH TIỀN TAXI"),0.5),
]),
S("before","TRƯỚC KHI CÓ ĐỒNG HỒ","navy",[
 L("Ngày xưa, người ta thuê xe ngựa chở khách trong thành phố, và giá cước thường phải thỏa thuận.",B("XE NGỰA THUÊ","GIÁ THỎA THUẬN"),0.3),
 L("Khách không biết giá bao nhiêu là hợp lý, còn tài xế thì không muốn bị thiệt.",B("KHÁCH: KHÔNG BIẾT","TÀI XẾ: SỢ THIỆT"),0.3),
 L("Theo một bài viết về lịch sử chữ taxi, hành khách không thích cãi vã với những tài xế hay làm dữ về giá.",("warn","CÃI VÃ VỀ GIÁ CƯỚC"),0.3),
 L("Hai bên đều cần một người trọng tài công bằng, không thiên vị ai.",B("CẦN TRỌNG TÀI","CÔNG BẰNG"),0.3),
 L("Người trọng tài ấy hóa ra là một chiếc máy nhỏ.",B("TRỌNG TÀI","LÀ MỘT CHIẾC MÁY"),0.5),
]),
S("inventor","AI PHÁT MINH?","sky",[
 L("Theo Wikipedia, đồng hồ tính tiền taxi hiện đại do một người Đức phát minh, ông Friedrich Wilhelm Gustav Bruhn.",B("ÔNG BRUHN","NGƯỜI ĐỨC"),0.3),
 L("Năm phát minh được ghi là năm 1891.",("stat","1891","ĐỒNG HỒ TAXI HIỆN ĐẠI"),0.3),
 L("Ông sinh năm 1853 ở thành phố Lübeck, và mất năm 1927 ở Berlin.",B("LÜBECK → BERLIN","1853 – 1927"),0.3),
 L("Ông làm việc cho một công ty ở Hamburg, và sau này trở thành người lãnh đạo công ty ấy.",B("CÔNG TY","Ở HAMBURG"),0.3),
 L("Nhưng ngày tháng của những phát minh thời đó không phải lúc nào cũng khớp nhau giữa các nguồn.",("warn","CÁC NGUỒN CHƯA HOÀN TOÀN KHỚP"),0.5),
]),
S("london","SANG LONDON","navy",[
 L("Một bài viết khác kể rằng đầu tháng bảy năm 1894, hai doanh nhân ở Hamburg mang máy tới London để giới thiệu.",("stat","1894","GIỚI THIỆU Ở LONDON"),0.3),
 L("Họ nói máy đã được dùng ở Hamburg, Berlin và vài thành phố khác của Đức.",B("ĐỨC","ĐÃ DÙNG TRƯỚC"),0.3),
 L("London thì chậm hơn một chút. Theo cùng bài viết, xe có đồng hồ ở London chạy đều đặn từ tháng ba năm 1899.",("stat","1899","LONDON: XE CÓ ĐỒNG HỒ CHẠY ĐỀU"),0.3),
 L("Cũng theo bài viết, nhiều thành phố khác như Liverpool và Manchester, thậm chí New York, đã đi trước London.",B("NHIỀU THÀNH PHỐ","ĐI TRƯỚC LONDON"),0.5),
]),
S("how","NÓ HOẠT ĐỘNG RA SAO?","green",[
 L("Vậy đồng hồ tính tiền hoạt động thế nào? Theo Wikipedia, nó tính cước dựa trên quãng đường đi và thời gian chờ.",B("TÍNH CƯỚC DỰA TRÊN","QUÃNG ĐƯỜNG + THỜI GIAN CHỜ"),0.3),
 L("Quãng đường được lấy từ các xung tín hiệu phát ra từ xe, trong đó mỗi ki lô mét ứng với một số xung nhất định.",B("XUNG TỪ XE","= QUÃNG ĐƯỜNG"),0.3),
 L("Khi xe kẹt đường hay dừng chờ đèn đỏ, đồng hồ vẫn tính theo thời gian chờ.",B("KẸT XE","VẪN TÍNH THỜI GIAN"),0.3),
 L("Chu trình của nó có ba trạng thái. Trống, nghĩa là xe đang chờ khách.",B("1. TRỐNG","XE ĐANG CHỜ KHÁCH"),0.3),
 L("Có khách, nghĩa là xe đang chở và đồng hồ đang chạy.",B("2. CÓ KHÁCH","ĐỒNG HỒ ĐANG CHẠY"),0.3),
 L("Và cuối cùng là chờ thanh toán, khi chuyến đi kết thúc.",B("3. THANH TOÁN","KẾT THÚC CHUYẾN"),0.3),
 L("Đồng hồ đời đầu là máy cơ, và theo Wikipedia, được gắn bên ngoài xe, phía trên bánh trước bên tài xế.",("warn","ĐỜI ĐẦU: GẮN BÊN NGOÀI XE"),0.3),
 L("Đồng hồ điện tử mới xuất hiện từ những năm 1980.",("stat","1980S","ĐỒNG HỒ ĐIỆN TỬ XUẤT HIỆN"),0.5),
]),
S("word","TỪ ĐÂU RA CHỮ TAXI?","red",[
 L("Còn chữ taxi từ đâu ra? Theo một bài viết về nguồn gốc từ ngữ, tiếng Đức gọi máy này là Taxameter, lấy từ chữ Taxe, nghĩa là mức phí.",B("TAXAMETER","TỪ CHỮ TAXE = PHÍ"),0.3),
 L("Tiếng Pháp gọi là taximètre, cũng từ chữ taxe, nghĩa là biểu giá.",B("TAXIMÈTRE","BIỂU GIÁ"),0.3),
 L("Năm 1898, một tờ báo ở London đã dùng dạng viết tiếng Anh là taximeter.",("stat","1898","CHỮ TAXIMETER XUẤT HIỆN"),0.3),
 L("Cuối năm 1907, chữ taxicab được ghi nhận ở New York.",B("12 / 1907","TAXICAB: NEW YORK"),0.3),
 L("Và tới tháng hai năm 1908, một tờ báo London viết rằng chữ taxi đã trở thành tên gọi của xe chạy động cơ.",("stat","1908","\"TAXI\" LÀ TÊN XE ĐỘNG CƠ"),0.3),
 L("Nghĩa là cái tên taxi thật ra là tên của chiếc đồng hồ, về sau mới thành tên của cả chiếc xe.",B("TAXI","TÊN ĐỒNG HỒ → TÊN XE"),0.5),
]),
S("daimler","XE ĐỘNG CƠ ĐẦU TIÊN","sky",[
 L("Chiếc taxi có đồng hồ chạy xăng đầu tiên được ghi nhận là xe Daimler Victoria, do Gottlieb Daimler chế tạo năm 1897.",("stat","1897","DAIMLER VICTORIA"),0.3),
 L("Theo bài viết trên, khi xe chạy động cơ xuất hiện nhiều hơn vào đầu thế kỷ hai mươi, xe nào cũng gắn đồng hồ ngay từ đầu.",B("XE ĐỘNG CƠ","GẮN ĐỒNG HỒ NGAY"),0.3),
 L("Nghĩa là đồng hồ tính tiền đã đi cùng chiếc taxi từ những ngày đầu.",B("ĐỒNG HỒ","ĐI CÙNG TAXI"),0.5),
]),
S("react","AI ỦNG HỘ, AI LO?","navy",[
 L("Thú vị là không phải ai cũng hoan nghênh đồng hồ. Công đoàn tài xế ở London từng nghi ngại.",B("TÀI XẾ LONDON","NGHI NGẠI"),0.3),
 L("Họ lo việc ghi chính xác doanh thu sẽ ảnh hưởng tới kế sinh nhai của mình.",("warn","LO ẢNH HƯỞNG THU NHẬP"),0.3),
 L("Nhưng theo bài viết, về sau quan hệ giữa tài xế và khách tốt hơn, và thu nhập của tài xế cũng tăng.",B("QUAN HỆ TỐT HƠN","THU NHẬP TĂNG"),0.3),
 L("Một thứ công bằng với cả hai bên cuối cùng lại có lợi cho cả hai bên.",B("CÔNG BẰNG","LỢI CẢ HAI BÊN"),0.5),
]),
S("tips","MẸO ĐI TAXI","green",[
 L("Bây giờ là vài mẹo nhỏ để đi taxi cho yên tâm.",B("MẸO NHỎ","KHI ĐI TAXI")),
 L("Một: khi lên xe, hãy nhìn xem đồng hồ đã bật chưa, và đang ở trạng thái nào.",B("NHÌN ĐỒNG HỒ","KHI LÊN XE"),0.3),
 L("Hai: nói rõ điểm đến, và nếu cần, mở bản đồ để xem đường đi.",B("NÓI RÕ","ĐIỂM ĐẾN"),0.3),
 L("Ba: nhớ rằng kẹt xe cũng làm số tiền tăng, vì đồng hồ tính cả thời gian chờ.",("warn","KẸT XE: TIỀN VẪN TĂNG"),0.3),
 L("Bốn: xuống xe, hãy kiểm tra đồ đạc và hỏi hóa đơn nếu bạn cần.",B("KIỂM TRA ĐỒ","HỎI HÓA ĐƠN"),0.3),
 L("Năm: nếu thấy điều gì không rõ, hãy hỏi lại ngay trước khi trả tiền.",B("KHÔNG RÕ?","HỎI NGAY"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Chuyện chiếc đồng hồ cho ta ba bài học nhỏ.",B("3 BÀI HỌC","TỪ CHIẾC ĐỒNG HỒ")),
 L("Một: công cụ đo đạc công bằng giúp hai bên tin nhau.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: phát minh hay thường giải quyết một mối bực mình nhỏ.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: hỏi trước và nhìn đồng hồ là cách đi xe không lo.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Theo Wikipedia, ai phát minh đồng hồ taxi hiện đại?",Q("Ai phát minh đồng hồ taxi hiện đại?"),1.8),
 L("Ông Friedrich Wilhelm Gustav Bruhn, người Đức, năm 1891.",Q("Ai phát minh đồng hồ taxi hiện đại?","ÔNG BRUHN, NĂM 1891"),0.5),
 L("Đồng hồ tính cước dựa trên những gì?",Q("Đồng hồ tính cước dựa trên gì?"),1.8),
 L("Quãng đường đi và thời gian chờ.",Q("Đồng hồ tính cước dựa trên gì?","QUÃNG ĐƯỜNG + THỜI GIAN CHỜ"),0.5),
 L("Chữ taxe trong tiếng Đức và tiếng Pháp có nghĩa là gì?",Q("Chữ taxe nghĩa là gì?"),1.8),
 L("Là mức phí, hay biểu giá.",Q("Chữ taxe nghĩa là gì?","MỨC PHÍ / BIỂU GIÁ"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: trước khi có đồng hồ, giá cước hay bị cãi nhau.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: đồng hồ tính theo quãng đường và thời gian chờ.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: theo Wikipedia, ông Bruhn phát minh năm 1891.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: chữ taxi bắt nguồn từ chữ taxe, nghĩa là giá cước.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: ngày nay đồng hồ đã chuyển sang điện tử.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Bạn có nhớ lần đi taxi gần nhất của mình không? Kể trong phần bình luận nhé.",("ask","Lần đi taxi gần nhất của bạn?")),
 L("Gửi cho người bạn hay đi taxi cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
