# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

- `matches("{", "]")` ở mã hiện tại trả về `True`. Lý do: hàm chỉ kiểm tra độc lập `open_ch in "([{"` và `close_ch in ")]}"`, không kiểm tra hai dấu có thuộc cùng một cặp `()`, `[]` hay `{}` hay không.
- Viết lại `matches`:

```python
PAIRS = {"(": ")", "[": "]", "{": "}"}

def matches(open_ch, close_ch):
    return PAIRS.get(open_ch) == close_ch
```

Chỉ ba cặp `("(", ")")`, `("[", "]")`, `("{", "}")` trả về `True`, mọi cặp lệch loại hoặc ký tự khác đều trả về `False`.

## 2. Chạy tay mẫu thiếu dấu đóng

Xét mẫu `"Đơn (dự kiến {ngay}"` trên mã hiện tại:

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `Đ`, `ơ`, `n`, ` ` | `[]` |
| `(` | `['(']` |
| `d`, `ự`, ` `, `k`, `i`, `ế`, `n`, ` ` | `['(']` |
| `{` | `['(', '{']` |
| `n`, `g`, `a`, `y`, `}` | `['(']` (sau khi gặp `}`, pop `{`, `matches('{', '}')` là `True`) |

- Hết chuỗi, ngăn xếp vẫn còn `['(']` (mở thừa dấu `(`).
- Vì mã hiện tại luôn `return True` ở cuối hàm mà không kiểm tra ngăn xếp có rỗng hay không, hàm trả về `True` (sai).

## 3. Chạy tay mẫu đóng thừa; cách sửa

Xét mẫu `"Hoàn tiền) cho đơn {ma_don}"`:

- Các ký tự trước `)` không phải ngoặc nên `stack` vẫn rỗng `[]`.
- Khi gặp ký tự `)` (thuộc `")]}"`), mã hiện tại chạy vào nhánh `elif ch in ")]}":` và gọi `top = stack.pop()`.
- Vì `stack` đang rỗng, `stack.pop()` gây lỗi `IndexError: pop from empty list`, làm chương trình dừng đột ngột.
- Cách sửa:
  1. Kiểm tra ngăn xếp rỗng trước khi `pop`: `if not stack: return False`.
  2. Cuối hàm kiểm tra ngăn xếp phải rỗng: `return len(stack) == 0`.

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | `if not matches(top, ch): return False` |
| Đóng thừa | `if not stack: return False` |
| Mở thừa | `return len(stack) == 0` |

## 5. Số lần push, pop; Big-O

- Với chuỗi mẫu dài `n` ký tự:
  - Số lần `push` nhiều nhất: `n` lần (trường hợp toàn bộ `n` ký tự đều là dấu mở ngoặc).
  - Số lần `pop` nhiều nhất: `n // 2` lần nếu các cặp khớp nhau hợp lệ (hoặc tối đa `n - 1` nếu mở rồi đóng, nhưng mỗi phần tử chỉ được `push` tối đa 1 lần nên tổng số lần `pop` không vượt quá tổng số lần `push`, tức tối đa `n // 2` khi cân bằng hoặc `< n`).
- Độ phức tạp thời gian: `O(n)` vì vòng lặp duyệt qua từng ký tự đúng một lần, mỗi thao tác `append`, `pop`, `matches` tốn `O(1)`.
- Độ phức tạp bộ nhớ phụ: `O(n)` trong trường hợp xấu nhất (chuỗi toàn dấu mở ngoặc, ngăn xếp lưu cả `n` ký tự).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `""` (chuỗi rỗng) | `True` (Hợp lệ) | `True` (Hợp lệ) |
| `"([)]"` | `False` (Sai ngoặc) | `False` (Sai ngoặc) |
| `")("` | `False` (Sai ngoặc) | `False` (Sai ngoặc) |
| `"({[()]})"` (lồng sâu 3 tầng) | `True` (Hợp lệ) | `True` (Hợp lệ) |
| `"(([{"` (chỉ có dấu mở) | `False` (Sai ngoặc) | `False` (Sai ngoặc) |

- Phản biện đề xuất chỉ đếm số dấu mở và số dấu đóng: cách này sai với mẫu `")("` (1 mở, 1 đóng, bằng nhau nhưng sai thứ tự đóng trước mở sau), hoặc `"([)]"` (2 mở, 2 đóng nhưng đan xen lệch thứ tự), hoặc `"{a]"` (1 mở, 1 đóng nhưng lệch loại).
