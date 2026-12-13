# Phân tích và thiết kế: công thức giá hậu tố

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Lỗi / trả về trong các bẫy |
|---|---|---|---|
| `evaluate` | `formula`: `str` (chuỗi công thức hậu tố, các phần tử cách nhau bởi khoảng trắng) | `int` (giá trị nguyên của công thức) | Bẫy 3 (thiếu số): `ValueError("Thiếu số cho phép tính <op>")`; Bẫy 3 (thừa số): `ValueError("Thừa số, công thức chưa hoàn chỉnh")`; Rỗng / toàn khoảng trắng: `ValueError("Công thức rỗng")`; Bẫy 4 (chia 0): `ValueError("Chia cho 0")`; Bẫy 4 (ký hiệu lạ): `ValueError("Ký hiệu không hợp lệ: <token>")` |
| `price_message` | `formula`: `str` | `str` dạng `"Giá: <số tiền định dạng dấu chấm>đ"` (ví dụ `"Giá: 225.000đ"`, `"Giá: -3.000đ"`) | Bắt `ValueError` từ `evaluate` và trả về `str` dạng `"Lỗi công thức: <thông báo>"` |

## 2. Chạy tay 500000 500000 10 * 100 / -

| Phần tử | Ngăn xếp sau phần tử |
|---|---|
| `500000` | `[500000]` |
| `500000` | `[500000, 500000]` |
| `10` | `[500000, 500000, 10]` |
| `*` | `[500000, 5000000]` (pop 10 rồi 500000, tính `500000 * 10 = 5000000`) |
| `100` | `[500000, 5000000, 100]` |
| `/` | `[500000, 50000]` (pop 100 rồi 5000000, tính `5000000 // 100 = 50000`) |
| `-` | `[450000]` (pop 50000 rồi 500000, tính `500000 - 50000 = 450000`) |

Kết quả cuối cùng: `450000`.

Chuyển biểu thức `(120000 - 15000) * 2` sang dạng hậu tố:
- Hậu tố: `120000 15000 - 2 *`
- Kiểm tra bằng hàm `evaluate("120000 15000 - 2 *")`: trả về `210000` (`price_message` trả `"Giá: 210.000đ"`).

## 3. Vị trí phát hiện từng loại lỗi

- **Công thức rỗng**: ngay sau `tokens = formula.split()`, kiểm tra `if not tokens:` -> báo `ValueError("Công thức rỗng")`.
- **Thiếu số**: khi gặp toán tử trong `+-*/`, kiểm tra `if len(stack) < 2:` trước khi `pop()` -> báo `ValueError(f"Thiếu số cho phép tính {token}")`.
- **Chia cho 0**: khi toán tử là `/` và đã lấy `right = stack.pop()`, kiểm tra `if right == 0:` trước khi chia -> báo `ValueError("Chia cho 0")`.
- **Ký hiệu lạ**: nếu `token` không phải một trong 4 toán tử và `_is_integer(token)` là `False` (ví dụ `x`, `12a`, `1.5`, `^`) -> báo `ValueError(f"Ký hiệu không hợp lệ: {token}")`.
- **Thừa số**: sau khi duyệt hết `tokens`, kiểm tra `if len(stack) != 1:` -> báo `ValueError("Thừa số, công thức chưa hoàn chỉnh")`.

## 4. Thứ tự hai số

- Trong công thức hậu tố `A B op`, số `A` (bên trái) được đọc và `push` vào ngăn xếp trước, số `B` (bên phải) được `push` sau nên nằm ở đỉnh ngăn xếp.
- Vì ngăn xếp hoạt động theo nguyên tắc LIFO (vào sau ra trước), lần `pop()` đầu tiên lấy ra `B` (số bên phải), lần `pop()` thứ hai mới lấy ra `A` (số bên trái).
- Nếu nhầm thứ tự với phép trừ (`B - A` thay vì `A - B`) thì kết quả bị đổi dấu (ví dụ `10 3 -` ra `-7` thay vì `7`); với phép chia (`B // A` thay vì `A // B`) thì sai hoàn toàn thương số (ví dụ `10 3 /` ra `0` thay vì `3`, thậm chí có thể chia cho `0` sai chỗ nếu `A = 0`).

## 5. Bộ dữ liệu thử

| Công thức | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `"10 3 -"` (Bẫy 1: thứ tự trừ) | `7` | `7` |
| `"10 3 /"` (Bẫy 1: thứ tự chia) | `3` | `3` |
| `"   7   -2   * "` (Bẫy 2: khoảng trắng thừa, số âm) | `-14` | `-14` |
| `"120000 * 2"` (Bẫy 3: thiếu số) | `ValueError: Thiếu số cho phép tính *` | `Lỗi công thức: Thiếu số cho phép tính *` |
| `"120000 2 3 *"` (Bẫy 3: thừa số) | `ValueError: Thừa số, công thức chưa hoàn chỉnh` | `Lỗi công thức: Thừa số, công thức chưa hoàn chỉnh` |
| `"100000 0 /"` (Bẫy 4: chia cho 0) | `ValueError: Chia cho 0` | `Lỗi công thức: Chia cho 0` |
| `"120000 2 x"` (Bẫy 4: ký hiệu lạ) | `ValueError: Ký hiệu không hợp lệ: x` | `Lỗi công thức: Ký hiệu không hợp lệ: x` |
| `"1 " + "1 + " * 50000` (Bẫy 5: công thức dài 100.001 phần tử) | `50001` | `50001` |

## 6. Độ phức tạp

- Gọi `n` là số phần tử (`tokens`) của công thức.
- Độ phức tạp thời gian: `O(n)` vì mỗi phần tử được duyệt đúng một lần, mỗi thao tác `append`, `pop` và phép tính số học thực hiện trong `O(1)` (không dùng đệ quy).
- Độ phức tạp bộ nhớ phụ: `O(n)` để lưu danh sách `tokens` và ngăn xếp `stack`.
- Trường hợp xấu nhất của độ cao ngăn xếp: khi toàn bộ các số đứng ở đầu công thức trước các phép toán (ví dụ `k + 1` số rồi mới đến `k` phép toán, với `n = 2k + 1`), độ cao ngăn xếp đạt tối đa `(n + 1) / 2`, tức `O(n)` (hoặc `n` nếu công thức lỗi chỉ toàn số).
