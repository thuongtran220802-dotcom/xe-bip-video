ROOT=196.0; BPM=112
TOPIC="ap-suat-lop"
REP={"NHTSA":"en ếch ti ét ây","VnExpress":"Vê en ếch sờ prét","psi":"pê ét ai","TPMS":"tê pê em ét"}
def L(tx,vis=None,pause=0.3,say=None): return dict(tx=tx,vis=vis,pause=pause,say=say)
def S(id,label,theme,lines,tail=0.6): return dict(id=id,label=label,theme=theme,lines=lines,tail=tail)
def B(a,b=None): return ("big",a,b)
def V(t,i,n,m="num"): return ("list",t,i,n,m)
def Q(q,a=None): return ("quiz",q,a)
STEPS=("Để xe nguội, tìm số khuyến nghị trên nhãn","Đo từng lốp và ghi lại","Cao quá thì xả bớt, thấp thì bơm thêm","Đo lại cho tới khi đúng","Đừng quên lốp dự phòng")
LES=("Việc nhỏ làm đều đặn thắng việc lớn làm một lần","Đừng tin cảm giác, hãy tin con số trên nhãn","Chăm lốp là chăm cả an toàn lẫn tiền xăng")
SUM=("Số đúng nằm ở nhãn khung cửa hoặc sách hướng dẫn","Số trên hông lốp không phải mức nên bơm","Đo khi lốp nguội, xe đứng yên ít nhất 3 giờ","Kiểm tra ít nhất mỗi tháng một lần, cả lốp dự phòng","Không để lốp quá non, cũng không quá căng")
SCENES=[
S("hook","","navy",[
 L("Có một con số rất quan trọng nằm ngay khung cửa xe của bạn, nhưng rất nhiều người chưa từng nhìn vào nó.",B("CON SỐ BÍ MẬT","Ở KHUNG CỬA XE"),0.4),
 L("Nó ảnh hưởng tới chuyện lốp mòn nhanh hay chậm, xe tốn xăng hay không, và cả an toàn khi chạy.",B("LỐP · XĂNG","· AN TOÀN"),0.4),
 L("Nhiều người bơm lốp theo cảm giác, hoặc theo con số in trên hông lốp. Cả hai cách đều có thể sai.",("warn","BƠM THEO CẢM GIÁC: DỄ SAI"),0.4),
 L("Mình là Bíp. Hôm nay mình nói cách bơm lốp cho đủ, đơn giản và đúng.",B("BƠM LỐP","BAO NHIÊU LÀ ĐỦ?"),0.5),
]),
S("where","SỐ NÀO LÀ ĐÚNG?","navy",[
 L("Trước hết, con số đúng nằm ở đâu? Theo cơ quan an toàn giao thông Mỹ NHTSA, đó là nhãn thông tin lốp.",("placard",),0.3),
 L("Nhãn này là một miếng dán ở mép cửa xe, khung cửa, hộc đựng găng tay, hoặc trong nắp cốp, tùy xe.",B("MÉP CỬA · KHUNG CỬA","HỘC GĂNG TAY · CỐP"),0.3),
 L("Con số cũng có trong sách hướng dẫn sử dụng xe.",B("SÁCH HƯỚNG DẪN","CŨNG GHI CON SỐ"),0.3),
 L("Còn số in trên hông lốp thường là mức tối đa lốp chịu được, không phải mức nên bơm hằng ngày.",("warn","SỐ TRÊN HÔNG LỐP ≠ MỨC NÊN BƠM"),0.3),
 L("Mức khuyến nghị do hãng xe quy định cho từng mẫu xe, nên đó mới là con số bạn cần.",B("MỨC HÃNG XE","KHUYẾN NGHỊ"),0.5),
]),
S("when","KHI NÀO NÊN ĐO?","sky",[
 L("Thời điểm đo cũng quan trọng. Áp suất khuyến nghị là áp suất khi lốp còn nguội.",B("ĐO KHI","LỐP NGUỘI"),0.3),
 L("Theo NHTSA, nên đo khi xe đã đứng yên ít nhất ba tiếng.",("stat","3 GIỜ","XE ĐỨNG YÊN TRƯỚC KHI ĐO"),0.3),
 L("Vì sao? Chạy một đoạn là lốp nóng lên, và áp suất trong lốp tăng theo, nên con số đo được sẽ cao hơn thật.",B("LỐP NÓNG","SỐ ĐO CAO GIẢ"),0.3),
 L("Cách đơn giản nhất là đo vào buổi sáng, trước khi đi.",B("ĐO BUỔI SÁNG","TRƯỚC KHI ĐI"),0.3),
 L("Và nên đo ít nhất mỗi tháng một lần, kể cả lốp dự phòng, và trước các chuyến đi xa.",("stat","1 LẦN / THÁNG","KỂ CẢ LỐP DỰ PHÒNG"),0.3),
 L("NHTSA nói chỉ cần dành năm phút mỗi tháng.",("stat","5 PHÚT","MỖI THÁNG LÀ ĐỦ"),0.5),
]),
S("leak","VÌ SAO LỐP MẤT HƠI?","navy",[
 L("Bạn đâu có chọc thủng lốp, vậy sao lốp vẫn yếu dần? Theo NHTSA, lốp tự mất hơi theo thời gian.",B("LỐP TỰ MẤT HƠI","THEO THỜI GIAN")),
 L("Theo Vê en ếch sờ prét, không khí còn thấm qua chính lớp cao su, dù săm không thủng.",B("KHÔNG KHÍ","THẤM QUA CAO SU"),0.3),
 L("Trời nóng làm không khí thấm nhanh hơn, và đệm cao su trong van cũng kém kín hơn.",("warn","TRỜI NÓNG: MẤT HƠI NHANH HƠN"),0.3),
 L("Thêm vào đó là những vết thủng nhỏ do đinh hay vít, mà mắt thường không thấy.",B("VẾT THỦNG NHỎ","KHÓ THẤY"),0.3),
 L("Vậy nên lốp có thể non hơi mà bạn không hề biết.",B("NON HƠI","MÀ KHÔNG BIẾT"),0.5),
]),
S("low","LỐP NON HƠI","red",[
 L("Lốp non hơi thì sao? Diện tích tiếp xúc với mặt đường tăng lên, ma sát tăng theo.",("tire",1),0.3),
 L("Động cơ phải làm việc nhiều hơn, nên xe tốn nhiên liệu hơn.",B("ĐỘNG CƠ NHỌC HƠN","TỐN XĂNG HƠN"),0.3),
 L("Lốp bị méo, có thể phình, và mòn không đều.",B("LỐP MÉO · PHÌNH","MÒN KHÔNG ĐỀU"),0.3),
 L("Với xe máy, non hơi còn làm lốp, săm và vành trượt nhau, kéo chân van, nên dễ hỏng van.",("warn","XE MÁY: NON HƠI DỄ HỎNG VAN"),0.3),
 L("Lốp và săm cũng mòn nhanh hơn, vì bị biến dạng nhiều hơn.",B("MÒN NHANH","HƠN BÌNH THƯỜNG"),0.5),
]),
S("high","LỐP QUÁ CĂNG","red",[
 L("Vậy bơm thật căng cho chắc? Cũng không nên.",("tire",2),0.3),
 L("Lốp quá căng khiến xe có cảm giác nẩy lên khi chạy.",B("XE NẨY LÊN","KHI CHẠY"),0.3),
 L("Phần giữa mặt lốp mòn nhanh hơn, làm giảm tuổi thọ của lốp.",B("MÒN GIỮA","TUỔI THỌ GIẢM"),0.3),
 L("Tóm lại là không non, cũng không quá căng, mà đúng mức khuyến nghị.",("two","LỐP NON","LỐP CĂNG","MÒN KHÔNG ĐỀU","MÒN GIỮA NHANH"),0.3),
 L("Đúng mức là lúc lốp làm việc tốt nhất.",("tire",0),0.5),
]),
S("how","BƠM TỪNG BƯỚC","green",[
 L("Vậy làm thế nào? Năm bước, theo hướng dẫn của NHTSA.",B("5 BƯỚC","BƠM LỐP ĐÚNG")),
 L("Một: để xe nguội, tìm con số khuyến nghị trên nhãn.",V("CÁC BƯỚC",STEPS,1)),
 L("Hai: đo từng lốp và ghi lại.",V("CÁC BƯỚC",STEPS,2)),
 L("Ba: nếu cao quá thì xả bớt qua van, nếu thấp thì bơm thêm phần còn thiếu.",V("CÁC BƯỚC",STEPS,3)),
 L("Bốn: đo lại cho tới khi tất cả đều đúng.",V("CÁC BƯỚC",STEPS,4)),
 L("Năm: đừng quên lốp dự phòng.",V("CÁC BƯỚC",STEPS,5),0.4),
 L("Làm xong chưa tới năm phút, mà lợi cả năm.",("warn","CHƯA TỚI 5 PHÚT"),0.5),
]),
S("bike","VỚI XE MÁY","sky",[
 L("Với xe máy, cũng đo ít nhất mỗi tháng một lần, theo Vê en ếch sờ prét.",B("XE MÁY","ĐO MỖI THÁNG")),
 L("Nếu xe hết hơi giữa đường, đừng chạy tiếp. Dừng lại, kiểm tra xem có vật nhọn không, rồi dắt bộ tới tiệm gần nhất.",("warn","HẾT HƠI: ĐỪNG CHẠY TIẾP"),0.3),
 L("Nếu bắt buộc dắt bộ, hãy tháo ốc rồi đẩy van vào trong trước, để van không bị hỏng.",B("ĐẨY VAN VÀO","TRƯỚC KHI DẮT"),0.3),
 L("Chở nặng thì xem nhãn hoặc sách hướng dẫn để biết tải tối đa, và không chở quá tải.",B("KHÔNG CHỞ","QUÁ TẢI"),0.3),
 L("NHTSA cũng khuyên giảm tốc khi qua ổ gà, và đừng leo vỉa hè mạnh.",("warn","GIẢM TỐC QUA Ổ GÀ"),0.3),
 L("Với lốp không săm, đừng dùng keo vá tự dính không rõ nguồn gốc, vì có thể làm ăn mòn vành.",B("KEO VÁ LẠ","CÓ THỂ ĂN MÒN VÀNH"),0.5),
]),
S("wear","KIỂM TRA ĐỘ MÒN","navy",[
 L("Còn một việc nữa ngoài áp suất: kiểm tra độ mòn của lốp.",B("KIỂM TRA","ĐỘ MÒN")),
 L("NHTSA hướng dẫn thử bằng đồng xu một xu của Mỹ: quay đầu ông Lin cơn xuống, cắm vào rãnh lốp.",B("THỬ ĐỒNG XU","VÀO RÃNH LỐP"),0.3),
 L("Nếu rãnh lốp không che được đầu ông ấy, lốp đã mòn nhiều và cần thay.",("warn","KHÔNG CHE ĐƯỢC ĐẦU: THAY LỐP"),0.3),
 L("Lốp còn có các gờ báo mòn nhỏ trong rãnh. Khi chúng bằng mặt lốp là tới lúc thay.",B("GỜ BÁO MÒN","BẰNG MẶT LỐP = THAY"),0.3),
 L("Thỉnh thoảng nhìn cả hông lốp xem có vết nứt hay vết cắt không.",B("HÔNG LỐP","NỨT / CẮT?"),0.3),
 L("Và theo Vê en ếch sờ prét, cứ khoảng bốn nghìn ki lô mét nên đem xe đi kiểm tra định kỳ.",("stat","4.000 KM","KIỂM TRA ĐỊNH KỲ"),0.5),
]),
S("lesson","3 BÀI HỌC","green",[
 L("Chuyện cái lốp để lại ba bài học nhỏ.",B("3 BÀI HỌC","TỪ CÁI LỐP")),
 L("Một: việc nhỏ làm đều đặn thắng việc lớn làm một lần.",V("BÀI HỌC",LES,1,"ok")),
 L("Hai: đừng tin cảm giác, hãy tin con số trên nhãn.",V("BÀI HỌC",LES,2,"ok")),
 L("Ba: chăm lốp là chăm cả an toàn lẫn tiền xăng.",V("BÀI HỌC",LES,3,"ok"),0.5),
]),
S("quiz","ĐỐ NHANH","sky",[
 L("Thử ba câu nhanh nhé.",B("ĐỐ NHANH","3 câu")),
 L("Con số áp suất khuyến nghị nằm ở đâu?",Q("Số áp suất khuyến nghị nằm ở đâu?"),1.8),
 L("Ở nhãn trên khung cửa xe, hoặc trong sách hướng dẫn.",Q("Số áp suất khuyến nghị nằm ở đâu?","NHÃN KHUNG CỬA / SÁCH HD"),0.5),
 L("Nên đo áp suất lốp khi nào?",Q("Nên đo áp suất lốp khi nào?"),1.8),
 L("Khi lốp còn nguội.",Q("Nên đo áp suất lốp khi nào?","KHI LỐP NGUỘI"),0.5),
 L("Ít nhất bao lâu nên kiểm tra một lần?",Q("Ít nhất bao lâu kiểm tra một lần?"),1.8),
 L("Ít nhất mỗi tháng một lần.",Q("Ít nhất bao lâu kiểm tra một lần?","MỖI THÁNG"),0.8),
]),
S("end","TỔNG KẾT","navy",[
 L("Tóm lại, nhớ năm ý này.",B("5 Ý","cần nhớ")),
 L("Một: số đúng nằm ở nhãn khung cửa hoặc sách hướng dẫn.",V("NHỚ NHÉ",SUM,1)),
 L("Hai: số in trên hông lốp không phải mức nên bơm.",V("NHỚ NHÉ",SUM,2)),
 L("Ba: đo khi lốp nguội, xe đứng yên ít nhất ba tiếng.",V("NHỚ NHÉ",SUM,3)),
 L("Bốn: kiểm tra ít nhất mỗi tháng một lần, cả lốp dự phòng.",V("NHỚ NHÉ",SUM,4)),
 L("Năm: đừng để lốp quá non, cũng đừng quá căng.",V("NHỚ NHÉ",SUM,5),0.5),
 L("Lần gần nhất bạn kiểm tra lốp là khi nào? Kể trong phần bình luận nhé.",("ask","Lần cuối bạn kiểm tra lốp?")),
 L("Gửi cho người hay đi xe cùng bạn. Đăng ký kênh Xe của Chíp và bấm chuông nhé!",("bye",),1.0),
],1.5),
]
