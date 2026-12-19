ROOT=185.0; BPM=112
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
WHY=("Mỗi người chỉ làm một việc nhỏ","Xe đi tới người, người không đi tới xe","Băng chuyền giữ nhịp cho cả tuyến","Linh kiện được giao đúng chỗ, đúng lúc")
LES=("Chia việc nhỏ, làm đi làm lại cho thật nhanh","Giảm giá nhờ giảm thời gian","Con người cũng cần được trả công xứng đáng")
SUM=("1908: Model T ra mắt, giá 850 đô la","10/1913: khung xe lên dây chuyền chuyển động","12,5 giờ xuống còn 93 phút một khung xe","Giá giảm còn 360 đô la năm 1916","Hơn 15 triệu chiếc đến năm 1927")
SCENES=[
S("hook","","navy",[
 L("Có một nhà máy cứ hai mươi bốn giây lại cho ra một chiếc xe hoàn chỉnh. Bạn đoán xem họ làm bằng cách nào?",B("24 GIÂY","MỘT CHIẾC XE"),0.4),
 L("Không có người máy, cũng chưa có máy tính. Chỉ có một ý tưởng rất đơn giản về việc sắp xếp công việc.",B("CHƯA CÓ","MÁY TÍNH, RÔ BỐT"),0.3,"Không có rô bốt, cũng chưa có máy tính. Chỉ có một ý tưởng rất đơn giản về việc sắp xếp công việc."),
 L("Đó là dây chuyền lắp ráp chuyển động của hãng Ford, dành cho chiếc Model T.",("carshow","FORD MODEL T",None,True),0.5),
]),
S("before","TRƯỚC DÂY CHUYỀN","cream",[
 L("Mình là Bíp. Hôm nay mình kể bạn nghe chiếc xe đã đổi cách cả thế giới làm ra mọi thứ.",B("CHUYỆN CỦA","FORD MODEL T")),
 L("Model T ra mắt tháng mười năm một chín không tám, với giá khởi điểm tám trăm năm mươi đô la.",("year","1908","Model T ra mắt, 850 USD"),0.3),
 L("Lúc đầu, xe được lắp theo kiểu cũ. Chiếc xe đứng yên trên giá, công nhân đi lại mang linh kiện đến.",("line",0)),
 L("Theo trang Cars dot com, công nhân lắp xe trên những giá gỗ, và linh kiện giao trễ dễ gây ùn tắc.",("warn","LINH KIỆN TRỄ = ÙN TẮC"),0.3,"Theo trang Ca dot com, công nhân lắp xe trên những giá gỗ, và linh kiện giao trễ dễ gây ùn tắc."),
 L("Nghĩa là rất nhiều thời gian trôi đi chỉ để đi lại và chờ đợi.",B("THỜI GIAN","TRÔI ĐI VÌ CHỜ"),0.5),
]),
S("magneto","THỬ TRÊN MỘT BỘ PHẬN","navy",[
 L("Ford không đổi tất cả cùng một lúc. Họ thử trên một bộ phận nhỏ trước.",B("THỬ NHỎ","TRƯỚC KHI ĐỔI LỚN")),
 L("Đầu năm một chín một ba, họ lập dây chuyền đầu tiên cho bộ phận đánh lửa gắn ở bánh đà, gọi là magneto.",("year","1913","Dây chuyền đầu tiên: magneto"),0.3,"Đầu năm một chín một ba, họ lập dây chuyền đầu tiên cho bộ phận đánh lửa gắn ở bánh đà, gọi là mác nê tô."),
 L("Công việc được chia thành hai mươi chín công đoạn, mỗi người đứng dọc băng chuyền làm một bước.",("stat","29","công đoạn · mỗi người một bước")),
 L("Theo trang History dot com, thời gian lắp bộ phận này giảm từ khoảng hai mươi phút xuống mười ba phút, rồi còn khoảng năm phút.",("stat","20 → 5","phút / bộ phận"),0.3,"Theo trang Hít tô ri dot com, thời gian lắp bộ phận này giảm từ khoảng hai mươi phút xuống mười ba phút, rồi còn khoảng năm phút."),
 L("Từ hai mươi xuống năm. Không đổi người, không đổi máy, chỉ đổi cách tổ chức.",B("CHỈ ĐỔI","CÁCH TỔ CHỨC"),0.5),
]),
S("chassis","NGÀY BẢY THÁNG MƯỜI","sky",[
 L("Thấy hiệu quả, Ford đem ý tưởng đó sang bộ phận lớn hơn: khung xe.",B("ĐẾN LƯỢT","KHUNG XE")),
 L("Ngày bảy tháng mười năm một chín một ba, khung xe cũng được đưa lên dây chuyền chuyển động.",("year","1913","7/10: khung xe lên dây chuyền"),0.3),
 L("Địa điểm là nhà máy Highland Park của Ford, theo Cars dot com.",("line",1),0.3,"Địa điểm là nhà máy Hai len Pác của Ford, theo Ca dot com."),
 L("Công nhân đứng yên tại chỗ. Khung xe được kéo đi qua từng người, mỗi người lắp một phần.",("line",1)),
 L("Theo trang Cars dot com, có khoảng một trăm bốn mươi công nhân đứng dọc tuyến dài khoảng một trăm năm mươi feet.",("stat","140","công nhân · tuyến ~150 feet"),0.5,"Theo trang Ca dot com, có khoảng một trăm bốn mươi công nhân đứng dọc tuyến dài khoảng một trăm năm mươi phi."),
]),
S("hours","CON SỐ GÂY SỐC","red",[
 L("Và kết quả thì khiến cả ngành phải chú ý.",B("KẾT QUẢ","GÂY SỐC")),
 L("Theo thư viện của bảo tàng The Henry Ford, lắp khung xe theo cách cũ mất mười hai tiếng rưỡi cho một chiếc.",("hours",),0.3,"Theo thư viện của bảo tàng Đờ Hen ri Pho, lắp khung xe theo cách cũ mất mười hai tiếng rưỡi cho một chiếc."),
 L("Khi có dây chuyền chuyển động, con số đó xuống còn chín mươi ba phút.",("stat","93 PHÚT","một khung xe (theo The Henry Ford)"),0.3,"Khi có dây chuyền chuyển động, con số đó xuống còn chín mươi ba phút."),
 L("Chín mươi ba phút so với mười hai tiếng rưỡi. Nhanh hơn khoảng tám lần.",B("NHANH HƠN","KHOẢNG 8 LẦN"),0.3),
 L("Lưu ý nhỏ: các nguồn ghi hơi khác nhau. Có trang ghi chín mươi phút, ở giai đoạn sau đó.",("warn","CÁC NGUỒN GHI HƠI KHÁC NHAU"),0.5),
]),
S("how","VÌ SAO NÓ HIỆU QUẢ?","green",[
 L("Vậy bí quyết nằm ở đâu? Có bốn ý chính.",B("BÍ QUYẾT","gồm 4 ý")),
 L("Một: mỗi người chỉ làm một việc nhỏ, làm đi làm lại, nên rất nhanh quen tay.",V("BÍ QUYẾT",WHY,1,"ok")),
 L("Hai: xe đi tới người, thay vì người chạy tới xe. Hết cảnh đi lại tốn công.",V("BÍ QUYẾT",WHY,2,"ok")),
 L("Ba: băng chuyền giữ nhịp. Theo trang của bảo tàng, hệ thống xích kéo còn điều chỉnh tốc độ làm việc.",V("BÍ QUYẾT",WHY,3,"ok")),
 L("Bốn: linh kiện được giao đúng chỗ, đúng lúc, nên không còn cảnh chờ đợi.",V("BÍ QUYẾT",WHY,4,"ok"),0.5),
]),
S("price","GIÁ XE GIẢM","navy",[
 L("Làm nhanh hơn thì chi phí giảm. Vậy giá xe thay đổi thế nào?",B("GIÁ XE","THAY ĐỔI RA SAO?")),
 L("Theo History dot com, giá khởi điểm là tám trăm năm mươi đô la năm một chín không tám.",("prices",(("1908",850,"RD"),)),0.3,"Theo Hít tô ri dot com, giá khởi điểm là tám trăm năm mươi đô la năm một chín không tám."),
 L("Đến năm một chín một sáu, giá chỉ còn ba trăm sáu mươi đô la.",("prices",(("1908",850,"RD"),("1916",360,"GR"))),0.3),
 L("Sau đó, giá còn xuống dưới ba trăm đô la, theo History dot com.",("prices",(("1908",850,"RD"),("1916",360,"GR"),("SAU ĐÓ",299,"GR"))),0.3,"Sau đó, giá còn xuống dưới ba trăm đô la, theo Hít tô ri dot com."),
 L("Giá giảm nhiều như vậy nghĩa là nhiều gia đình bình thường bắt đầu mua nổi xe.",B("XE","CHO SỐ ĐÔNG"),0.5),
]),
S("wage","NĂM ĐÔ LA MỘT NGÀY","cream",[
 L("Nhưng dây chuyền cũng có mặt trái, và Ford đã gặp rắc rối.",B("MẶT TRÁI","CỦA DÂY CHUYỀN")),
 L("Làm đi làm lại một việc suốt ngày khá mệt và buồn tẻ. Theo The Henry Ford, tỷ lệ nghỉ việc cuối năm một chín một ba lên tới ba trăm tám mươi phần trăm.",("stat","380%","tỷ lệ nghỉ việc cuối năm 1913"),0.3),
 L("Nghĩa là trong một năm, cần thay người nhiều lần so với số chỗ làm.",B("THAY NGƯỜI","LIÊN TỤC"),0.3),
 L("Tháng một năm một chín một bốn, Ford công bố mức lương năm đô la cho một ngày làm tám giờ.",("year","1914","Lương 5 USD / ngày 8 giờ"),0.3),
 L("Trước đó là hai đô la ba mươi bốn xu cho một ngày làm chín giờ, theo The Henry Ford.",("two","TRƯỚC","SAU","2,34 USD / 9 GIỜ","5 USD / 8 GIỜ"),0.3,"Trước đó là hai đô la ba mươi bốn xu cho một ngày làm chín giờ, theo Đờ Hen ri Pho."),
 L("Lương cao hơn, giờ làm ngắn hơn. Đó là cách giữ chân người đứng trên dây chuyền.",B("TRẢ CÔNG","ĐỂ GIỮ NGƯỜI"),0.5),
]),
S("numbers","NHỮNG CON SỐ","navy",[
 L("Còn sản lượng thì sao? Nhìn vài con số nhé.",B("SẢN LƯỢNG","TĂNG VỌT")),
 L("Năm một chín một sáu, Ford làm ra hơn năm trăm tám mươi lăm nghìn chiếc.",("stat","585.000+","xe trong năm 1916 (theo Cars.com)"),0.3,"Năm một chín một sáu, Ford làm ra hơn năm trăm tám mươi lăm nghìn chiếc."),
 L("Lúc cao điểm, cứ hai mươi bốn giây lại có một chiếc xe hoàn thành.",("stat","24 GIÂY","một chiếc xe lúc cao điểm"),0.3),
 L("Từ năm một chín không tám đến một chín hai bảy, Ford làm ra hơn mười lăm triệu chiếc Model T.",("stat","15 TRIỆU+","Model T (1908 – 1927)"),0.3),
 L("Một chiếc xe từng là món đồ xa xỉ, đã thành thứ của rất nhiều nhà.",B("TỪ XA XỈ","THÀNH PHỔ BIẾN"),0.5),
]),
S("line","DÂY CHUYỀN TRÔNG RA SAO","green",[
 L("Để dễ hình dung, mình vẽ lại cảnh trên dây chuyền.",("line",1)),
 L("Mỗi người một vị trí cố định. Xe đi qua, người làm phần của mình, rồi xe đi tiếp.",("line",1)),
 L("Nếu một người chậm, cả tuyến phía sau phải chờ. Nên nhịp của băng chuyền rất quan trọng.",("warn","MỘT NGƯỜI CHẬM, CẢ TUYẾN CHỜ"),0.3),
 L("Trang của bảo tàng trích lời Ford nói rằng băng chuyền làm người nhanh chậm lại, và buộc người chậm phải nhanh lên.",B("BĂNG CHUYỀN","GIỮ NHỊP CHUNG"),0.5,"Trang của bảo tàng trích lời Pho nói rằng băng chuyền làm người nhanh chậm lại, và buộc người chậm phải nhanh lên."),
]),
S("legacy","ẢNH HƯỞNG","sky",[
 L("Ý tưởng này lan ra ngoài ngành xe.",B("LAN RA","NHIỀU NGÀNH")),
 L("Ngày nay rất nhiều nhà máy vẫn chia việc thành các bước nhỏ và chạy theo một dòng chảy liên tục.",("warn","CHIA BƯỚC NHỎ, CHẠY LIÊN TỤC"),0.3),
 L("Điều đáng nhớ là Ford không phát minh ra xe hơi. Ông tìm cách làm ra nó nhanh hơn, rẻ hơn và đều tay hơn.",B("KHÔNG PHẢI","PHÁT MINH XE HƠI"),0.3),
 L("Đôi khi, cách làm quan trọng hơn thứ được làm.",B("CÁCH LÀM","QUAN TRỌNG"),0.5),
]),
S("lesson","3 BÀI HỌC","navy",[
 L("Gỡ chuyện xe cộ ra, câu chuyện này có ba bài học.",B("3 BÀI HỌC","cho mọi người")),
 L("Một: chia việc thành những bước nhỏ, rồi làm cho thật thuần thục.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: muốn giảm giá, hãy nhìn vào thời gian bị lãng phí, chứ đừng chỉ cắt chất lượng.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: hiệu quả đến từ con người, nên trả công xứng đáng là cách giữ họ ở lại.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Model T ra mắt năm nào?",Q("Model T ra mắt năm nào?"),1.6),
 L("Năm một chín không tám.",Q("Model T ra mắt năm nào?","1908"),0.5),
 L("Lắp một khung xe mất bao lâu sau khi có dây chuyền chuyển động?",Q("Một khung xe lắp mất bao lâu?"),1.6),
 L("Chín mươi ba phút, theo The Henry Ford.",Q("Một khung xe lắp mất bao lâu?","93 PHÚT"),0.5,"Chín mươi ba phút, theo Đờ Hen ri Pho."),
 L("Ford trả lương bao nhiêu cho một ngày làm tám giờ năm một chín một bốn?",Q("Lương một ngày năm 1914?"),1.6),
 L("Năm đô la.",Q("Lương một ngày năm 1914?","5 ĐÔ LA"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, câu chuyện Model T gói trong năm ý.",B("5 Ý","cần nhớ")),
 L("Một: Model T ra mắt năm một chín không tám, giá tám trăm năm mươi đô la.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: tháng mười năm một chín một ba, khung xe lên dây chuyền chuyển động.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: thời gian lắp khung xe từ mười hai tiếng rưỡi xuống còn chín mươi ba phút.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: giá giảm còn ba trăm sáu mươi đô la năm một chín một sáu.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: hơn mười lăm triệu chiếc được làm ra đến năm một chín hai bảy.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Nếu là bạn, bạn muốn dây chuyền nào chạy nhanh hơn trong công việc của mình? Kể trong phần bình luận nhé.",("ask","Việc nào bạn muốn làm nhanh hơn?")),
 L("Gửi cho người mê xe và mê lịch sử. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
