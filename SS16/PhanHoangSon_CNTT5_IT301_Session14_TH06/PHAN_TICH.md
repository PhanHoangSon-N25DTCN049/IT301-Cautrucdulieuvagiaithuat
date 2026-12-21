# Phân tích và thiết kế: giỏ hàng Hasaki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | Không có | `<SKU1> x<SL1>, <SKU2> x<SL2>` (hoặc `Giỏ hàng trống.` nếu rỗng) | Giỏ rỗng in `Giỏ hàng trống.` |
| 2. Thêm sản phẩm | `text` (`str`: dạng `SKU xSỐ`, SKU 4–10 ký tự chữ/số, số lượng 1–50) | `Giỏ có <SKU> x<tổng>.` (cộng dồn nếu trùng, giữ vị trí cũ) | Sai định dạng -> `Lỗi: Dòng sản phẩm sai dạng: <dòng>`; tổng sau khi cộng > 50 -> `Lỗi: Mỗi sản phẩm tối đa 50 cái: <SKU>` |
| 3. Bỏ sản phẩm | `sku_text` (`str`: mã SKU) | `Đã bỏ <số lượng> sản phẩm.` | Không có trong giỏ -> `Lỗi: Giỏ không có <SKU>` |
| 4. Dán nhiều dòng từ bảng tính | `pasted` (`str`: nhiều dòng cách nhau dấu `;`) | `Đã gộp <số dòng> dòng. Giỏ có <số sản phẩm> sản phẩm.` | Có bất kỳ dòng nào sai dạng hoặc vượt quá 50 -> báo lỗi tương ứng và **giỏ giữ nguyên không đổi** |
| 5. Đo bộ nhớ list, set, dict | Không có | Bảng `n | list (byte) | set (byte) | dict (byte)` cho `n = 1000, 10000, 100000` | Không có |
| 6. Thoát | Không có | `Đã lưu giỏ hàng. Tạm biệt!` | Lựa chọn ngoài 1-6 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo giỏ hàng mẫu `cart = {"SRM0101": 2, "TONER22": 1}`.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 6 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Chức năng 1: nối các cặp `SKU xSL` trong `cart` để in.
   - Chức năng 2: đọc dòng sản phẩm, gọi `add_item(cart, line)` (kiểm tra cú pháp bằng `parse_line`, kiểm tra trần 50, cộng dồn vào `cart`).
   - Chức năng 3: đọc SKU, gọi `remove_item(cart, sku_text)` xóa khỏi `cart`.
   - Chức năng 4: đọc chuỗi nhiều dòng, gọi `merge_lines(cart, pasted)` kiểm tra toàn bộ các dòng và giới hạn 50 trước khi cập nhật `cart`.
   - Chức năng 5: gọi `memory_report((1000, 10000, 100000))` và in bảng.
   - Chức năng 6: in `Đã lưu giỏ hàng. Tạm biệt!` và `break`.
   - Mọi `ValueError` được bắt để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Số đo bộ nhớ trên máy của bạn

(Đo trên Python 3.14.2, Windows)

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

## 4. Dict so với list các cặp

- **`dict` (`SKU -> số lượng`)**:
  - Mỗi lần thêm sản phẩm tra cứu `sku in cart` (hoặc `cart.get(sku, 0)`) mất $O(1)$ trung bình nhờ bảng băm.
  - Từ Python 3.7 trở lên, `dict` lưu thứ tự chèn khóa vào một mảng đặc (compact array) đi kèm bảng chỉ số băm, nên khi cập nhật giá trị của khóa đã có, khóa vẫn giữ nguyên vị trí thêm lần đầu.
- **`list` các cặp `[(SKU, số lượng), ...]`**:
  - Mỗi lần thêm phải duyệt từ đầu để kiểm tra SKU đã tồn tại hay chưa, tốn $O(n)$ với $n$ là số sản phẩm trong giỏ. Với giỏ sỉ 20.000 sản phẩm và 100.000 lần thêm, chi phí lên tới hàng tỉ phép so sánh.

## 5. Đánh đổi bộ nhớ và tốc độ

- Qua số đo ở mục 3, `set` tốn bộ nhớ gấp khoảng **3.72 – 6.16 lần** `list`, còn `dict` tốn gấp khoảng **2.44 – 4.80 lần** `list` (do bảng băm phải chừa các ô trống để giữ hệ số tải thấp, tránh đụng độ).
- Với `100.000` sản phẩm, `dict` chỉ tốn thêm khoảng $3.84\text{ MB} - 0.80\text{ MB} \approx 3.04\text{ MB}$ RAM, nhưng đổi lại tốc độ gộp trùng từ $O(n^2)$ (mất nhiều giây) xuống còn $O(n)$ (dưới 0,1 giây). Việc đánh đổi vài megabyte bộ nhớ để lấy tốc độ $O(1)$ cho mỗi thao tác thêm/xóa là hoàn toàn xứng đáng cho hệ thống giỏ hàng Hasaki.
