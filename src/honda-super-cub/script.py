ROOT=196.0; BPM=108
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
MS=("1961: 1 triệu chiếc","1974: 10 triệu chiếc","1992: 20 triệu chiếc","2005: 50 triệu chiếc","2008: 60 triệu chiếc","10/2017: 100 triệu chiếc")
WHY=("Dễ lái, ai cũng chạy được","Tiện dụng cho việc hằng ngày","Tiết kiệm xăng","Rất bền, ít hỏng","Giá mua vừa túi tiền")
FAM=("Cub F (1952): động cơ gắn xe đạp","Super Cub C100 (1958)","Press Cub","Little Cub","Cross Cub","Hunter Cub")
LES=("Bắt đầu từ người dùng thật","Đơn giản hơn là cầu kỳ","Bền và dễ dùng thắng cả thập kỷ")
SCENES=[
S("hook","","navy",[
 L("Có một chiếc xe máy được làm ra hơn một trăm triệu chiếc. Nhiều hơn bất kỳ mẫu xe nào khác. Bạn đoán xem đó là xe gì?",("count",0),0.4),
 L("Không phải siêu xe, cũng chẳng phải xe đua. Nó là một chiếc xe nhỏ, hiền lành, ai cũng từng thấy.",B("XE GÌ ĐÂY?","hơn 100 triệu chiếc")),
 L("Đó là Honda Super Cub. Và câu chuyện của nó bắt đầu từ một yêu cầu rất giản dị.",("cub",0),0.5),
]),
S("before","TRƯỚC SUPER CUB","cream",[
 L("Trước Super Cub, Honda đã có một bước đệm nhỏ.",B("BƯỚC ĐỆM","trước Super Cub")),
 L("Năm một chín năm hai, hãng ra mẫu Cub F. Đó là một bộ động cơ nhỏ gắn vào chiếc xe đạp.",("year","1952","Cub F: động cơ gắn xe đạp")),
 L("Nghĩa là Honda đã thử bán cho số đông một thứ giúp việc đi lại nhẹ nhàng hơn.",("warn","XE ĐẠP + ĐỘNG CƠ NHỎ")),
 L("Sáu năm sau, họ làm trọn vẹn thành một chiếc xe hoàn chỉnh. Đó là Super Cub.",B("6 NĂM SAU","XE HOÀN CHỈNH"),0.5),
]),
S("birth","NĂM 1958","navy",[
 L("Mình là Bíp. Hôm nay mình kể bạn nghe chuyện chiếc xe máy nổi tiếng nhất thế giới.",B("SUPER CUB","chuyện chưa kể")),
 L("Tháng tám năm một chín năm tám, Honda bắt đầu bán mẫu Super Cub C100 tại Nhật Bản.",("year","1958","Ra mắt Super Cub C100")),
 L("Theo thông tin của chính Honda, máy bốn kỳ, dung tích khoảng năm mươi phân khối, công suất bốn phẩy năm mã lực.",("cub",1)),
 L("Con số nghe rất khiêm tốn. Nhưng nó được thiết kế cho đúng việc mà hàng triệu người cần.",B("NHỎ NHƯNG","đúng nhu cầu"),0.5),
]),
S("brief","HAI YÊU CẦU ĐỀ BÀI","cream",[
 L("Theo bài viết trên Nippon dot com, đề bài của chiếc xe có hai yêu cầu rất cụ thể.",B("2 YÊU CẦU","đề bài thiết kế")),
 L("Một: người giao mì soba phải lái được bằng một tay, tay kia bưng hộp đồ ăn.",("soba",)),
 L("Hai: phụ nữ mặc váy cũng phải lên xuống dễ dàng.",("skirt",)),
 L("Nói cách khác, Super Cub muốn là chiếc xe không đòi hỏi kỹ năng đặc biệt.",B("KHÔNG CẦN","kỹ năng đặc biệt")),
 L("Ai cũng đi được, kể cả lần đầu cầm lái.",B("AI CŨNG ĐI ĐƯỢC","kể cả lần đầu"),0.5),
]),
S("design","BA Ý TƯỞNG THIẾT KẾ","green",[
 L("Để làm được điều đó, xe có ba ý tưởng đáng nhớ.",B("3 Ý TƯỞNG","thiết kế")),
 L("Thứ nhất, khung xe thấp ở giữa. Bạn chỉ cần bước chân qua, không phải nhấc chân lên cao.",("frame",)),
 L("Thứ hai, ly hợp tự động. Người lái không phải bóp tay côn mỗi lần chuyển số.",("clutch",)),
 L("Thứ ba, tấm chắn chân bằng nhựa lớn, giúp che bớt bùn đất và gió cho người ngồi.",("shield",)),
 L("Nghe có vẻ bình thường. Nhưng lúc đó, đây là một cú đổi cách nghĩ về chiếc xe máy.",B("ĐỔI CÁCH NGHĨ","về chiếc xe máy"),0.5),
]),
S("road","BÁNH XE CHO ĐƯỜNG XẤU","sky",[
 L("Còn một chi tiết nhỏ mà rất thông minh: cỡ bánh xe.",("tyre17",0)),
 L("Theo bài báo, bánh Super Cub cỡ mười bảy inch, vì lúc đó ở Nhật chỉ khoảng mười phần trăm đường là được trải nhựa.",("road10",)),
 L("Phần còn lại là đường đất, đường đá, ổ gà. Bánh lớn thì đi qua đỡ xóc hơn.",("tyre17",1)),
 L("Chiếc xe được làm cho thế giới thật, chứ không phải cho đường đua.",B("LÀM CHO ĐƯỜNG THẬT","không phải đường đua"),0.5),
]),
S("price","GIÁ VÀ NGƯỜI MUA","cream",[
 L("Vậy xe giá bao nhiêu? Theo Nippon dot com, giá niêm yết ban đầu là năm mươi lăm nghìn yên.",("price",0)),
 L("Cùng thời điểm, lương khởi điểm trung bình của nhân viên công ty là khoảng tám nghìn năm trăm yên một tháng.",("price",1)),
 L("Chia ra thì giá xe bằng khoảng sáu tháng rưỡi lương khởi điểm. Không rẻ, nhưng với nhiều gia đình, đó là chiếc xe làm ra tiền.",("price",2)),
 L("Vì nó giúp giao hàng, đi chợ, đi làm, chở người nhà. Một món đồ biết kiếm tiền thì đáng bỏ tiền mua.",B("XE KIẾM TIỀN","chứ không chỉ đi chơi"),0.5),
]),
S("hit","BÁN NHƯ TÔM TƯƠI","red",[
 L("Và nó trở thành hiện tượng ngay lập tức.",B("TRỞ THÀNH","hiện tượng")),
 L("Bài báo viết rằng xe bán chạy như bánh nóng. Ông Fujisawa, cộng sự của Honda, dự đoán ba vạn chiếc mỗi tháng.",("bars",0)),
 L("Đến năm thứ ba, sản lượng một năm lên tới khoảng năm trăm sáu mươi nghìn chiếc.",("bars",1)),
 L("Từ một mẫu xe cho người giao mì, Super Cub trở thành xe của cả quốc gia.",B("XE CỦA","cả quốc gia"),0.5),
]),
S("usa","RA NƯỚC NGOÀI","sky",[
 L("Honda đem Super Cub sang thị trường Mỹ, ở đó xe được gọi là Honda năm mươi.",("map",0)),
 L("Theo bài báo, xe được bán ở cả các cửa hàng đồ câu cá và dụng cụ thể thao.",("map",1)),
 L("Năm một chín sáu ba, chiến dịch quảng cáo Nicest People ra đời, nghĩa là những người tử tế nhất.",("year","1963","Chiến dịch Nicest People")),
 L("Thông điệp: đi xe máy là chuyện của những người bình thường, thân thiện.",B("NGƯỜI BÌNH THƯỜNG","cũng đi xe máy"),0.5),
]),
S("count","NHỮNG CỘT MỐC","navy",[
 L("Cứ vài năm, Super Cub lại phá thêm một cột mốc.",B("CỘT MỐC","sản lượng")),
 L("Năm một chín sáu một, một triệu chiếc. Năm một chín bảy bốn, mười triệu chiếc.",V("CỘT MỐC",MS,2)),
 L("Một chín chín hai, hai mươi triệu. Hai nghìn không trăm linh năm, năm mươi triệu.",V("CỘT MỐC",MS,4)),
 L("Hai nghìn không trăm linh tám, sáu mươi triệu chiếc.",V("CỘT MỐC",MS,5)),
 L("Và tháng mười năm hai nghìn không trăm mười bảy, Honda thông báo đã đạt một trăm triệu chiếc.",V("CỘT MỐC",MS,6)),
 L("Theo Honda, đó là kỷ lục thế giới cho một dòng xe máy duy nhất.",("count",1)),
 L("Bài viết trên Nippon dot com năm hai nghìn không trăm hai mươi lăm còn cho biết con số tích lũy đã vượt một trăm mười triệu.",B("TRÊN 110 TRIỆU","và vẫn tăng"),0.5),
]),
S("world","KHẮP THẾ GIỚI","green",[
 L("Honda cho biết năm hai nghìn không trăm mười bảy, xe được sản xuất ở mười sáu nhà máy tại mười lăm quốc gia.",("map",2)),
 L("Và được bán cho khách hàng ở hơn một trăm sáu mươi quốc gia.",("map",3)),
 L("Từ Nhật Bản, chiếc xe nhỏ ấy đi đến rất nhiều nước, rất nhiều gia đình.",B("TỪ NHẬT BẢN","ra cả thế giới")),
 L("Báo VnExpress cũng viết đây là mẫu xe để lại nhiều kỷ niệm nhất với người tiêu dùng Việt Nam.",("warn","KỶ NIỆM VỚI NGƯỜI VIỆT"),0.5),
]),
S("why","VÌ SAO NÓ THÀNH CÔNG?","cream",[
 L("Vậy bí quyết nằm ở đâu? Nippon dot com tóm gọn trong mấy chữ: dễ lái, tiện lợi, tiết kiệm và cực kỳ bền.",B("BÍ QUYẾT?","đơn giản đến bất ngờ")),
 L("Bài báo còn nói chuyện xe hỏng hóc gần như chẳng ai nghe thấy.",V("BÍ QUYẾT",WHY,3,"ok")),
 L("Nó không cố làm mọi thứ. Nó chọn làm tốt những việc hằng ngày.",V("BÍ QUYẾT",WHY,5,"ok")),
 L("Honda còn nhắc đến động cơ bốn kỳ, thời đó là lựa chọn kinh tế và bền hơn so với loại hai kỳ phổ biến.",("cub",2)),
 L("Bài học cho cả người làm sản phẩm lẫn người làm việc: giải đúng vấn đề của số đông, thì sẽ đi rất xa.",B("GIẢI ĐÚNG VẤN ĐỀ","của số đông"),0.5),
]),
S("family","HỌ HÀNG NHÀ CUB","green",[
 L("Super Cub không chỉ có một bản. Nó sinh ra cả một gia đình.",B("GIA ĐÌNH","nhà Cub")),
 L("Bài báo nhắc đến Press Cub, Little Cub, Cross Cub và Hunter Cub.",V("HỌ HÀNG",FAM,6,"ok")),
 L("Mỗi bản thêm một chút khác biệt, nhưng vẫn giữ cái tính cách hiền lành và bền bỉ ban đầu.",("cub",0)),
 L("Một thiết kế tốt thường không bị bỏ đi. Nó được làm mới dần dần.",B("LÀM MỚI","chứ không bỏ đi"),0.5),
]),
S("shape","HÌNH DÁNG CŨNG LÀ THƯƠNG HIỆU","navy",[
 L("Năm hai nghìn không trăm mười bốn, hình dáng của Super Cub được đăng ký nhãn hiệu ba chiều tại Nhật.",("year","2014","Nhãn hiệu 3D tại Nhật")),
 L("Theo Honda, đó là phương tiện đầu tiên ở Nhật có hình dáng được bảo hộ theo kiểu này.",("cub",0)),
 L("Một thiết kế gần sáu mươi năm tuổi, mà vẫn nhận ra ngay từ xa.",B("60 NĂM","vẫn nhận ra ngay"),0.5),
]),
S("lesson","3 BÀI HỌC","navy",[
 L("Gỡ hết chuyện xe cộ ra, câu chuyện này có ba bài học cho bất kỳ ai làm sản phẩm.",B("3 BÀI HỌC","cho mọi người")),
 L("Một: bắt đầu từ người dùng thật. Người giao mì, người mặc váy, người đi đường xấu.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: đơn giản hơn cầu kỳ. Không cần bóp côn, không cần nhấc chân cao.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: dễ dùng và bền sẽ thắng theo thời gian. Người ta nhớ chiếc xe chưa bao giờ làm họ bực mình.",V("BÀI HỌC",LES,3,"ok")),
 L("Lần tới bạn mua một món đồ, thử hỏi: nó có giải đúng chuyện của mình không?",B("GIẢI ĐÚNG","chuyện của bạn"),0.5),
]),
S("future","TƯƠNG LAI","red",[
 L("Còn bây giờ thì sao? Nippon dot com cho biết, tại Nhật, quy định khí thải mới từ tháng mười một năm hai nghìn không trăm hai mươi lăm sẽ không cho sản xuất xe máy dưới năm mươi phân khối.",("year","2025","Quy định khí thải mới ở Nhật")),
 L("Nghĩa là bản năm mươi phân khối sẽ kết thúc sản xuất. Các bản một trăm mười phân khối vẫn tiếp tục.",("warn","BẢN 50CC KẾT THÚC SẢN XUẤT")),
 L("Một chương cũ khép lại, nhưng cái tên Super Cub thì vẫn còn.",B("CÁI TÊN","vẫn còn"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Super Cub bắt đầu bán vào năm nào?",Q("Super Cub bán từ năm nào?"),1.6),
 L("Một chín năm tám, tháng tám.",Q("Super Cub bán từ năm nào?","1958"),0.5),
 L("Vì sao bánh xe cỡ lớn?",Q("Vì sao bánh xe lớn?"),1.6),
 L("Vì lúc đó chỉ khoảng mười phần trăm đường ở Nhật được trải nhựa.",Q("Vì sao bánh xe lớn?","ĐƯỜNG XẤU"),0.5),
 L("Honda đạt mốc một trăm triệu chiếc vào năm nào?",Q("Mốc 100 triệu chiếc?"),1.6),
 L("Tháng mười năm hai nghìn không trăm mười bảy.",Q("Mốc 100 triệu chiếc?","10/2017"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, câu chuyện Super Cub gói trong năm ý.",B("5 Ý","cần nhớ")),
 L("Ra đời năm một chín năm tám, thiết kế cho người giao hàng và phụ nữ mặc váy.",V("NHỚ NHÉ",("Ra đời 1958 từ nhu cầu đời thường","Khung thấp, không cần côn, chắn chân","Bánh lớn cho đường xấu","Hơn 100 triệu chiếc, kỷ lục 2017","Dễ lái, bền, vừa túi tiền"),2)),
 L("Khung thấp, ly hợp tự động, tấm chắn chân và bánh lớn cho đường xấu.",V("NHỚ NHÉ",("Ra đời 1958 từ nhu cầu đời thường","Khung thấp, không cần côn, chắn chân","Bánh lớn cho đường xấu","Hơn 100 triệu chiếc, kỷ lục 2017","Dễ lái, bền, vừa túi tiền"),3)),
 L("Hơn một trăm triệu chiếc được làm ra, vì nó dễ lái, bền, và vừa túi tiền.",V("NHỚ NHÉ",("Ra đời 1958 từ nhu cầu đời thường","Khung thấp, không cần côn, chắn chân","Bánh lớn cho đường xấu","Hơn 100 triệu chiếc, kỷ lục 2017","Dễ lái, bền, vừa túi tiền"),5),0.5),
 L("Bạn hoặc người nhà từng đi một chiếc Cub chưa? Kể trong phần bình luận nhé.",("ask","Nhà bạn có xe Cub không?")),
 L("Gửi cho người mê xe. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
