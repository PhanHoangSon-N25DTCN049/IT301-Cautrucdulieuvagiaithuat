# Phân tích và thiết kế: đối soát chuyến và thanh toán

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `reconcile` | `trips`: `list[str]`, `payments`: `list[tuple[str, int]]` | `dict` gồm 3 khóa `"chua_thanh_toan"`, `"khong_co_chuyen"`, `"thanh_toan_trung"`, mỗi giá trị là `list[str]` đã chuẩn hoá và đúng thứ tự xuất hiện lần đầu | Bẫy 1 (chuyến lặp): chỉ tính 1 lần; Bẫy 2 (thanh toán trùng >= 2 lần): chỉ xuất hiện 1 lần trong `"thanh_toan_trung"`, nếu không có chuyến vẫn vào cả `"khong_co_chuyen"`; Bẫy 3 (khác chữ hoa/thường/khoảng trắng): chuẩn hoá bằng `normalize` để khớp nhau; Bẫy 4 (rỗng): trả `[]` ở các danh sách tương ứng; Bẫy 5 (200.000 dòng): hoàn thành dưới 2 giây |
| `report` | `result`: `dict` trả về từ `reconcile` | `list[str]` gồm 3 dòng báo cáo theo thứ tự | Danh sách rỗng in `"không có"`, ví dụ `"Chưa thanh toán (0): không có"` |

## 2. Chạy tay reconcile của kịch bản

| Bước | Cấu trúc phụ 1 (`trip_set`) | Cấu trúc phụ 2 (`trip_order`) | Cấu trúc phụ 3 (`payment_counts`) |
|---|---|---|---|
| Sau khi duyệt xong `trips` | `{"CX0001", "CX0002", "CX0003", "CX0004", "CX0005"}` | `["CX0001", "CX0002", "CX0003", "CX0004", "CX0005"]` | `{}` |
| Sau khi duyệt xong `payments` | `{"CX0001", "CX0002", "CX0003", "CX0004", "CX0005"}` | `["CX0001", "CX0002", "CX0003", "CX0004", "CX0005"]` | `{"CX0001": 3, "CX0003": 1, "CX0009": 2, "CX0005": 1}` |

Kết quả tạo ra từ các cấu trúc phụ:
- `"chua_thanh_toan"`: `["CX0002", "CX0004"]`
- `"khong_co_chuyen"`: `["CX0009"]`
- `"thanh_toan_trung"`: `["CX0001", "CX0009"]`

## 3. Thiết kế cấu trúc phụ

- `trip_set` (`set`): lưu các mã chuyến đã chuẩn hoá để kiểm tra mã đã xuất hiện hay chưa và tra cứu `"có chuyến không"` trong $O(1)$ trung bình.
- `trip_order` (`list`): lưu các mã chuyến duy nhất theo đúng thứ tự xuất hiện lần đầu trong `trips` (vì `set` không giữ thứ tự).
- `payment_counts` (`dict`): ánh xạ `mã chuyến chuẩn hoá -> số lần thanh toán`. Trong Python 3.7+, `dict` vừa tra cứu $O(1)$ trung bình vừa giữ nguyên thứ tự chèn khóa lần đầu trong `payments`.

## 4. Vì sao không dùng list(set(...))

- `set` trong Python là bảng băm không đảm bảo thứ tự chèn ban đầu; mỗi lần chạy hoặc mỗi hàm băm khác nhau có thể cho thứ tự phần tử khác nhau.
- Ví dụ: với `chua_thanh_toan` gồm `CX0002` xuất hiện trước `CX0004`, `list({"CX0002", "CX0004"})` có thể trả về `["CX0004", "CX0002"]`, làm sai thứ tự thời gian xử lý của các nhóm nghiệp vụ.

## 5. Chi phí nếu tra trên list

- Nếu kiểm tra `"có thanh toán không"` bằng toán tử `in` trên `list` 200.000 phần tử, mỗi lần tra tốn trung bình khoảng $100.000$ (tối đa $200.000$) phép so sánh.
- Với $200.000$ chuyến cần kiểm tra, tổng số phép so sánh lên tới khoảng $200.000 \times 200.000 = 4 \times 10^{10}$ (tệ nhất) hoặc $2 \times 10^{10}$ (trung bình), mất hàng chục giây đến hàng phút (vượt xa giới hạn 2 giây).

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Kịch bản mẫu (`TRIPS`, `PAYMENTS`) | `chua_thanh_toan=['CX0002', 'CX0004']`, `khong_co_chuyen=['CX0009']`, `thanh_toan_trung=['CX0001', 'CX0009']` | Khớp hoàn toàn |
| Chuyến gửi lại (`["CX1", "CX1", "CX1"]`, `[]`) | `chua_thanh_toan=['CX1']`, 2 danh sách kia `[]` | Khớp hoàn toàn |
| Thanh toán trùng 3 lần & không chuyến (`["CX1"]`, `[("CX1", 10)*3, ("CX9", 20)*2]`) | `chua_thanh_toan=[]`, `khong_co_chuyen=['CX9']`, `thanh_toan_trung=['CX1', 'CX9']` | Khớp hoàn toàn |
| Mã khác kiểu (`[" cx0003 "]`, `[("CX0003", 50000)]`) | Cả 3 danh sách đều `[]` | Khớp hoàn toàn |
| Rỗng cả hai (`[]`, `[]`) | Cả 3 danh sách đều `[]` | Khớp hoàn toàn |
| Chỉ có thanh toán (`[]`, `[("CX7", 1000)]`) | `khong_co_chuyen=['CX7']`, 2 danh sách kia `[]` | Khớp hoàn toàn |
| Ngày lớn 200.000 chuyến & 200.000 thanh toán | Xong trong < 2 giây; 1000 chưa thanh toán, 1000 không có chuyến, 0 trùng | Đạt (< 0.25 giây) |

## 7. Độ phức tạp

Gọi $N$ là độ dài `trips`, $M$ là độ dài `payments`.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `normalize` | $O(L)$ với $L$ là độ dài chuỗi mã chuyến | $O(L)$ cho chuỗi mới sau `strip().upper()` |
| `reconcile` | $O(N + M)$ trung bình (duyệt `trips` 1 lần, `payments` 1 lần, các phép tra cứu `set`/`dict` đều $O(1)$ trung bình) | $O(N + M)$ cho `trip_set`, `trip_order`, `payment_counts` và 3 danh sách kết quả |
| `report` | $O(K)$ với $K \le N + M$ là tổng số phần tử trong 3 danh sách kết quả | $O(K)$ cho 3 chuỗi báo cáo |
