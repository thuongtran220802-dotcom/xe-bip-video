ROOT=207.0; BPM=108
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def R(side,lab): return ("road",side,lab)
T1="VIỆT NAM VÀ HÀNG XÓM"; T2="SANG NƯỚC ĐI BÊN TRÁI"
I1=("Nhìn bên phải trước khi sang đường","Lên xe cửa bên trái, coi chừng nhầm","Rẽ ở ngã tư và vòng xuyến ngược chiều ta","Chưa quen thì đừng vội tự lái")
SUM=("Ngày xưa: tay phải rảnh để tự vệ","Xe ngựa và cách mạng Pháp kéo sang phải","Đế quốc Anh mang bên trái đi xa","Thụy Điển đổi sang phải năm 1967","Sa-moa đổi sang trái năm 2009")
def V(t,items,n): return ("list",t,items,n)
SCENES=[
S("hook","","red",[
 L("Vì sao ở Việt Nam ta đi bên phải, mà bay sang Thái Lan, xe lại chạy bên trái?",("two",),0.4),
 L("Thế giới không thống nhất nổi chuyện này. Và lý do thì bắt đầu từ rất lâu trước khi có ô tô.",B("TRÁI hay PHẢI?","chuyện có từ thời cưỡi ngựa")),
 L("Có nước còn đổi bên chỉ sau một đêm. Xem đến cuối nhé.",B("ĐỔI BÊN","chỉ sau một đêm"),0.5),
]),
S("stat","THẾ GIỚI ĐI BÊN NÀO?","navy",[
 L("Mình là Bíp. Trước hết, hãy xem thế giới đang chia phe thế nào.",("globe",),0.3),
 L("Khoảng sáu mươi lăm đến bảy mươi phần trăm dân số thế giới đi bên phải.",("pie",),0.3),
 L("Phần còn lại đi bên trái, trong đó có Anh, Nhật Bản, Ấn Độ và Úc.",("names",("ANH","NHẬT BẢN","ẤN ĐỘ","ÚC"))),
 L("Ngay gần ta, Thái Lan và Ma-lai-xi-a cũng chạy bên trái.",("names",("THÁI LAN","MA-LAI-XI-A"))),
 L("Vậy ai là người chọn? Không có một người nào quyết cho cả thế giới đâu.",B("AI CHỌN?"),0.4),
]),
S("old","THỜI CƯỠI NGỰA","green",[
 L("Câu chuyện hay được kể nhất bắt đầu với người cưỡi ngựa mang kiếm.",("horse",0)),
 L("Đa số con người thuận tay phải. Đi sát bên trái đường thì tay phải quay ra giữa đường.",("horse",1)),
 L("Gặp người lạ đi ngược lại, tay cầm kiếm sẵn sàng ở đúng phía cần thiết.",("horse",2)),
 L("Thanh kiếm đeo bên hông trái cũng ít va vào người đi ngược chiều.",("horse",3)),
 L("Ở Nhật Bản cũng có cách giải thích tương tự, gắn với các võ sĩ xa-mu-rai đeo kiếm.",("samurai",)),
 L("Nhưng nhớ nhé, đây là cách giải thích phổ biến của giới sử học, không phải luật được ghi lại rõ ràng.",B("GIẢ THUYẾT","phổ biến, khó kiểm chứng"),0.5),
]),
S("wagon","XE NGỰA KÉO XUẤT HIỆN","cream",[
 L("Rồi đến thời của những cỗ xe chở hàng nặng, kéo bằng nhiều con ngựa.",("wagon",0)),
 L("Theo một cách giải thích, ở Mỹ cuối thế kỷ mười tám, người đánh xe thường ngồi trên con ngựa phía sau bên trái.",("wagon",1)),
 L("Ngồi đó thì tay phải rảnh để điều khiển cả đàn ngựa.",("wagon",2)),
 L("Muốn nhìn rõ xe ngược chiều, họ cho xe của mình đi về bên phải.",("wagon",3)),
 L("Còn ở Anh, người đánh xe thường ngồi trên xe, lệch về bên phải, nên vẫn giữ lối đi bên trái.",("wagon",4),0.5),
]),
S("mount","THÊM MỘT CHI TIẾT","green",[
 L("Còn một chi tiết nhỏ nữa: người cưỡi ngựa thường lên ngựa từ phía bên trái.",("horse",3),0.3),
 L("Kiếm đeo hông trái, nên bước lên từ bên trái thì đỡ vướng hơn nhiều.",("horse",3)),
 L("Cũng theo cách lý giải này, lên ngựa sát lề thì an toàn hơn là đứng giữa đường.",B("LÊN NGỰA","từ bên trái")),
 L("Nghe rất hợp lý. Nhưng thời đó mỗi vùng một kiểu, chưa hề có chuẩn chung.",B("MỖI NƠI","một kiểu"),0.3),
 L("Phải đến khi xe cộ đông lên, các nước mới lần lượt viết thành luật.",B("THÀNH LUẬT","khi đường đông xe"),0.5),
]),
S("france","CÁCH MẠNG PHÁP","red",[
 L("Sang đến Pháp, chuyện đi đường còn dính cả đến giai cấp.",("france",0)),
 L("Người ta kể rằng giới quý tộc đi xe bên trái, ép dân thường dạt sang bên phải.",("france",1)),
 L("Sau cách mạng năm một nghìn bảy trăm tám mươi chín, quý tộc muốn bớt bị chú ý, nên cũng đi theo dân.",("france",2),0.3),
 L("Năm một nghìn bảy trăm chín mươi tư, đi bên phải trở thành quy định ở Pháp.",B("1794","đi bên phải thành quy định")),
 L("Sau đó, quân đội của Na-pô-lê-ông góp phần mang thói quen này đi khắp nhiều vùng ở châu Âu.",("france",3),0.5),
]),
S("empire","PHE BÊN TRÁI","sky",[
 L("Người Anh thì vẫn giữ bên trái.",R("left","ANH: BÊN TRÁI")),
 L("Và đế quốc Anh đem thói quen đó đến nhiều vùng đất xa xôi.",("names",("ẤN ĐỘ","ÚC","NIU DI-LÂN","NAM PHI"))),
 L("Vì thế đến nay, nhiều nước từng chịu ảnh hưởng của Anh vẫn chạy bên trái.",B("DẤU ẤN","của lịch sử")),
 L("Nhật Bản thì không phải thuộc địa Anh. Họ có truyền thống riêng, rồi được củng cố khi học công nghệ Anh.",("samurai",),0.5),
]),
S("sweden","THỤY ĐIỂN ĐỔI BÊN","navy",[
 L("Giờ đến chuyện ly kỳ nhất: Thụy Điển.",B("THỤY ĐIỂN","đi bên trái... cho đến 1967")),
 L("Trước đây họ đi bên trái, trong khi các nước láng giềng đều đi bên phải.",R("left","TRƯỚC 1967")),
 L("Phần lớn ô tô của họ lại có tay lái bên trái, nên vượt xe rất khó quan sát, dễ đâm đối đầu.",("wheel","left")),
 L("Năm một nghìn chín trăm năm mươi lăm, trưng cầu dân ý, tám mươi ba phần trăm muốn giữ nguyên bên trái.",B("83%","muốn giữ nguyên")),
 L("Nhưng đến năm một nghìn chín trăm sáu mươi ba, quốc hội vẫn quyết định đổi.",B("1963","quốc hội quyết định đổi")),
 L("Ngày được chọn là mùng ba tháng chín năm một nghìn chín trăm sáu mươi bảy, gọi là Dagen H, nghĩa là ngày H.",("date","3","THÁNG 9","1967: DAGEN H"),0.3,"Ngày được chọn là mùng ba tháng chín năm một nghìn chín trăm sáu mươi bảy, gọi là ngày Hát."),
 L("Gần năm giờ sáng, mọi xe phải dừng lại, chuyển từ từ sang bên kia đường, rồi dừng tiếp.",("switch",)),
 L("Đúng năm giờ, cả nước lăn bánh ở bên phải.",R("right","05:00 ĐI BÊN PHẢI")),
 L("Để chuẩn bị, người ta đã thay hoặc dỡ khoảng ba trăm năm mươi nghìn biển báo.",B("350.000","biển báo được thay hoặc dỡ")),
 L("Ngày hôm đó chỉ có các vụ va chạm nhỏ, vì ai cũng đi cực kỳ cẩn thận.",B("CẨN THẬN","là chìa khóa")),
 L("Nhưng vài năm sau, tỷ lệ tai nạn quay về gần như cũ. Quen đường rồi là người ta lại chủ quan.",B("QUEN RỒI","lại chủ quan"),0.5),
]),
S("after","ĐỔI BÊN TỐN CÔNG THẾ NÀO?","cream",[
 L("Đổi bên đâu chỉ là quay vô lăng. Xe buýt lúc đó mở cửa về phía lề bên trái.",("bus2",0)),
 L("Đổi sang phải thì cửa lại quay ra giữa đường, khách xuống xe rất nguy hiểm.",("bus2",1)),
 L("Vì vậy, họ mua hơn một nghìn xe buýt mới và sửa cửa cho khoảng tám nghìn xe cũ.",("bus2",2)),
 L("Nhiều tuyến xe điện được thay bằng xe buýt luôn trong dịp này.",B("XE ĐIỆN","nhiều tuyến được thay")),
 L("Đèn pha ô tô cũng phải đổi, để không chiếu chói vào xe ngược chiều.",("lamp",)),
 L("Thú vị là đường sắt và tàu điện ngầm Xtốc-khôm thì vẫn chạy bên trái.",B("TÀU VẪN TRÁI","đường sắt không đổi"),0.3),
 L("Một năm sau, đến lượt Ai-xơ-len cũng chuyển sang đi bên phải.",("names",("AI-XƠ-LEN: 1968",)),0.5),
]),
S("samoa","SA-MOA: ĐỔI NGƯỢC LẠI","green",[
 L("Nếu Thụy Điển đổi từ trái sang phải, thì có nước làm ngược lại.",("island",0)),
 L("Tháng chín năm hai nghìn không trăm linh chín, đảo quốc Sa-moa chuyển từ bên phải sang bên trái.",("island",1)),
 L("Lý do rất thực tế: Úc và Niu Di-lân gần đó đi bên trái, có nhiều xe cũ giá rẻ.",("island",2)),
 L("Đổi bên để dân dễ mua xe hơn. Đường sá đôi khi cũng phải nghe theo túi tiền.",B("XE RẺ HƠN","lý do đổi bên"),0.5),
]),
S("wheelsc","TAY LÁI NẰM Ở ĐÂU?","cream",[
 L("Bạn có để ý không, tay lái cũng đổi chỗ theo.",("wheel","left")),
 L("Nước đi bên phải thì người lái thường ngồi bên trái, như ở Việt Nam.",("wheel","left")),
 L("Nước đi bên trái thì người lái ngồi bên phải.",("wheel","right")),
 L("Mục đích là để người lái ngồi gần giữa đường, nhìn xe ngược chiều rõ hơn.",B("GẦN GIỮA ĐƯỜNG","nhìn rõ hơn khi vượt"),0.5),
]),
S("vn",T1,"sky",[
 L("Còn ở Việt Nam, ta đi bên phải theo chiều đi của mình. Đó là quy tắc cơ bản nhất.",R("right","VIỆT NAM: BÊN PHẢI")),
 L("Lào, Cam-pu-chia và Trung Quốc cũng đi bên phải.",("names",("LÀO","CAM-PU-CHIA","TRUNG QUỐC"))),
 L("Nhưng chỉ cần bay sang Băng Cốc, mọi thói quen nhìn đường của bạn sẽ bị đảo ngược.",("two",),0.5),
]),
S("vnrule","ĐI BÊN PHẢI CHO ĐÚNG","green",[
 L("Đi bên phải nghe thì dễ, nhưng ra đường vẫn có nhiều người quên.",R("right","ĐI BÊN PHẢI"),0.3),
 L("Đi chậm thì nép về làn phía bên phải, chừa lối cho xe nhanh hơn.",R("right","ĐI CHẬM: NÉP PHẢI")),
 L("Muốn vượt thì vượt về bên trái, khi phía trước đủ trống, và bật xi nhan trước.",R("right","VƯỢT: BÊN TRÁI")),
 L("Đi ngược chiều dù chỉ vài chục mét cũng là đặt mình và người khác vào nguy hiểm.",B("NGƯỢC CHIỀU","đừng, dù chỉ một đoạn")),
 L("Người đối diện đang tin rằng làn đó trống. Cả giao thông chạy được là nhờ niềm tin ấy.",B("NIỀM TIN","trên mỗi làn đường"),0.5),
]),
S("travel",T2,"navy",[
 L("Đi du lịch đến những nước này, có bốn điều nên nhớ.",B("4 ĐIỀU","khi đi du lịch")),
 L("Một, sang đường thì xe gần bạn nhất đến từ bên phải. Hãy nhìn phải trước, rồi nhìn cả hai bên.",V(T2,I1,1)),
 L("Hai, gọi xe thì cửa phía trước bên trái mới là ghế khách. Đừng mở nhầm ghế tài xế.",V(T2,I1,2)),
 L("Ba, chiều đi ở vòng xuyến và ngã tư ngược với ở nhà.",V(T2,I1,3)),
 L("Bốn, nếu chưa quen thì đừng vội thuê xe tự lái. Và luôn tìm hiểu quy định giấy phép trước khi đi.",V(T2,I1,4),0.5),
]),
S("quiz","ĐỐ NHANH","red",[
 L("Đố nhanh ba câu, xem bạn nhớ được bao nhiêu.",B("ĐỐ NHANH","3 câu"),0.3),
 L("Câu một: Thái Lan chạy bên nào?",("quiz","Thái Lan chạy bên nào?",None),1.6),
 L("Bên trái.",("quiz","Thái Lan chạy bên nào?","BÊN TRÁI"),0.5),
 L("Câu hai: nước nào đổi từ trái sang phải năm một nghìn chín trăm sáu mươi bảy?",("quiz","Nước nào đổi sang phải năm 1967?",None),1.6),
 L("Thụy Điển.",("quiz","Nước nào đổi sang phải năm 1967?","THỤY ĐIỂN"),0.5),
 L("Câu ba: Sa-moa đổi sang trái chủ yếu vì điều gì?",("quiz","Sa-moa đổi sang trái vì sao?",None),1.6),
 L("Để mua xe cũ giá rẻ từ các nước láng giềng.",("quiz","Sa-moa đổi sang trái vì sao?","XE CŨ GIÁ RẺ"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, trái hay phải không phải do bên nào đúng hơn.",B("TÓM LẠI")),
 L("Ngày xưa, có thể người ta đi bên trái để tay phải rảnh tự vệ.",V("TÓM LẠI",SUM,1)),
 L("Xe ngựa lớn và cách mạng Pháp góp phần kéo nhiều nơi sang bên phải.",V("TÓM LẠI",SUM,2)),
 L("Người Anh giữ bên trái và mang nó đi xa.",V("TÓM LẠI",SUM,3)),
 L("Thụy Điển đổi sang phải, Sa-moa đổi sang trái.",V("TÓM LẠI",SUM,5),0.5),
 L("Bạn đã từng lái xe hay sang đường ở nước đi bên trái chưa? Kể cho mọi người nghe ở phần bình luận.",("ask","Bạn từng bị rối trái phải chưa?")),
 L("Nếu thấy hay, đăng ký kênh Xe của Chíp và bấm chuông nhé. Hẹn gặp lại!",("bye",),1.0),
],1.5),
]
