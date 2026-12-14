# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | Không có | Từng dòng `YCxxxxx | SĐT | tiền` và `Đang chờ: <số> yêu cầu` | Hàng trống vẫn in `Đang chờ: 0 yêu cầu` |
| 2. Gửi yêu cầu | `phone_text` (`str`: 10 chữ số, bắt đầu bằng `0`), `amount_text` (`str`: số nguyên từ `1000` đến `50000000`) | `Đã nhận YCxxxxx: <tiền>.` | Sai SĐT -> `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; sai số tiền -> `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| 3. Xử lý yêu cầu | `k_text` (`str`: số nguyên dương) | Từng dòng `Đã xử lý YCxxxxx: <tiền>` (tối đa `k` yêu cầu, nếu `k` lớn hơn số đang chờ thì xử lý hết) | `k` không phải số nguyên dương -> `Lỗi: Số yêu cầu phải là số nguyên dương`; hàng trống -> `Lỗi: Không có yêu cầu đang chờ` |
| 4. Đo ba cách cài hàng đợi | Không có | Bảng thời gian với `n = 20000, 40000, 80000` và dòng báo bộ nhớ `80000` phần tử | Không có |
| 5. Thoát | Không có | `MoMo cảm ơn bạn!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `queue = make_queue()` với 4 yêu cầu mẫu (`YC00001` đến `YC00004`).
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: duyệt `queue.requests` in từng yêu cầu và tổng số đang chờ.
   - Nếu `choice == "2"`: đọc SĐT, số tiền; gọi `submit(queue, phone, amount)`, bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc `k_text`; gọi `process(queue, k_text)` (lấy từng yêu cầu bằng `popleft`), bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: gọi `bench_drain((20000, 40000, 80000))` và `memory_report(80000)` rồi in bảng kết quả.
   - Nếu `choice == "5"`: in `MoMo cảm ơn bạn!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | $O(n)$ | $O(n^2)$ |
| LinkedQueue | $O(1)$ | $O(n)$ |
| deque.popleft | $O(1)$ | $O(n)$ |

Phiên bản Python, máy đo: Python 3.14.2 (Windows)

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 458.9 | 2.0 | 0.5 |
| 40.000 | 1667.4 | 4.3 | 1.0 |
| 80.000 | 6059.7 | 16.6 | 4.1 |

Nhận xét khi `n` gấp đôi:
- `list.pop(0)` tăng khoảng 3.63 lần mỗi lần nhân đôi `n` (tiệm cận quy luật bậc hai $2^2 = 4$ của $O(n^2)$).
- `LinkedQueue` và `deque.popleft` tăng khoảng 2 đến 4 lần tùy dao động hệ thống/GC nhưng thời gian tuyệt đối chỉ vài mili-giây (nhanh hơn `list.pop(0)` hàng trăm đến hàng nghìn lần ở `n = 80.000`).

## 4. Bộ nhớ

- Kết quả `sys.getsizeof` với `80.000` phần tử trên máy đo: `list` chiếm `640056 byte`, `deque` chiếm `660760 byte`.
- `deque` chỉ tốn thêm khoảng 20 KB (~3.2%) so với `list` vì lưu theo các khối (block) liên kết hai chiều thay vì một mảng liên tục duy nhất, đổi lại thao tác `popleft()` đạt $O(1)$.

## 5. Kết luận

- So sánh `LinkedQueue` tự cài và `collections.deque`:
  - **Tốc độ**: Cả hai đều $O(1)$ cho `enqueue`/`dequeue`, nhưng `deque` được cài đặt bằng C nên nhanh hơn `LinkedQueue` viết bằng Python khoảng 4 lần.
  - **Bộ nhớ**: `LinkedQueue` phải cấp phát một đối tượng `Node` Python riêng cho mỗi phần tử (rất tốn RAM), trong khi `deque` gom nhiều con trỏ vào các khối mảng C nên tiết kiệm bộ nhớ hơn nhiều.
  - **Công sức bảo trì**: `collections.deque` có sẵn trong thư viện chuẩn Python, ổn định và không cần tự viết hay bảo trì code node/con trỏ.
- **Kết luận cho MoMo**: Sử dụng `collections.deque` cho hệ thống hàng đợi thanh toán vì vừa đạt tốc độ $O(1)$ cao nhất, vừa tiết kiệm bộ nhớ hơn `LinkedQueue` tự cài và dễ bảo trì.
