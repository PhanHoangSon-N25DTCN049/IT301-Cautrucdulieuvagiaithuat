# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

Mỗi đơn là list `[mã_đơn, tên_món, số_ly]`; sổ được lưu theo thứ tự thời gian,
đơn cũ trước đơn mới. `DRINKS` là thực đơn có sẵn.

| Chức năng | Input | Output thường | Trường hợp biên / lỗi |
|---|---|---|---|
| `report_fast(orders, top)` | List đơn và số đơn gần nhất cần lấy | Tuple `(tổng_ly, số_món_khác_nhau, món_bán_nhiều_nhất, số_ly_món_đó, mã_top_đơn_mới_nhất_trước)` | `top = 0` cho list mã rỗng; top lớn hơn số đơn trả về tất cả mã theo thứ tự mới nhất trước; sổ rỗng trả `(0, 0, None, 0, [])`. Nếu hai món bằng số ly, chọn món xuất hiện trước trong sổ. Không sửa sổ. |
| `next_code(orders)` | Sổ đơn | Mã theo số đơn hiện có cộng một, định dạng `TCH` và bốn chữ số | Sổ 6 đơn cho `TCH0007`. |
| `add_order(orders, drink_text, cups_text)` | Sổ, số thứ tự món dạng chuỗi, số ly dạng chuỗi | Thêm và trả đơn mới | Món sai báo `Món phải là số từ 1 đến 5`; số ly sai báo `Số ly phải là số nguyên từ 1 đến 20`. Sổ không đổi khi lỗi. |
| `find_order(orders, code)` | Sổ và mã đơn | Trả đơn tìm thấy, không phân biệt hoa thường | Không có mã trả `None`; khoảng trắng đầu/cuối trong mã nhập được bỏ qua. |
| `benchmark(sizes, number)` | Các kích thước sổ và số lần đo | List `(n, ms_bản_cũ, ms_bản_mới)`, trung bình thời gian mỗi lần chạy | Dùng cùng sổ giả lập và `top = 3` để đo hai bản. |
| Ghi đơn | Số thứ tự món 1-5 và số ly 1-20 | In mã mới, số ly và tên món | Thông báo lỗi có tiền tố `Lỗi:`; tiếp tục dùng menu. |
| Báo cáo cuối ca | Không có tham số nhập | In tổng ly, số món, món bán nhiều nhất và 3 mã mới nhất | Sổ rỗng in `Ca này chưa có đơn nào.` |
| Tra cứu đơn | Mã cần tra | In mã, số ly và tên món | Không có mã in `Không tìm thấy đơn.` |
| Menu / thoát | Lựa chọn 1-5 | Thực hiện chức năng hoặc kết thúc | Lựa chọn khác in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; thoát in `Đã chốt ca. Hẹn gặp lại!`. |

## 2. Luồng chương trình

1. Tạo bản sao sổ mẫu, in menu và nhận lựa chọn.
2. Với ghi đơn, in thực đơn, đọc cả số món lẫn số ly, kiểm tra dữ liệu trước
   khi thêm đơn; lỗi được báo mà không kết thúc chương trình.
3. Với báo cáo, gọi `report_fast(orders, 3)`; với tra cứu, gọi `find_order`.
4. Chức năng đo gọi `benchmark` trên n = 5.000, 10.000 và 20.000.
5. Lặp lại menu đến khi chọn thoát.

## 3. Phân tích các đoạn của `report_slow`

Ký hiệu n là số đơn và d là số món khác nhau trong sổ.

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Độ phức tạp |
|---|---|---|---|---|
| Tạo `drinks` | Kiểm tra món đã có chưa, thêm món mới | `in` trên list và `drinks + [món]` sao chép list | Có thể dò và sao chép O(d) cho mỗi đơn: O(n*d) | O(n*d), trường hợp d=n là O(n²) |
| Tính ly cho từng món | Với mỗi món, quét toàn bộ sổ để cộng số ly | Duyệt list đơn d lần | n*d lần kiểm tra | O(n*d) |
| Tính tổng ly | Cộng số ly từng đơn | Một lượt duyệt | n | O(n) |
| Tạo danh sách đơn gần nhất | Chèn mã mỗi đơn vào đầu list | `insert(0, ...)` phải dời các phần tử hiện có | Tổng số phần tử phải dời xấp xỉ n(n-1)/2 | O(n²) |
| Cắt còn top mã | Bỏ phần tử cuối cho đến khi đủ top | `pop()` cuối list | Tối đa n lần | O(n) |

Tổng thời gian là O(n² + n*d), worst case O(n²) vì d không lớn hơn n. Trong
dữ liệu bài cho, d = 30; khi n lớn, chèn từng mã vào đầu list vẫn làm tăng
theo bậc hai và là đoạn gây chậm chính. Bộ nhớ phụ ở thời điểm cao nhất là
O(n + d), do hai list `drinks` và `recent`.

## 4. Thiết kế `report_fast`

- Duyệt sổ một lần, cộng tổng số ly và lưu các món theo thứ tự gặp đầu tiên
  trong hai list song song: `drinks` và tổng ly tương ứng. Tìm món bằng cách
  dò list món, không dùng `dict` hay `set`.
- Duyệt list tổng ly để tìm giá trị lớn nhất. Chỉ cập nhật khi số ly **lớn
  hơn** giá trị tốt nhất hiện tại; do thứ tự món là thứ tự gặp đầu tiên, khi
  bằng nhau món xuất hiện trước được giữ lại.
- Nếu `top > 0`, lấy lát cắt cuối sổ rồi duyệt ngược để tạo list mã đơn gần
  nhất theo thứ tự mới nhất trước. Nếu `top <= 0`, trả list rỗng. Không chỉnh
  sửa list đầu vào.
- Với n đơn, d món và t = min(n, max(top, 0)), thời gian là O(n*d + t + d),
  bộ nhớ phụ O(d + t). Dữ liệu giả lập có 30 món, nên d bị chặn bởi 30 và
  phần tổng hợp là O(n); phần lấy mã gần nhất là O(t). Bản cũ vẫn được giữ
  nguyên làm đối chứng.

### Input / Output mẫu và edge cases

```text
report_fast(make_orders(), 3)
-> (11, 4, "Trà đào cam sả", 4, ["TCH0006", "TCH0005", "TCH0004"])

report_fast([], 3)
-> (0, 0, None, 0, [])

report_fast(make_orders(), 0)
-> cùng báo cáo tổng hợp, list mã gần nhất là []
```

`add_order` kiểm tra món và số ly trước khi thêm. `find_order` so sánh mã đã
chuẩn hóa bằng `casefold()` nên `tch0003` tìm được `TCH0003`. Chương trình
chính định dạng kết quả và bắt `ValueError` để menu vẫn tiếp tục khi nhập sai.

## 5. Big-O và đo thời gian

| Bản | Thời gian tổng quát | Với sổ giả lập 30 món | Bộ nhớ phụ |
|---|---:|---:|---:|
| `report_slow` | O(n² + n*d), worst case O(n²) | O(n²) do `insert(0, ...)` | O(n + d) |
| `report_fast` | O(n*d + t + d), t = min(n, max(top, 0)) | O(n + t) vì d <= 30 | O(d + t) |

Đo bằng `timeit` trên Python **3.14.2 (64-bit)**, **Windows 11 Home Single
Language**, CPU **Intel Core i5-12450HX**. Mỗi hàm chạy một lần cho mỗi n;
thời gian tính bằng mili giây. Số đo có thể thay đổi theo máy và tải hệ thống.

| n | Bản cũ (ms) | Bản mới (ms) |
|---:|---:|---:|
| 5.000 | 7.760 | 4.064 |
| 10.000 | 21.488 | 9.159 |
| 20.000 | 69.082 | 17.858 |

Bản mới chạy nhanh hơn ở cả ba kích thước và đạt giới hạn 200.000 đơn trong
bộ kiểm tra. Tốc độ thực tế còn phụ thuộc hằng số thời gian của việc dò list
30 món; độ phức tạp trên n tăng tuyến tính khi số món giữ cố định.

## Nghiên cứu mở rộng: đo thời gian đáng tin cậy

`time.perf_counter()` là đồng hồ độ phân giải cao dành cho đo thời lượng; nên
lấy hiệu giữa thời điểm bắt đầu và kết thúc thay vì dùng đồng hồ lịch.
Đo riêng lẻ 20 lần cho thấy biến động giữa các lần chạy do lịch CPU, tiến
trình nền, cache và cấp phát bộ nhớ. Giá trị nhỏ nhất gần với thời gian chạy
khi ít bị gián đoạn; trung vị ít nhạy với một vài lần chạy bất thường; giá
trị lớn nhất thể hiện mức độ nhiễu quan sát được.

`timeit.repeat(repeat=5, number=10)` trả về năm tổng thời gian, mỗi tổng gồm
10 lần gọi. Script chia mỗi tổng cho 10 để so sánh thời gian trung bình một
lần chạy. `timeit` dùng `perf_counter` làm đồng hồ mặc định và tạm tắt
garbage collection trong khi đo theo mặc định, giúp các lượt độc lập dễ so
sánh hơn nhưng không tính chi phí GC nếu GC ảnh hưởng đáng kể đến ứng dụng.
Với kết quả `repeat`, tài liệu Python lưu ý thời gian nhỏ nhất thường gần
mức chạy ít bị tiến trình khác làm gián đoạn; ở đây cũng báo cáo trung vị và
cực trị để quan sát độ phân tán theo yêu cầu.

Đo trên 50.000 đơn, Python 3.14.2, cùng máy nêu trên:

| Cách đo `report_fast` | Nhỏ nhất (ms/lần) | Lớn nhất (ms/lần) | Trung vị (ms/lần) |
|---|---:|---:|---:|
| 20 lần `perf_counter` độc lập | 43.680 | 49.409 | 45.910 |
| `timeit.repeat`: 5 lượt, 10 lần/lượt | 45.149 | 47.654 | 47.156 |

Hai nhóm không trùng hoàn toàn vì cách đo và trạng thái máy khác nhau giữa
các lượt; mỗi lần gọi còn tạo các list tạm. `timeit` lấy trung bình của 10
lần cho mỗi lượt nên làm mượt một phần nhiễu ngắn hạn, trong khi mỗi phép đo
`perf_counter` ghi một lần chạy riêng.

### Nguồn

1. Python Software Foundation, [`time.perf_counter`](https://docs.python.org/3/library/time.html#time.perf_counter).
2. Python Software Foundation, [`timeit` và `timeit.repeat`](https://docs.python.org/3/library/timeit.html).
