# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không có | Danh sách sản phẩm và dòng `Có <n> sản phẩm` | Danh mục giữ nguyên thứ tự `(giá, mã)` |
| 2. Lọc theo giá | `sub` (`1..4`), `low`, `high` hoặc `price` (`int` 0–200.000.000) | Danh sách lọc và `Có <n> sản phẩm` | `low > high` -> `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`; không có sản phẩm -> `Có 0 sản phẩm`; chọn ngoài 1–4 -> `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý theo ngân sách | `budget` (`int` 0–200.000.000) | `Vừa túi tiền nhất: ...` và `Rẻ nhất vượt ngân sách: ...` | Ngân sách nhỏ/lớn hơn mọi sản phẩm hoặc rỗng -> dòng tương ứng in `không có` |
| 4. Thêm sản phẩm | `price_text`, `code` (`NK`+4 số), `name` (1–40 ký tự) | `Đã thêm <MÃ> ở vị trí <i>` (từ 1) | Sai giá, sai mã, trùng mã, sai độ dài tên -> thông báo `Lỗi: ...`, danh mục không đổi |
| 5. Thoát | Không có | `Danh mục có <n> sản phẩm. Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình và menu phụ

1. Khởi tạo `catalog = make_catalog()` và `codes = {item[1] for item in catalog}`.
2. Lặp vô hạn in menu chính:
   - `1`: gọi `show_rows(catalog)`.
   - `2`: gọi `filter_menu(catalog)` in 4 lựa chọn lọc (`1` khoảng giá, `2` dưới mức, `3` từ mức trở lên, `4` quay lại), đọc mức giá bằng `check_price` và gọi `in_range`/`below`/`at_least`.
   - `3`: đọc ngân sách, gọi `suggest(catalog, budget)` và in hai dòng gợi ý.
   - `4`: đọc giá, mã, tên; gọi `add_product(catalog, codes, ...)` chèn đúng chỗ và cập nhật `codes`.
   - `5`: in tổng số sản phẩm và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

- Trong `catalog`, mỗi phần tử là bộ 3 `(giá, mã, tên)`.
- Khi gọi `bisect_left(catalog, (x,))`, Python so sánh bộ 1 phần tử `(x,)` với bộ 3 phần tử `(giá, mã, tên)`: nếu `giá == x`, bộ ngắn hơn `(x,)` luôn **nhỏ hơn** bộ dài hơn `(x, mã, tên)`. Do đó `(x,)` luôn đứng **trước mọi sản phẩm có giá bằng `x`**, giúp `bisect_left(catalog, (x,))` trả về đúng vị trí đầu tiên có `giá >= x`.
- Bảng vị trí của các mốc trên 8 sản phẩm mẫu:

| Mốc `bisect_left(catalog, (mốc,))` | Vị trí trả về | Phần tử tại vị trí đó |
|---|---|---|
| `(3990000,)` | `1` | `(3990000, "NK1002", ...)` |
| `(4000000,)` | `3` | `(6490000, "NK1001", ...)` |
| `(8990000,)` | `4` | `(8990000, "NK1004", ...)` |
| `(9000000,)` | `6` | `(12990000, "NK1003", ...)` |

## 4. Mốc "giá đến + 1"

- Để lấy cả các sản phẩm có giá **bằng** `high` (`low <= giá <= high`), điểm kết thúc lát cắt phải nằm **sau** mọi sản phẩm có giá `high`, tức là vị trí đầu tiên có `giá >= high + 1` -> dùng `bisect_left(catalog, (high + 1,))`.
- Nếu dùng `bisect_right(catalog, (high,))`: vì tuple `(high,)` nhỏ hơn mọi bộ 3 `(high, mã, tên)`, `bisect_right(catalog, (high,))` vẫn trả về vị trí **trước** các sản phẩm giá `high` (giống hệt `bisect_left(catalog, (high,))`), dẫn đến **bỏ sót toàn bộ sản phẩm có giá bằng `high`**.

## 5. Big-O

- **Truy vấn (`in_range`, `below`, `at_least`, `suggest`)**: tìm kiếm nhị phân bằng `bisect_left` tốn **$O(\log n)$** thời gian; riêng các hàm lọc có cắt lát trả list mới độ dài $k$ nên tốn **$O(\log n + k)$** thời gian và **$O(k)$** bộ nhớ phụ (`suggest` chỉ tốn $O(\log n)$ thời gian và $O(1)$ bộ nhớ).
- **Thêm sản phẩm (`add_product`)**: kiểm tra mã trong `codes` ($O(1)$), tìm vị trí bằng `bisect_left` ($O(\log n)$), gọi `catalog.insert(pos, item)` dịch phần tử tốn **$O(n)$** thời gian.
