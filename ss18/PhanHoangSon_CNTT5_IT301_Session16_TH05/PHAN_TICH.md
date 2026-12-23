# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | `sub` (`str`: `"1"` Selection, `"2"` Bubble, `"3"` Insertion) | Từng dòng `<mã> | <tên> | <giá> nghìn` và `Số phép so sánh: <k>` | Chọn ngoài 1-3 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`; cùng giá thì xếp mã nhỏ hơn trước; không làm đổi danh sách gốc |
| 2. Thêm sản phẩm | `code`, `name`, `price_text` (`int` 10–100000) | `Đã thêm <MÃ>` | Mã sai -> `Lỗi: Mã phải có dạng DMX và 3 chữ số`; mã trùng -> `Lỗi: Mã đã có: <MÃ>`; tên trống -> `Lỗi: Tên sản phẩm không được để trống`; giá sai/ngoài khoảng -> `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian ba thuật toán | Không có | Bảng `n | selection (ms) | bubble (ms) | insertion (ms)` cho `n = 500, 1000, 2000` | Dựng dữ liệu ngẫu nhiên ngoài phần bấm giờ; mỗi thuật toán xếp trên bản chép |
| 4. Thoát | Không có | `Tạm biệt!` | Lựa chọn ngoài 1-4 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `products = make_products()` gồm 5 sản phẩm mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 4 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Chức năng 1: in menu phụ 3 thuật toán, đọc `sub`; gọi `sort_products(products, alg)` trên bản sao rồi in danh sách và số phép so sánh.
   - Chức năng 2: đọc mã, tên, giá; gọi `add_product(...)`.
   - Chức năng 3: gọi `bench((500, 1000, 2000))` và in bảng kết quả.
   - Chức năng 4: in `Tạm biệt!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu ban đầu (giá, mã): `[DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190)]`

- **Selection sort**: luôn duyệt hết phần còn lại để tìm phần tử nhỏ nhất:
  - `i = 0`: 4 phép so sánh; `i = 1`: 3 phép; `i = 2`: 2 phép; `i = 3`: 1 phép.
  - Tổng: $4 + 3 + 2 + 1 =$ **10** phép so sánh.
- **Bubble sort (có cờ dừng sớm)**:
  - Lượt 1 (`i = 0`): 4 phép so sánh (`DMX104` nổi qua `101`, `107`, `102`), có đổi chỗ (`swapped = True`).
  - Lượt 2 (`i = 1`): 3 phép so sánh (`DMX107` nổi qua `102`), có đổi chỗ (`swapped = True`).
  - Lượt 3 (`i = 2`): 2 phép so sánh, không đổi chỗ (`swapped = False`) -> dừng sớm.
  - Tổng: $4 + 3 + 2 =$ **9** phép so sánh.
- **Insertion sort**:
  - `i = 1` (`DMX101(690)`): so với `104` -> 1 phép.
  - `i = 2` (`DMX107(890)`): so với `104` (đổi), so với `101` (dừng) -> 2 phép.
  - `i = 3` (`DMX102(690)`): so với `104` (đổi), `107` (đổi), `101` (dừng) -> 3 phép.
  - `i = 4` (`DMX110(2190)`): so với `104` (dừng) -> 1 phép.
  - Tổng: $1 + 2 + 3 + 1 =$ **7** phép so sánh.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 17.1 | 18.6 | 6.0 |
| 1000 | 54.7 | 77.5 | 27.6 |
| 2000 | 255.4 | 323.5 | 109.4 |

Phiên bản Python, máy đo: Python 3.14.2, Windows 11.

## 5. Nhận xét

- Khi `n` gấp đôi (từ 500 -> 1000 -> 2000), thời gian của cả ba thuật toán đều tăng khoảng **3.2 – 4.7 lần** (xấp xỉ $2^2 = 4$ lần), phản ánh đúng độ phức tạp $O(n^2)$ trên dữ liệu ngẫu nhiên. Trong đó Insertion sort nhanh nhất (~2–3 lần so với Selection/Bubble sort) vì trung bình chỉ duyệt nửa đoạn đã xếp và không cần hoán đổi hai chiều liên tục.
- **Số phép so sánh là thước đo tốt hơn thời gian** để đánh giá thuật toán vì số phép so sánh là đại lượng bất biến theo cấu trúc thuật toán và dữ liệu đầu vào, không bị ảnh hưởng bởi tốc độ CPU, tải nền của hệ điều hành hay phiên bản trình thông dịch Python.
