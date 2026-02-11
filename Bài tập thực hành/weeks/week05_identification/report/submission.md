# BÀI THỰC HÀNH
```
                        MÔN HỌC: HỆ PHÂN TÁN
```

```
                           CHƯƠNG 3: ĐỊNH DANH
```
HỌ TÊN SV: Nguyễn Quang Đức                        MSSV: 20235044
## MÃ LỚP: 162309                                     MÃ HỌC PHẦN: IT4611

Câu 1: Giải thích ý nghĩa các trường trong thông điệp ARP trên.
Trả lời:
Bản tin ARP dùng để ánh xạ địa chỉ IP sang địa chỉ MAC trong mạng LAN. Các
trường chính gồm:
   • Hardware Type (HTYPE): xác định loại mạng tầng liên kết, trong thí nghiệm
```
     là Ethernet.
```
   • Protocol Type (PTYPE): xác định giao thức tầng mạng, ở đây là IPv4.
   • Hardware Length (HLEN) và Protocol Length (PLEN): độ dài địa chỉ MAC
```
     và IP.
```
   • Opcode: cho biết loại bản tin ARP, giá trị 1 là ARP Request, giá trị 2 là ARP
```
     Reply.
```
   • Sender Hardware Address / Sender Protocol Address: địa chỉ MAC và IP
```
     của máy gửi.
```
   • Target Hardware Address / Target Protocol Address: địa chỉ MAC và IP
```
     của máy đích; trong ARP Request, MAC đích chưa biết nên thường để 0.
```

Câu 2: Hãy cho biết các thông tin sau trong cửa sổ bạn đang quan sát:
 • Destination MAC address
 • Opcode
 • Target MAC address

Trả lời:
Khi host1 (IP 192.168.1.100, MAC 62:75:02:a1:37:91) ping host2 (IP
192.168.1.101), host1 gửi bản tin ARP Request dạng:

Who has 192.168.1.101? Tell 192.168.1.100

Bản tin này được gửi với địa chỉ MAC đích là broadcast (ff:ff:ff:ff:ff:ff) để tất cả
```
                                                                                  1
```

các máy trong mạng đều nhận được. Mục đích là hỏi máy nào đang sở hữu IP
192.168.1.101 để trả về địa chỉ MAC tương ứng.

Câu 3: Hãy cho biết các thông tin sau trong cửa sổ bạn đang quan sát:
  •   Opcode
  •   Sender MAC address
  •   Sender IP address
  •   Target MAC address
  •   Target IP address
Trả lời:
Sau khi nhận được ARP Request, host2 (MAC da:03:38:e5:45:3e) gửi ARP Reply
trực tiếp về host1 với nội dung:
192.168.1.101 is-at da:03:38:e5:45:3e
Bản tin ARP Reply không còn broadcast mà được gửi unicast đến MAC của host1.
Nhờ đó, host1 biết được địa chỉ MAC tương ứng với IP 192.168.1.101 để sử dụng
cho việc gửi các gói tin IP tiếp theo.

Hình 1. Bản tin ARP Request và ARP Reply thu được khi host1 ping host2 (quan
sát bằng tcpdump).
```
                                                                            2
```

Câu 4: Bạn quan sát được gì và rút ra được kết luận gì?
Trả lời:
Sau khi quá trình ping hoàn tất, bảng ARP của host1 xuất hiện bản ghi:

192.168.1.101 dev eth0 lladdr da:03:38:e5:45:3e REACHABLE

Điều này cho thấy host1 đã lưu ánh xạ giữa địa chỉ IP của host2 và địa chỉ MAC của
nó trong ARP cache. Nhờ vậy, các lần truyền dữ liệu tiếp theo giữa hai máy sẽ không
cần thực hiện lại ARP Request cho đến khi bản ghi này hết hạn.

Hình 2. Bảng ARP của host1 sau khi ping, thể hiện ánh xạ IP–MAC đã được lưu
trong ARP cache.

Câu 5: Vai trò của block forwarders trong block options là gì?
Trả lời:
forwarders được sử dụng để chuyển tiếp các truy vấn DNS mà máy chủ DNS nội bộ
không có thông tin lên các DNS server bên ngoài (ví dụ Google DNS).
```
                                                                                  3
```

Cơ chế này giúp DNS nội bộ vẫn phân giải được các tên miền Internet mà không cần
trực tiếp thực hiện toàn bộ quá trình truy vấn phân cấp DNS, từ đó giảm độ trễ và đơn
giản hóa cấu hình.

Câu 6: Giải thích yêu cầu tìm kiếm forward và reverse trong DNS là gì?
Trả lời:
  • Forward lookup là quá trình phân giải từ tên miền sang địa chỉ IP (ví dụ:
```
     host1.ds.soict.hust.com → 192.168.1.100).
```
  • Reverse lookup là quá trình phân giải ngược từ địa chỉ IP sang tên miền (ví dụ:
```
     192.168.1.100 → host1.ds.soict.hust.com), thường được dùng trong kiểm tra,
     logging và xác thực.
```

Câu 7: 2 tệp db.ds.soict.hust.com và db.192.168.1 dùng để làm gì?
Trả lời:
  • File db.ds.soict.hust.com là file zone forward, chứa các bản ghi DNS ánh xạ
```
     hostname sang địa chỉ IP trong domain nội bộ.
```
  • File db.192.168.1 là file zone reverse, chứa các bản ghi PTR dùng để ánh
```
     xạ địa chỉ IP ngược lại hostname.
```

Câu 8: Hãy giải thích 3 kiểu bản ghi của DNS: SOA, NS, và A.
Trả lời:
  • SOA (Start of Authority) xác định máy chủ DNS có thẩm quyền quản lý zone
```
     và các tham số quản lý như serial, refresh, retry.
```
  • NS (Name Server) chỉ ra các DNS server chịu trách nhiệm quản lý và phân giải
```
     cho zone.
```
  • A record dùng để ánh xạ một hostname với địa chỉ IPv4 tương ứng.

Câu 9: Lệnh trên sẽ đưa ra kết quả gì? Giải thích!
Trả lời:
Lệnh named-checkzone được dùng để kiểm tra tính hợp lệ của file zone DNS.
Nếu file zone đúng cú pháp và đầy đủ các bản ghi cần thiết, lệnh sẽ báo thành công;
ngược lại, lỗi cấu hình sẽ được phát hiện trước khi khởi động hoặc reload DNS server.

Câu 10: Bạn dùng lệnh nào để chắc chắn là bind9 đang chạy?
Trả lời:

Có thể kiểm tra trạng thái của dịch vụ DNS bằng cách kiểm tra tiến trình BIND đang
chạy.
```
                                                                                  4
```

Nếu dịch vụ hoạt động bình thường, DNS server có thể tiếp nhận và trả lời các truy
vấn phân giải tên miền từ client.

Câu 11: Bạn nhận được kết quả gì sau 2 lệnh ở trên? Hãy giải thích cơ chế hoạt
động của nó.

Trả lời:

Khi thực hiện nslookup host1 hoặc nslookup host2, DNS server sẽ tra cứu bản ghi A
trong forward zone.

Kết quả trả về là địa chỉ IP tương ứng đã được khai báo trong file zone, chứng tỏ
DNS forward lookup hoạt động đúng.

Câu 12: Bạn thu được nội dung gì sau khi gõ 2 lệnh trên? Giải thích.

Trả lời:

Khi truy vấn nslookup với một địa chỉ IP, DNS server sẽ thực hiện reverse lookup
thông qua zone in-addr.arpa.

Kết quả trả về là hostname tương ứng, chứng tỏ các bản ghi PTR trong reverse zone
đã được cấu hình chính xác.

Câu 13: Bây giờ giả sử bạn muốn thêm 1 host vào mạng của bạn, và bạn cũng
muốn thêm nó vào dịch vụ DNS. Chỉ ra lần lượt các bước mà bạn phải làm/cấu
hình.

Trả lời:

   •   Để thêm một host mới vào hệ thống DNS, cần thực hiện các bước sau:
   •   Gán địa chỉ IP và hostname cho host mới.
   •   Thêm bản ghi A cho host mới vào file forward zone.
   •   Thêm bản ghi PTR tương ứng vào file reverse zone.
   •   Tăng giá trị serial trong bản ghi SOA để DNS nhận biết có thay đổi.
   •   Kiểm tra lại cấu hình zone và khởi động lại dịch vụ DNS.

```
                                                                                     5
```
