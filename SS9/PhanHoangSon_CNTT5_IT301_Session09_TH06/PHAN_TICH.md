# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | Không nhập thêm (chọn `1`) | Danh sách từng lệnh dạng `<mã> \| <tài khoản> \| <tiền>` và dòng `Tổng: <n> lệnh, <tổng tiền>` | Danh sách rỗng in `Tổng: 0 lệnh, 0đ` |
| 2. Nhập lệnh | Tài khoản nhận (`str`, 13 chữ số) và số tiền (`str`, số nguyên từ `10.000` đến `500.000.000`) | Tạo mã `LCxxxx` tăng dần không dùng lại, thêm vào `tail`, in `Đã nhập <mã>: <tiền>. Còn <size> lệnh chờ.` | Tài khoản không đủ 13 chữ số hoặc chứa ký tự khác số: `Lỗi: Số tài khoản phải gồm 13 chữ số`. Số tiền ngoài khoảng, thập phân, âm hoặc rỗng: `Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| 3. Xử lý lệnh | Số lệnh cần xử lý `k` (`str`, số nguyên dương) | Lấy tối đa `min(k, size)` lệnh từ `head`, in từng dòng `Đã xử lý <mã>: <tiền>` và `Còn <size> lệnh chờ.` | `k` không phải số nguyên dương (`0`, `-1`, `x`): `Lỗi: Số lệnh phải là số nguyên dương`. Không còn lệnh chờ: `Lỗi: Không có lệnh chờ xử lý` |
| 4. Đo so sánh với list | Không nhập thêm (chọn `4`) | Bảng thời gian (ms) lấy hết `10000`, `20000`, `40000` phần tử bằng `pop(0)` và `remove_first`, kèm dòng `Bộ nhớ mỗi phần tử: list <x> byte, node <y> byte` | Dựng dữ liệu nằm ngoài đoạn bấm giờ; số byte đo trực tiếp bằng `sys.getsizeof` trên máy chạy |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: in `Agribank cảm ơn quý khách!` và kết thúc | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ mẫu `line = make_line()` gồm 4 lệnh (`LC0001` đến `LC0004`, `issued = 4`, `size = 4`).
2. Lặp vô hạn cho đến khi người dùng chọn `5`:
   - In menu bằng `show_menu()` và đọc `choice`.
   - `choice == "1"`: duyệt từ `line.head` in từng lệnh, sau đó in `Tổng: <size> lệnh, <money(pending_total(line))>`.
   - `choice == "2"`: đọc tài khoản nhận và số tiền, gọi `submit(line, account_text, amount_text)` trong `try ... except ValueError`; thành công in `Đã nhập <mã>: <tiền>. Còn <size> lệnh chờ.`, lỗi in `Lỗi: <thông báo>`.
   - `choice == "3"`: đọc số lệnh `k`, gọi `process(line, k_text)` trong `try ... except ValueError`; duyệt kết quả in từng lệnh đã xử lý và số lệnh còn lại; lỗi in `Lỗi: <thông báo>`.
   - `choice == "4"`: gọi `bench_drain((10000, 20000, 40000))` in bảng so sánh thời gian, sau đó gọi `memory_per_item()` in bộ nhớ mỗi phần tử.
   - `choice == "5"`: in `Agribank cảm ơn quý khách!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | $O(n)$ (`pop(0)`) | $O(1)$ (`remove_first`) | `list` lưu các tham chiếu liên tiếp trong mảng động nên xóa ở chỉ số `0` phải dịch trái toàn bộ $n - 1$ phần tử còn lại; danh sách liên kết chỉ gán `head = head.next` |
| Lấy hết n phần tử | $O(n^2)$ | $O(n)$ | Tổng số bước dịch của `pop(0)` là $(n - 1) + (n - 2) + \dots + 1 = \frac{n(n-1)}{2} = O(n^2)$; với `remove_first` là $n$ lần $O(1)$ nên $O(n)$ |

Phiên bản Python, máy đo: Python 3.14.2, Windows 11 (AMD64).

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 106.0 | 1.0 |
| 20.000 | 342.5 | 2.2 |
| 40.000 | 1492.7 | 4.7 |

Nhận xét tốc độ tăng khi $n$ gấp đôi:
- Cột `pop(0)`: từ 10.000 lên 20.000 tăng ~3,2 lần; từ 20.000 lên 40.000 tăng ~4,4 lần — khớp với quy luật bậc hai $O(n^2)$ (khi $n$ tăng 2 lần, thời gian tăng khoảng 4 lần).
- Cột `remove_first`: từ 10.000 lên 20.000 tăng ~2,2 lần; từ 20.000 lên 40.000 tăng ~2,1 lần — khớp với quy luật tuyến tính $O(n)$ (khi $n$ tăng 2 lần, thời gian tăng khoảng 2 lần).

## 4. Bộ nhớ

Số đo trên máy (Python 3.14.2, 64-bit):
- Mỗi ô trong `list`: **8 byte** (chỉ lưu đúng 1 con trỏ tham chiếu tới đối tượng giá trị).
- Mỗi `Node`: **136 byte** (`sys.getsizeof(Node(0)) + sys.getsizeof(Node(0).__dict__)`).

Lý do `Node` tốn bộ nhớ hơn ô `list`:
- Mỗi `Node` là một đối tượng Python riêng biệt nên mang phần đầu đối tượng (reference count, con trỏ kiểu lớp) và một bảng băm thuộc tính `__dict__` để lưu `value` và `next`, trong khi một ô `list` chỉ là một khe con trỏ 8 byte trong mảng liên tục.

Tính chênh lệch với 40.000 lệnh:
- Chênh lệch mỗi phần tử: $136 - 8 = 128\text{ byte}$.
- Tổng chênh lệch cho 40.000 lệnh:
$$40.000 \times 128\text{ byte} = 5.120.000\text{ byte} = \frac{5.120.000}{1024} = 5.000\text{ KiB} \approx 4{,}88\text{ MiB}$$

## 5. Kết luận

Với hệ thống xử lý lệnh chuyển tiền cuối ngày của Agribank (quy mô hàng chục nghìn lệnh chờ):
- **Nên dùng danh sách liên kết đơn có `head`, `tail`, `size`** (hoặc cấu trúc hàng đợi $O(1)$ như `collections.deque`) thay vì `list.pop(0)`.
- Ở mức 40.000 lệnh, danh sách liên kết chỉ tốn thêm khoảng **5.000 KiB (~4,88 MiB)** RAM — hoàn toàn không đáng kể trên máy chủ ngân hàng hiện đại — nhưng giảm thời gian lấy hết lệnh từ **~1,5 giây xuống ~4,7 ms** (nhanh hơn hơn 300 lần) và tránh hiện tượng chậm dần theo bậc hai $O(n^2)$ trong các ngày cao điểm.
