# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ ghế | Không nhập thêm (chọn `1`) | In sơ đồ từng hàng `A..E`, dòng màn hình và `Còn trống <a>/<n> ghế` | Không có bẫy nhập liệu; đặt ghế hàng A không làm đổi hàng khác |
| 2. Đặt ghế | Tên ghế (`str`, ví dụ `C5`, `a5`) | Đổi ô tương ứng sang `"X"`, in `Đã đặt ghế <GHẾ>.` | Sai dạng (`5B`, `CC5`, `C-1`, rỗng): `Lỗi: Ghế không hợp lệ`. Ngoài phòng (`F1`, `A11`, `A0`): `Lỗi: Ghế ngoài phòng chiếu`. Đã đặt: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3. Hủy ghế | Tên ghế (`str`, ví dụ `c6`) | Đổi ô tương ứng sang `"."`, in `Đã hủy ghế <GHẾ>.` | Sai dạng / ngoài phòng như chức năng 2. Ghế đang trống: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4. Tìm ghế ngồi cùng nhau | Số người `k` (`int`, 1–10) | In `Gợi ý: <ghế đầu> đến <ghế cuối>` (ưu tiên hàng A trước, trái sang phải) | Không đủ `k` ghế trống liền nhau (hoặc biên cả hàng/cuối hàng): `Không còn đủ ghế liền nhau.`. Nhập ngoài 1–10 hoặc không phải số nguyên: `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: in `Chúc quý khách xem phim vui vẻ!` và kết thúc | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo phòng chiếu mẫu `hall = make_sample_hall()` (5 hàng x 10 ghế, đặt sẵn `A3, A4, C5, C6, C7, E1`).
2. Lặp vô hạn cho đến khi người dùng chọn `5`:
   - Gọi `show_menu()` và đọc `choice`.
   - Nếu `choice == "1"`: gọi `render(hall)` và `free_count(hall)`, in sơ đồ và số ghế trống.
   - Nếu `choice == "2"` hoặc `"3"`: đọc tên ghế, gọi `book(hall, text)` hoặc `cancel(hall, text)` trong khối `try ... except ValueError`; thành công thì in kết quả, lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: đọc số người `k`, kiểm tra số nguyên trong `[1, 10]`; nếu hợp lệ gọi `find_block(hall, k)` và in gợi ý hoặc thông báo không đủ ghế.
   - Nếu `choice == "5"`: in lời chào tạm biệt và `break`.
   - Ngược lại: in thông báo lựa chọn không hợp lệ.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

### Cách sai: `[["."] * 3] * 2`

Phép nhân list ngoài sao chép **cùng một tham chiếu** tới 1 list hàng duy nhất:

```text
hall (list ngoài, 2 ô)
+---------+---------+
| hall[0] | hall[1] |
+----+----+----+----+
     |         |
     +----+----+
          v
    ['.', '.', '.']   (chỉ có 1 list con dùng chung)
```

Kiểm chứng bằng `is`:

```python
bad_hall = [["."] * 3] * 2
print(bad_hall[0] is bad_hall[1])  # True
```

### Cách đúng: `[["."] * cols for _ in range(rows)]`

List comprehension tạo một đối tượng list hàng mới ở mỗi lần lặp:

```text
hall (list ngoài, 2 ô)
+---------+---------+
| hall[0] | hall[1] |
+----+----+----+----+
     |         |
     v         v
['.','.','.'] ['.','.','.']   (2 list con độc lập)
```

Kiểm chứng bằng `is`:

```python
good_hall = make_hall(2, 3)
print(good_hall[0] is good_hall[1])  # False
```

## 4. Công thức chỉ số và Big-O

Với tên ghế chuẩn hóa dạng `<chữ cái><số>` (ví dụ `C5`):

- Chỉ số hàng (tính từ 0): `row_idx = ord(chữ_cái) - ord('A')` (với `'C'`: `67 - 65 = 2`).
- Chỉ số ghế trong hàng (tính từ 0): `col_idx = int(phần_số) - 1` (với `'5'`: `5 - 1 = 4`).
- Do đó `"C5"` ứng với `hall[2][4]`.

Độ phức tạp theo số hàng $R$ và số ghế mỗi hàng $C$:

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`book`) / Hủy ghế (`cancel`) | $O(1)$ | Đổi tên ghế sang `(row_idx, col_idx)` và truy cập trực tiếp `hall[row_idx][col_idx]` |
| Đếm ghế trống (`free_count`) | $O(R \cdot C)$ | Phải duyệt qua toàn bộ $R \times C$ ô để đếm các ô `"."` |
| Tìm khối `k` ghế liền nhau (`find_block`) | $O(R \cdot C)$ | Mỗi hàng duyệt đúng một lượt từ trái sang phải, duy trì biến đếm `streak` ghế trống liên tiếp; dừng ngay khi `streak == k` |
