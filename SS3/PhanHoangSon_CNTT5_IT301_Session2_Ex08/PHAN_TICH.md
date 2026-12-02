# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

Mỗi voucher là list gồm mã `str` và giá trị `int`, theo dạng
`[mã_voucher, giá_trị_nghìn_đồng]`. Các hàm nghiệp vụ nhận list voucher; chỉ
hàm `issue` thêm một voucher hợp lệ. Hai hàm tìm mã trùng chỉ đọc dữ liệu và
không thay đổi thứ tự hay nội dung lô.

| Chức năng | Input | Output thường | Trường hợp biên / lỗi |
|---|---|---|---|
| `total_value(vouchers)` | List voucher | Tổng giá trị, đơn vị nghìn đồng | Lô rỗng trả `0`. |
| `issue(vouchers, code_text, value_text)` | List voucher, chuỗi mã và giá trị người dùng nhập | Chuẩn hóa mã thành chữ hoa, thêm và trả voucher `[mã, giá trị]`; mã trùng vẫn được chấp nhận | Mã không đúng 8 ký tự chữ/số bắt đầu bằng `LZ` báo `Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`. Giá trị không thuộc 10, 20, 50, 100 báo `Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)`. Khi có lỗi, lô không đổi. |
| `find_duplicates_v1(vouchers)` | List voucher | List bộ `(mã, số_lần)` theo mã tăng dần | Lô rỗng, một voucher hoặc không có mã lặp trả `[]`; mã xuất hiện nhiều lần chỉ có một bộ kết quả, với đúng số lần. Không sửa lô. |
| `find_duplicates_v2(vouchers)` | Như trên | Cùng kết quả với v1, dùng cách làm khác | Cùng xử lý các trường hợp rỗng, mã lặp và không làm đổi lô. |
| `benchmark(sizes, number)` | Các kích thước lô và số lần đo | List `(n, ms_v1, ms_v2)`, thời gian trung bình mỗi lần chạy | Đo từng giải pháp trên bản dữ liệu giả lập cùng kích thước. |
| Xem toàn bộ | Chọn `1` trong menu xem | In từng voucher theo thứ tự phát, tổng số voucher và tổng giá trị | Lô rỗng in `Lô voucher đang trống.` |
| Xem gần nhất | Chọn `2`, nhập số nguyên dương `k` | In tối đa k voucher mới nhất trước | k không phải số nguyên dương in `Lỗi: Số voucher phải là số nguyên dương`. |
| Kiểm tra mã trùng | Chọn giải pháp `1` hoặc `2` | In các mã trùng và số lần theo thứ tự mã tăng dần | Không có mã trùng in `Không có mã trùng.`; menu phụ sai in `Lựa chọn không hợp lệ.` |
| Thoát | Chọn `5` trong menu chính | In `Đã khóa lô voucher. Tạm biệt!` | Lựa chọn chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bản sao lô voucher mẫu.
2. In menu chính và nhận lựa chọn. Tùy chức năng, gọi menu xem lô, kiểm tra
   trùng, benchmark hoặc nhận mã/giá trị để phát thêm voucher.
3. Với dữ liệu nhập sai, in thông báo tương ứng, giữ nguyên lô và quay lại
   menu chính.
4. Khi chọn thoát, in thông báo khóa lô và kết thúc.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1 — đếm bằng danh sách kết quả

Với từng voucher, dò danh sách các mã đã gặp. Nếu mã đã có thì tăng số đếm,
nếu chưa thì thêm mã với số đếm 1. Cuối cùng chỉ giữ các mã có số đếm ít nhất
2 và sắp xếp theo mã. Cách này không dùng bảng băm, nhưng mỗi lần dò có thể
duyệt qua gần như toàn bộ danh sách mã đã gặp.

Minh họa trên lô mẫu:

```text
Voucher: LZ8K2Q1A, LZ3M9P0B, LZ8K2Q1A, LZ7T4R2C,
         LZ3M9P0B, LZ1X5W6D, LZ8K2Q1A
Đếm:     LZ8K2Q1A=3, LZ3M9P0B=2, LZ7T4R2C=1, LZ1X5W6D=1
Kết quả: [(LZ3M9P0B, 2), (LZ8K2Q1A, 3)]
```

Mã giả:

```text
counts = danh sách rỗng
với mỗi voucher:
    tìm mã trong counts
    nếu đã có: tăng số đếm lên 1
    nếu chưa có: thêm (mã, 1)
duplicates = các phần tử trong counts có số đếm >= 2
sắp xếp duplicates theo mã
trả về duplicates
```

Với n voucher và d mã phân biệt, thời gian xấu nhất O(n*d + d log d), do
tìm mã trong danh sách counts; vì d có thể bằng n, độ phức tạp xấu nhất là
O(n²). Bộ nhớ phụ O(d), tối đa O(n).

### Giải pháp 2 — sắp xếp bản sao và gom nhóm

Tạo danh sách mã mới rồi sắp xếp danh sách đó. Các mã giống nhau đứng liền
kề, nên có thể duyệt từng nhóm, đếm số phần tử và thêm một bộ kết quả nếu
nhóm có từ hai mã trở lên. Mỗi nhóm chỉ được thêm một lần sau khi đếm xong,
đảm bảo mã phát ba lần vẫn xuất hiện một lần trong kết quả.

Trên lô mẫu, danh sách mã sau sắp xếp là:

```text
LZ1X5W6D, LZ3M9P0B, LZ3M9P0B, LZ7T4R2C,
LZ8K2Q1A, LZ8K2Q1A, LZ8K2Q1A
```

Gom nhóm cho kết quả `[(LZ3M9P0B, 2), (LZ8K2Q1A, 3)]`.

Mã giả:

```text
codes = sắp xếp danh sách mới gồm mã của từng voucher
duplicates = danh sách rỗng
i = 0
trong khi i < độ dài(codes):
    end = vị trí sau nhóm mã bằng codes[i]
    nếu end - i >= 2: thêm (codes[i], end - i) đúng một lần
    i = end
trả về duplicates
```

Sắp xếp tốn O(n log n), gom nhóm tốn O(n), tổng thời gian O(n log n); danh
sách mã mới dùng O(n) bộ nhớ phụ. Cách làm này được dùng trong kiểm tra 200.000
voucher vì thời gian tăng chậm hơn giải pháp 1 và không sửa lô gốc.

## 4. So sánh

| Tiêu chí | Giải pháp 1: dò danh sách đếm | Giải pháp 2: sắp xếp và gom nhóm |
|---|---|---|
| Tốc độ (Big-O) | O(n²) trong trường hợp xấu | O(n log n) |
| Bộ nhớ phụ | O(d), tối đa O(n) | O(n) |
| Kết quả đo | 9.942 / 40.020 / 175.276 ms | 0.141 / 0.264 / 0.497 ms |
| Độ dễ đọc | Ý tưởng đếm từng mã dễ hình dung; cần dò list để tìm mã đã gặp. | Các bước sắp xếp rồi đếm nhóm rõ ràng; vị trí nhóm liền kề thể hiện trực tiếp số lần. |
| Dễ bảo trì | Cần giữ đúng logic cập nhật số đếm và loại mã chỉ xuất hiện một lần. | Ít trạng thái hơn; điều kiện nhóm có ít nhất hai phần tử xác định rõ đầu ra. |
| Phù hợp lô 200.000 mã | Không phù hợp do có thể cần hàng tỷ phép dò. | Phù hợp hơn; xử lý theo O(n log n), đạt giới hạn thời gian trong kiểm tra. |

Các số đo là mili giây, lấy từ một lần chạy mỗi giải pháp trên từng kích
thước bằng `timeit`. Số liệu phụ thuộc máy và tải hệ thống.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 1.000 | 9.942 | 0.141 |
| 2.000 | 40.020 | 0.264 |
| 4.000 | 175.276 | 0.497 |

Môi trường đo: Python **3.14.2 (64-bit)**, **Windows 11 Home Single
Language**, CPU **Intel Core i5-12450HX**.

**Lựa chọn:** dùng giải pháp 2 cho chức năng kiểm tra mã trùng và benchmark.
Trong phép đo này, v2 nhanh hơn ở cả ba kích thước; khi số lượng gấp bốn
thì thời gian của v2 chỉ tăng khoảng 3.5 lần, trong khi v1 tăng khoảng 17.6
lần. Giải pháp này cũng đáp ứng lô 200.000 voucher trong bài kiểm tra và giữ
nguyên dữ liệu đầu vào.
