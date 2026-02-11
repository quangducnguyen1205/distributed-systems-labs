# BÀI THỰC HÀNH
```
                         MÔN HỌC: HỆ PHÂN TÁN
```

```
                          CHƯƠNG 4: ĐỒNG BỘ HOÁ
```
HỌ TÊN SV: Nguyễn Quang Đức                           MSSV: 20235044
## MÃ LỚP: 162309                                        MÃ HỌC PHẦN: IT4611

Câu 1: Chạy chương trình trên vài lần. Bạn nhận thấy điều gì? Giải thích!
Trả lời:
Không đồng bộ (NO_SYNC)
  • Kỳ vọng: 3 threads × 1000 increments = 3000
  • Thực tế (10 lần chạy): 1043 → 1153, trung bình 1091
  • Giải thích: phép rsc++ (trong code bạn đang làm là đọc rsc → cộng 1 → ghi lại)
```
      không nguyên tử. Khi 3 thread chạy “tương tranh”, các bước đọc/ghi xen kẽ nhau
      làm mất cập nhật (lost update) ⇒ giá trị cuối nhỏ hơn rất nhiều so với 3000.
```
Nói theo cách của phần đồng bộ: đây là “interference” khi truy cập tài nguyên chung mà
không có mutual exclusion.

Việc mỗi lần chạy ra số khác nhau là do lịch CPU/scheduler và cách xen kẽ các thao tác
thay đổi, tương tự ý tưởng “các sự kiện tương tranh không có quan hệ xảy ra trước” (không
có thứ tự tuyệt đối).

Câu 2: Thay đổi đoạn mã trong chương trình chạy (phương thức main), thay
đổi kiểu của 3 thực thể worker1-3 thành ThreadedWorkerWithSync. Bạn nhận
thấy sự thay đổi gì ở đầu ra khi chạy chương trình đó khi so sánh với câu hỏi 1?
Giải thích!

Trả lời:
Dùng synchronized (SYNC)
  • Kết quả 3/3 lần: 3000
  • Vì synchronized(rExp) tạo vùng độc quyền: tại một thời điểm chỉ một thread được
```
     vào đoạn găng, nên không còn “interference”, cập nhật nhất quán → đúng 3000.
```
Đây đúng tinh thần mutual exclusion để đảm bảo consistency khi truy cập tài nguyên
chung.

```
                                                                                       1
```

Câu 3: Thay đổi đoạn code của chương trình chạy chính bằng cách thay thế kiểu của
3 thực thể worker1-3 thành ThreadedWorkerWithLock. Có khác nhau gì so với đầu
ra của câu hỏi 1. Giải thích!
Trả lời:
Dùng Lock/ReentrantLock (LOCK)
   •   Kết quả 3/3 lần: 3000
   •   ReentrantLock cũng là cơ chế mutual exclusion (khóa/mở khóa) đảm bảo chỉ một
```
       thread cập nhật tài nguyên tại một thời điểm, nên không mất cập nhật và ra đúng
       3000.
```

Câu 4: Hoàn thiện file trên (điền vào phần YOUR-CODE-HERE) với một vòng lặp
để tăng biến shared lên một đơn vị trong vòng 5 giây. (gợi ý: hàm time (NULL) sẽ trả
về giá trị thời gian của hệ thống với đơn vị là giây).
Trả lời:
Code       (phần   YOUR-CODE-HERE)               –   tăng        shared     trong     5   giây:

```c
time_t                      start                        =                          time(NULL);
time_t               end                   =             start                +              5;
while                 (time(NULL)                    <                    end)                {
```
    shared++;
```
}
```

Kết        quả       chạy           trên       môi       trường           Linux       (Docker):
shared:                                                                              985047008

Nhận xét: đây là baseline với 1 thread tăng biến shared trong 5 giây nên không có tranh chấp
ghi giữa nhiều thread.
Câu 5: Bây giờ hãy tăng giá trị số luồng và giá trị của số lần giao dịch NUM_TRANS
sau mỗi lần chạy chương trình cho đến khi nào bạn thấy sự khác nhau giữa giá trị
Balance (giá trị còn lại trong tài khoản) và INIT_BALANCE+credits-debits. Giải
thích tại sao lại có sự khác nhau đó.
Trả lời:

```
                                                                                              2
```

Mình tăng lên mức NUM_TRANS=100000 và N_THREADS=100 thì đã thấy Balance khác
INIT_BALANCE + credits − debits ngay (chưa cần tăng thêm):

-     Run       1:        Balance=104,             Expected=171              (lệch      -67)
-     Run       2:        Balance=119,            Expected=349              (lệch      -230)
-     Run       3:        Balance=216,             Expected=243              (lệch      -27)

Giải thích: credits/debits/balance là tài nguyên chia sẻ, nhiều thread cùng cập nhật mà không
có cơ chế loại trừ lẫn nhau (mutual exclusion), nên các thao tác “đọc → cộng/trừ → ghi” có
thể xen kẽ và ghi đè nhau (lost update / interference). Khi tăng số luồng và NUM_TRANS,
xác suất và mức độ sai lệch thường tăng do số lần va chạm cập nhật nhiều hơn.
Câu 6: Hãy build và chạy chương trình này. Chạy lặp đi lặp lại đến bao giờ bạn
thấy sự khác nhau giữa 2 giá trị Shared và Expect. Phân tích mã nguồn để hiểu
vấn đề.

Trả lời:
Với chương trình naive-lock (khóa “ngây thơ”), chạy nhiều lần sẽ gặp trường hợp giá trị
tính được không khớp (trong bài mình quan sát là Balance ≠ ExpectedBalance):

-       Run          1:       Balance=834,          Expected=823           (lệch       +11)
-       Run          2:       Balance=781,         Expected=646           (lệch       +135)
-       Run          3:       Balance=901,          Expected=815           (lệch       +86)

Phân                  tích:               cách                khóa                kiểu
while(lock>0);                                                                 lock=1;
là “check-then-set” nhưng không nguyên tử. Hai thread có thể cùng thấy lock=0 rồi cùng
đặt lock=1 và cùng vào đoạn găng, vì vậy vẫn xảy ra interference/lost update. Ngoài ra,
vòng while chờ khóa là busy-wait nên tốn CPU.
Câu 7: Bây giờ hãy thay đổi đoạn code của file without-lock.c bằng cách triển
khai cơ chế mutex lock như trên (bạn có thể tạo file mới và đặt tên khác đi như
mutex-lock-banking.c). Chạy chương trình nhiều lần và đánh giá đầu ra. Nó có cải
thiện gì hơn so với naive-lock?
Trả lời:
Sau khi thay without-lock bằng mutex (pthread_mutex_lock/unlock), chạy nhiều lần cho
thấy                 trạng                thái               nhất                quán:

-              Run               1:              Balance=564,                 Expected=564
-              Run               2:              Balance=564,                 Expected=564
-              Run               3:              Balance=564,                 Expected=564
```
                                                                                          3
```

Đánh giá: mutex đảm bảo mutual exclusion đúng (chỉ 1 thread vào đoạn găng tại một thời
điểm), nên không còn lost update. So với naive-lock: naive-lock vẫn có thể sai do check-
then-set không nguyên tử; mutex-lock thì ổn định và đúng, đồng thời không phải busy-wait.
Câu 8: so sánh và đo đạt thời gian để chứng minh là Fine Locking sẽ nhanh
hơn Coarse Locking.

Trả lời:
Đo       thời     gian     (NUM=5,000,000         giao     dịch;        TH=100     luồng):

Coarse                                                                            locking:
-     real:      0.78s;      0.85s;      0.70s            →        TB       ≈      0.7767s

Fine                                                                              locking:
-    real:       0.74s;      0.76s;      0.76s            →        TB       ≈      0.7533s

Kết luận: Fine Locking nhanh hơn khoảng 0.023s (~3%) trong phép đo này.

Giải thích: coarse dùng 1 “big lock” nên contention cao, nhiều thread phải xếp hàng vào
đoạn găng. Fine tách lock theo từng biến (balance/credits/debits) nên giảm tranh chấp, tăng
mức song song; tuy nhiên fine cũng có overhead lock/unlock nhiều hơn nên mức cải thiện
có thể không quá lớn.

Câu 9: chạy chương trình trên và bạn nhận thấy điều gì? Giải thích thông qua
việc phân tích mã nguồn.
Trả lời:

## Chương trình deadlock-bank chạy có hiện tượng “treo” (không kết thúc). Khi chạy với
timeout 5 giây:

- timeout 5s ./deadlock-bank
- exit_code=124 (bị timeout kill)

Giải thích theo mã nguồn: thread t1 khóa A rồi mới khóa B; thread t2 khóa B rồi mới khóa
A. Nếu t1 giữ A và chờ B trong khi t2 giữ B và chờ A thì tạo vòng chờ (circular wait) ⇒
## deadlock, cả hai thread không tiến triển.

Cách khắc phục thường dùng: thống nhất thứ tự lấy lock (luôn khóa A rồi B ở mọi nơi),
hoặc dùng tryLock/trylock + backoff để tránh chờ vòng.
```
                                                                                        4
```
