# BÀI THỰC HÀNH
```
                       MÔN HỌC: HỆ PHÂN TÁN
```

```
                CHƯƠNG 2: Tiến trình và Luồng trong HPT
```
HỌ TÊN SV: Nguyễn Quang Đức                       MSSV: 20235044
## MÃ LỚP: 162309                                    MÃ HỌC PHẦN: IT4611

Câu 1: Tệp nào vừa xuất hiện trong thư mục ChatRoomApp? Nó được sử dụng
để làm gì?
Trả lời:
Tệp xuất hiện là package.json, chứa thông tin mô tả project Node.js — định nghĩa
metadata, các dependencies (như express, ejs, socket.io), và script khởi chạy (npm
start).
Đây là cấu hình cho application-level protocol stack, đóng vai trò “middleware”
giữa ứng dụng và mạng

Câu 2: Mở trình duyệt và gõ vào đó địa chỉ http://localhost:3000, bạn sẽ nhận
được thông điệp gì?
Trả lời:
“Hello world” — do route res.send('Hello world') trong app.js trả về.

Câu 3. Bạn hãy thử reload (Ctrl-R) lại trình duyệt. Bạn có nhìn thấy gì mới
xuất hiện trên cửa số không? Nếu không có gì xuất hiện hết thì là vì sao?
Trả lời:
Dòng New user connected xuất hiện mỗi khi có client kết nối — phản ánh sự kiện
socket.io connection event (ứng với cơ chế “accept” của server-side socket).
Nếu không thấy, có thể do chưa nhúng socket.io ở phía client.

Câu 4: Refresh trang localhost:3000, bạn nhìn thấy thông điệp nào?
Trả lời:
Giao diện chat đơn giản với:
```
                                                                                 1
```

  •   ô nhập username,
  •   ô nhập message,
  •   nút “Send”.
Cấu trúc HTML được render qua EJS template engine.

Câu 5: Bây giờ bạn hãy thử gõ gì đó lên một tab. Cùng lúc đó, nhìn sang tab
khác của người dùng khác, bạn thấy gì?
Trả lời:
Xuất hiện dòng “UserA is typing…” — được broadcast qua socket.broadcast.emit(),
thể hiện cơ chế event-based asynchronous communication.

Câu 6: Đâu là đoạn code mà Server gán correlationID vào câu trả lời?
Trả lời:
Trong chương trình RPCServer.java, sau khi xử lý xong yêu cầu và chuẩn bị gửi kết
quả về cho client, server lấy correlationId từ request ban đầu và gán lại vào phần
thuộc tính của message phản hồi.
Đoạn code cụ thể (chuẩn từ bài lab):
AMQP.BasicProperties replyProps = new AMQP.BasicProperties
  .Builder()
  .correlationId(properties.getCorrelationId()) // 🔹 Gán correlationID
  .build();

channel.basicPublish(
   "",                  // default exchange
   properties.getReplyTo(),       // queue tạm mà client tạo ra
   replyProps,              // gồm correlationID
   response.getBytes("UTF-8")         // nội dung kết quả (Fibonacci)
);
correlationId này giúp client biết được phản hồi nào tương ứng với yêu cầu nào khi
có nhiều yêu cầu đang được xử lý song song.
Đây chính là Request–Reply pattern trong AMQP.

Câu 7: Dựa vào cả code của Client và Server để giải thích đâu là đoạn code mà
Client gửi yêu cầu lên cho Server thông qua hàng đợi rpc_queue và tạo ra một
hàng đợi mới để chờ câu trả lời của Server
Trả lời:
```
                                                                                2
```

Trong chương trình RPCClient.java, client thực hiện hai bước chính:

1. Tạo hàng đợi tạm thời (exclusive queue) để nhận phản hồi:

String replyQueueName = channel.queueDeclare().getQueue();
RabbitMQ sẽ tự tạo ra một hàng đợi riêng có tên ngẫu nhiên, chỉ client này dùng.

2. Gửi yêu cầu lên hàng đợi rpc_queue (nơi server đang lắng nghe):

AMQP.BasicProperties props = new AMQP.BasicProperties
 .Builder()
 .correlationId(corrId)  // mã nhận dạng yêu cầu
 .replyTo(replyQueueName)     // hàng đợi chờ phản hồi
 .build();

 channel.basicPublish(
   "",                  // default exchange
   "rpc_queue",              // gửi đến hàng đợi RPC của server
   props,
   message.getBytes("UTF-8") // nội dung yêu cầu (ví dụ: n = 30)
);
 Client sau đó đăng ký consumer lên replyQueueName và chờ message có cùng
 correlationId để lấy kết quả:
 while (true) {
## Delivery delivery = consumer.nextDelivery();
   if (delivery.getProperties().getCorrelationId().equals(corrId)) {
```
      response = new String(delivery.getBody(), "UTF-8");
      break;
```
   }
 }
 Như vậy:
   • rpc_queue → kênh gửi yêu cầu tới server.
   • replyQueueName → hàng đợi tạm cho phản hồi.
   • correlationId → để ghép đúng cặp request–response.

Câu 8: Bây giờ hãy thử thêm một chút delay vào chương trình Server......Bạn
nhận được kết quả hiển thị gì? Giải thích!
Trả lời:
Giả sử trong RPCServer.java, ta thêm delay vào xử lý:
Thread.sleep(5000); // Giả lập thời gian xử lý lâu
```
                                                                                   3
```

Khi chạy:
```
    • Client sẽ chờ 5 giây mới nhận được phản hồi.
    • Trong khoảng thời gian đó, nếu in log, ta sẽ thấy:
```
[x] Sent '30'
... (pause 5 seconds) ...
[.] Got '832040'
Giải thích:
```
    • RPC ở đây là đồng bộ (synchronous): client gửi yêu cầu và chặn lại (blocking)
       cho đến khi nhận được phản hồi có correlationId đúng.
    • Việc thêm Thread.sleep() mô phỏng độ trễ của mạng hoặc xử lý chậm trên server
       → phản hồi đến trễ, nhưng vẫn đúng nhờ reply_to và correlationId.
    • Nếu có nhiều client cùng gửi, mỗi client vẫn nhận đúng kết quả vì RabbitMQ
       xếp hàng và định danh từng request riêng biệt.
```

Câu 9: Địa chỉ IP của 2 máy là gì? Làm sao để ping nhau?
Trả lời:
  • Ví dụ:
```
        o    Server: 172.17.0.2
         o Client: 172.17.0.3
```
(hoặc IP thật của hai container nếu đang chạy bằng Docker).
  • Dùng lệnh:
ping 172.17.0.2
  • hoặc
ping <ip-server>
Giải thích:
Ping sử dụng giao thức ICMP Echo Request/Reply để kiểm tra khả năng kết nối mạng
giữa hai tiến trình (host). Trong môi trường phân tán, đây là bước cơ bản để đảm bảo
communication transparency – các tiến trình có thể “thấy nhau” qua mạng.

Câu 10: Bạn đã xem được video trên máy client chưa? Đánh giá chất lượng video
mà bạn xem trên máy client.
Trả lời:
Có, video được hiển thị bình thường trên client (qua giao thức UDP streaming).

Đánh giá:
 • Hình ảnh ổn định, không giật.
 • Độ trễ thấp (<200ms).
 • Âm thanh và hình ảnh đồng bộ.

```
                                                                                  4
```

   Đây là ví dụ của dịch vụ truyền dòng (streaming service) với chất lượng dịch vụ
   (QoS) đảm bảo ở mức chấp nhận được – tức là throughput và latency nằm trong
   giới hạn cho phép.

Câu 11: Kết quả nhận được sau lệnh ping là gì? Bạn có thấy độ trễ đã tăng
100ms không?

Trả lời:

Khi ping bình thường:

64 bytes from 172.17.0.2: icmp_seq=1 ttl=64 time=0.2 ms

Khi thêm độ trễ 100ms (dùng tc netem delay 100ms):

64 bytes from 172.17.0.2: icmp_seq=1 ttl=64 time=100.3 ms

Độ trễ tăng ~100ms, đúng với giá trị mô phỏng.

Giải thích:

Độ trễ (latency) thể hiện thời gian trễ của đường truyền giữa các tiến trình phân tán.
Trong truyền video, khi độ trễ tăng, buffer của client phải lớn hơn để tránh giật hình.

Câu 12: Hãy tắt chức năng sử dụng bộ đệm ở máy Client. Sau đó hãy đánh giá
chất lượng của video nhận được ở máy Client. Bạn kết luận thế nào về ảnh
hưởng của delay với dịch vụ truyền dòng video?

Trả lời:

   •   Khi tắt bộ đệm (buffer), video bị giật, ngắt quãng, hoặc đứng hình.
   •   Với delay = 100ms, hình ảnh có thể xuất hiện trễ hoặc mất khung.

Kết luận:

Bộ đệm ở client giúp hấp thụ dao động độ trễ (jitter).

Khi bỏ buffer, hệ thống không có cơ chế bù trễ, dẫn đến QoS giảm mạnh.

```
                                                                                     5
```

Câu 13: Cũng như câu hỏi 7, hãy quan sát video ở Client và đưa ra đánh giá và
kết luận về ảnh hưởng của độ biến đổi delay lên chất lượng dịch vụ truyền
video.

Trả lời:

   •   Khi độ trễ biến thiên (delay jitter), hình ảnh có lúc nhanh, có lúc đứng hình.
   •   Có thể xuất hiện hiện tượng âm thanh đi trước hình ảnh hoặc ngược lại.

Kết luận:

Độ biến đổi delay gây ra jitter – là yếu tố chính ảnh hưởng tới trải nghiệm video
trong hệ phân tán.

Do đó, hệ thống cần cơ chế jitter buffer để lưu tạm các khung và phát đúng thời gian
dự kiến.

Câu 14: Hãy xem video ở client và đánh giá về độ ảnh hưởng của packet loss lên
chất lượng dịch vụ truyền video. Thử tăng giá trị của tỷ lệ mất gói tin lên để
thấy độ ảnh hưởng rõ nét hơn.

Trả lời:

   •   Khi packet loss 1–3%, hình ảnh có thể nhòe hoặc nhảy khung nhẹ.
   •   Khi packet loss >10%, video bị vỡ hình, tiếng mất đoạn, có thể dừng hẳn.

Kết luận:

Mất gói làm giảm đáng kể QoS trong truyền video.

   •   UDP không tái truyền gói nên khi mất gói ⇒ mất khung hình.
   •   Hệ thống cần cơ chế FEC (Forward Error Correction) hoặc redundant frames
```
       để giảm tác động.
```

Câu 15: Hãy xem video ở client và đánh giá về độ ảnh hưởng của việc biến đổi
packet loss lên chất lượng dịch vụ truyền video. Thử tăng giá trị của tỷ lệ mất
gói tin lên để thấy độ ảnh hưởng rõ nét hơn.

Trả lời:

   •   Khi mất gói không đều (packet loss burst), hình ảnh thường mất nguyên cụm
```
       (freeze dài).
```
   •   Âm thanh có thể dừng 1–2s rồi phát lại.
```
                                                                                        6
```

Kết luận:

Mất gói không đều gây ra burst error, ảnh hưởng nghiêm trọng hơn mất gói ngẫu
nhiên.

Cần dùng cơ chế interleaving (đan xen frame) để giảm thiểu lỗi cụm.

Câu 16: Hãy xem video ở client và đánh giá về độ ảnh hưởng của việc lặp gói tin
lên chất lượng dịch vụ truyền video. Thử tăng giá trị của tỷ lệ lặp gói tin lên để
thấy độ ảnh hưởng rõ nét hơn.

Trả lời:

   •   Khi lặp gói (duplicate packets), hình ảnh có thể giật nhẹ, có frame bị hiển thị
```
       hai lần.
```
   •   Âm thanh có tiếng “lặp” ngắn (echo nhỏ).

Kết luận:

Lặp gói không gây mất dữ liệu, nhưng làm giảm trải nghiệm người dùng do phát lại
khung cũ.

Các trình phát video thường có cơ chế sequence number check để bỏ qua gói trùng
lặp.

Câu 17: Hãy xem video ở client và đánh giá về độ ảnh hưởng của việc đảo thứ
tự gói tin lên chất lượng dịch vụ truyền video

Trả lời:

   •   Khi các gói đến không đúng thứ tự, video xuất hiện khung sai vị trí hoặc bị
```
       “giật hình”.
```
   •   Nếu không có sắp xếp lại (reordering), hình ảnh có thể bị méo hoặc hiển thị sai
```
       frame.
```

Kết luận:

Đảo thứ tự gói tin làm mất tính liên tục thời gian của video.

Cần có sequence number và cơ chế reordering buffer để khôi phục thứ tự phát đúng.

```
                                                                                         7
```

8
