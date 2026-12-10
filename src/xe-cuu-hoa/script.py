# speaker: n=narrator, b=Bip (higher), t=truck (lower)
SCENES = [
 dict(id="hook", min=26, label="", lines=[
  ("b","Xin chào các bạn nhỏ! Mình là xe Bíp đây!"),
  ("b","Bíp bíp! Mình có một câu đố cho các bạn nè."),
  ("b","Xe gì màu đỏ, kêu ú u ú u, chạy thật nhanh để dập tắt lửa?"),
  ("b","Các bạn nghĩ xem nào. Một, hai, ba!"),
  ("n","Đúng rồi! Là xe cứu hỏa!")]),
 dict(id="meet", min=30, label="HÔM NAY BÉ HỌC", lines=[
  ("b","Chào bác xe cứu hỏa! Hôm nay bác dạy chúng cháu nhé?"),
  ("t","Chào Bíp! Chào các bạn nhỏ! Bác là xe cứu hỏa. Hôm nay bác sẽ dạy các cháu hai điều thật hay."),
  ("t","Điều thứ nhất là màu đỏ. Điều thứ hai là số điện thoại một một bốn."),
  ("b","Hay quá! Chúng mình học thôi!")]),
 dict(id="red", min=40, label="MÀU ĐỎ", lines=[
  ("n","Bây giờ mình học màu đỏ nhé. Xe cứu hỏa có màu đỏ."),
  ("n","Các bạn đọc theo mình nào: màu đỏ!"),
  ("n","Quả táo cũng màu đỏ. Quả dâu tây cũng màu đỏ. Và bông hoa hồng cũng màu đỏ."),
  ("t","Màu đỏ giúp mọi người nhìn thấy xe cứu hỏa từ thật xa đó."),
  ("n","Đỏ như xe cứu hỏa, đỏ như quả táo, đỏ như quả dâu. Màu đỏ! Màu đỏ!")]),
 dict(id="hose", min=24, label="VÒI NƯỚC", lines=[
  ("t","Bác có nhiều đồ nghề lắm đó. Nhìn này, đây là vòi nước."),
  ("t","Vòi nước phun nước thật mạnh để dập tắt lửa."),
  ("b","Vòi nước! Các bạn đọc theo nhé: vòi nước!")]),
 dict(id="ladder", min=24, label="CHIẾC THANG", lines=[
  ("t","Đây là chiếc thang dài. Thang giúp các chú lính cứu hỏa leo lên thật cao."),
  ("b","Thang cao quá! Thang dài ơi, lên nào!"),
  ("t","Nhờ có thang, các chú cứu được mọi người ở trên cao.")]),
 dict(id="siren", min=30, label="ĐÈN VÀ CÒI HÚ", lines=[
  ("t","Đây là đèn và còi hú. Ú u ú u!"),
  ("t","Còi kêu để mọi người biết xe đang đi cứu hỏa."),
  ("t","Khi nghe còi, các xe khác phải tránh sang một bên để nhường đường."),
  ("b","Bíp nhớ rồi! Nghe còi là nhường đường!")]),
 dict(id="quiz1", min=26, label="ÔN LẠI NÀO", lines=[
  ("b","Cùng ôn lại nhé! Cái gì phun nước để dập lửa?"),
  ("b","Một, hai, ba! Là vòi nước!"),
  ("b","Cái gì giúp leo lên thật cao? Một, hai, ba! Là chiếc thang!"),
  ("n","Các bạn giỏi quá!")]),
 dict(id="smoke", min=24, label="", lines=[
  ("n","Bỗng nhiên, Bíp nhìn thấy khói bay lên từ phía sau một ngôi nhà nhỏ."),
  ("b","Ôi không! Có lửa rồi! Làm sao bây giờ?")]),
 dict(id="rules", min=40, label="THẤY LỬA THÌ LÀM GÌ?", lines=[
  ("t","Các cháu nhớ nhé. Nếu thấy lửa, thì phải làm ba việc."),
  ("t","Việc thứ nhất: không lại gần lửa."),
  ("t","Việc thứ hai: chạy ra ngoài thật nhanh."),
  ("t","Việc thứ ba: báo ngay cho người lớn."),
  ("n","Không lại gần. Chạy ra ngoài. Báo người lớn. Các bạn nhớ chưa?")]),
 dict(id="call", min=34, label="114", lines=[
  ("n","Người lớn sẽ gọi điện thoại đến số một một bốn."),
  ("n","Một, một, bốn. Các bạn đọc theo nào: một, một, bốn!"),
  ("n","Số một một bốn là số gọi xe cứu hỏa. Nhớ nhé: một một bốn!"),
  ("b","Một một bốn! Mình nhớ rồi!")]),
 dict(id="go", min=26, label="XE CỨU HỎA LÊN ĐƯỜNG!", lines=[
  ("t","Nhận được cuộc gọi rồi! Xe cứu hỏa lên đường! Ú u ú u!"),
  ("n","Các xe khác tránh sang bên để nhường đường cho xe cứu hỏa."),
  ("b","Bíp cũng nhường đường nè. Bíp bíp!")]),
 dict(id="spray", min=32, label="", lines=[
  ("t","Bác đến nơi rồi! Vòi nước, phun nước nào!"),
  ("n","Nước phun ào ào. Lửa nhỏ dần, nhỏ dần, rồi tắt hẳn."),
  ("n","Khói cũng bay đi mất rồi.")]),
 dict(id="cheer", min=24, label="HOAN HÔ!", lines=[
  ("b","Hoan hô! Lửa tắt rồi! Mọi người đều an toàn!"),
  ("b","Cảm ơn bác xe cứu hỏa nhiều lắm!"),
  ("t","Không có gì đâu Bíp. Nhớ giữ an toàn nhé các cháu.")]),
 dict(id="safe", min=44, label="BÉ NHỚ NHÉ", lines=[
  ("n","Bé nhớ nhé. Không chơi diêm hay bật lửa, vì rất nguy hiểm."),
  ("n","Không nghịch ổ điện, không cắm tay vào ổ điện."),
  ("n","Thấy lửa hay thấy khói, hãy chạy ra ngoài và báo người lớn gọi số một một bốn."),
  ("n","Bố mẹ cũng nên cùng bé tập thoát hiểm ở nhà, và dạy bé nhớ số một một bốn nhé.")]),
 dict(id="song", min=50, label="BÀI HÁT XE CỨU HỎA", lines=[
  ("n","Xe cứu hỏa, xe cứu hỏa, màu đỏ, màu đỏ."),
  ("n","Ú u ú u, ú u ú u, chạy đi dập lửa."),
  ("n","Vòi nước, vòi nước, phun ào ào, phun ào ào."),
  ("n","Gọi một một bốn, gọi một một bốn, cứu hỏa đến ngay."),
  ("n","Xe cứu hỏa, xe cứu hỏa, màu đỏ, màu đỏ."),
  ("n","Ú u ú u, ú u ú u, chạy đi dập lửa."),
  ("n","Vòi nước, vòi nước, phun ào ào, phun ào ào."),
  ("n","Gọi một một bốn, gọi một một bốn, cứu hỏa đến ngay.")]),
 dict(id="quiz2", min=36, label="ĐỐ VUI CUỐI CÙNG", lines=[
  ("b","Câu hỏi cuối nè! Xe cứu hỏa màu gì? Một, hai, ba! Màu đỏ!"),
  ("b","Số điện thoại gọi cứu hỏa là số mấy? Một, hai, ba! Một một bốn!"),
  ("b","Khi nghe còi xe cứu hỏa, mình phải làm gì? Nhường đường!"),
  ("n","Các bạn giỏi quá! Cho các bạn một trăm điểm!")]),
 dict(id="bye", min=28, label="ĐĂNG KÝ KÊNH", lines=[
  ("b","Tạm biệt các bạn nhé! Bíp rất vui khi được học cùng các bạn."),
  ("n","Nếu các bạn thích video này, hãy nhờ bố mẹ bấm đăng ký kênh Xe của Chíp, và bấm chuông để xem tập mới mỗi ngày nhé."),
  ("b","Hẹn gặp lại! Bíp bíp!")]),
]
