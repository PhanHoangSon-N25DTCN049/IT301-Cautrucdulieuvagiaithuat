# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê gần nhất | Số giao dịch `k` (`int`, >= 1) | In `k` giao dịch gần nhất (mới nhất trước) dạng `<mã> \| <nội dung> \| <+/-tiền>` | `k > len(txs)`: in toàn bộ lịch sử. Lịch sử rỗng: không in dòng giao dịch nào. Nhập `k <= 0` hoặc không phải số nguyên: `Lỗi: Số giao dịch phải là số nguyên dương` |
| 2. Ghi giao dịch | Nội dung (`str` khác rỗng) và số tiền (`str` số nguyên khác 0, có thể có `+`/`-`) | Thêm `[mã, nội dung, số tiền]` vào cuối, in `Đã ghi <MÃ>: <+/-tiền>.` | Nội dung rỗng/chỉ khoảng trắng: `Lỗi: Nội dung không được để trống`. Tiền là `0`, `-0`, `1.5`, chữ, rỗng, chỉ dấu `-`: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| 3. Quan sát dung lượng list | Số phần tử `n` (`int`, 1–100) | Bảng `số phần tử \| getsizeof (byte)` tại mốc `0` và mỗi lần dung lượng bộ nhớ của list thay đổi | `n` ngoài 1–100 hoặc không phải số nguyên: `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| 4. Đo bản cũ và bản mới | Không nhập thêm (chọn `4`) | Bảng `n \| insert(0) (ms) \| đọc từ cuối (ms)` cho `n = 20000, 40000, 80000` | Không có bẫy nhập liệu; chạy tự động trên dữ liệu giả lập |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: `Cảm ơn quý khách đã sử dụng MB Bank!` và thoát | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử mẫu `txs = make_txs()` (5 giao dịch `MB001`..`MB005`).
2. Vòng lặp menu chính:
   - Gọi `show_menu()` và đọc `choice`.
   - `1`: đọc `k`, kiểm tra số nguyên dương; gọi `latest_first(txs, k)` (đọc lùi từ `len(txs) - 1` bằng `append`) rồi in từng giao dịch.
   - `2`: đọc nội dung và số tiền, gọi `add_tx(txs, content, amount_text)` trong `try ... except ValueError`.
   - `3`: đọc `n` trong `[1, 100]`, gọi `capacity_steps(n)` và in bảng các mốc đổi dung lượng.
   - `4`: gọi `benchmark(SIZES)` đo `statement_slow` và `latest_first` bằng `timeit`, in bảng so sánh theo ms.
   - `5`: in lời cảm ơn và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. insert(0) và đọc từ cuối

- **Số phần tử bị dịch của `statement_slow`:** Ở lần chèn thứ $i$ ($i = 0, 1, \dots, n - 1$), list kết quả đang có $i$ phần tử và `insert(0, tx)` phải dịch toàn bộ $i$ phần tử đó sang phải 1 ô. Tổng số lượt dịch là:
  $$\sum_{i=0}^{n-1} i = \frac{n(n - 1)}{2}$$
  Với $n = 80.000$, tổng số lượt dịch lên tới gần $3,2 \times 10^9$.
- **Big-O hai cách:**
  - `statement_slow` (`insert(0, ...)`): thời gian $O(n^2)$, bộ nhớ phụ $O(n)$.
  - `latest_first` (đọc theo chỉ số từ cuối + `append`): thời gian $O(k)$ (khi lấy toàn bộ $n$ giao dịch là $O(n)$), bộ nhớ phụ $O(k)$.

Phiên bản Python, máy đo: **Python 3.14.2, Windows 11 (AMD64)**.

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 41.3 | 0.55 |
| 40.000 | 168.2 | 1.01 |
| 80.000 | 668.9 | 3.35 |

Nhận xét khi `n` gấp đôi:

- Với `insert(0)`: từ 20.000 lên 40.000 tăng **4.07 lần** (`168.2 / 41.3`), từ 40.000 lên 80.000 tăng **3.98 lần** (`668.9 / 168.2`) — khớp chính xác với bậc $O(n^2)$ ($2^2 = 4$).
- Với đọc từ cuối (`latest_first`): thời gian chỉ vài mili-giây và tăng xấp xỉ tuyến tính theo $O(n)$ (từ 20.000 lên 40.000 tăng ~1.84 lần; từ 40.000 lên 80.000 tăng ~3.31 lần do kích thước nhỏ chịu ảnh hưởng nhiễu nền/cache, nhưng nhanh hơn bản cũ khoảng **200 lần** ở $n = 80.000$).

## 4. Mốc dung lượng list (n = 40)

Đo thực tế trên máy (Python 3.14.2, 64-bit, mỗi con trỏ tham chiếu chiếm 8 byte):

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | (mốc ban đầu, 0 ô) |
| 1 | 88 | +32 byte (+4 ô) |
| 5 | 120 | +32 byte (+4 ô) |
| 9 | 184 | +64 byte (+8 ô) |
| 17 | 248 | +64 byte (+8 ô) |
| 25 | 312 | +64 byte (+8 ô) |
| 33 | 376 | +64 byte (+8 ô) |

Các mốc đổi dung lượng xảy ra tại `n = 1, 5, 9, 17, 25, 33` (tương ứng sức chứa cấp phát nhảy qua `0 -> 4 -> 8 -> 16 -> 24 -> 32 -> 40` ô).

Vì sao `append` tính trung bình vẫn nhanh: Khi vùng nhớ đầy, Python không chỉ cấp thêm đúng 1 ô mà **cấp dư theo tỉ lệ** (over-allocation: với list lớn tăng khoảng $1/8$ kích thước hiện tại, công thức trong CPython là `new_allocated = newsize + (newsize >> 3) + 6` rồi làm tròn). Nhờ phần dung lượng dư này, sau một lần sao chép tốn $O(k)$, rất nhiều lệnh `append` tiếp theo chỉ cần ghi trực tiếp vào ô trống sẵn có trong $O(1)$ mà không cần cấp phát lại. Khi phân bổ (khấu hao) chi phí sao chép cho toàn bộ chuỗi $n$ lần `append`, tổng chi phí là $O(n)$, nên chi phí trung bình (amortized) mỗi lần `append` vẫn là **$O(1)$**.
