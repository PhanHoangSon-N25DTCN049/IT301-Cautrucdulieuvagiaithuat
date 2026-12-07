# Phân tích lỗi: lịch trực tài xế

## 1. Sơ đồ tham chiếu của make_board(3) (mã hiện tại)

Trong mã hiện tại, `return [[]] * days` tạo một list ngoài có **3 ô** (`board[0]`, `board[1]`, `board[2]`), nhưng cả 3 ô này đều lưu tham chiếu trỏ tới **cùng 1 đối tượng list con duy nhất** trong bộ nhớ:

```text
board (list ngoài, 3 ô)
+----------+----------+----------+
| board[0] | board[1] | board[2] |
+----+-----+----+-----+----+-----+
     |          |          |
     +----------+----------+
                |
                v
               [ ]  (chỉ có 1 list con duy nhất)
```

Do đó, khi gọi `assign(board, 0, "An")` (tức `board[0].append("An")`), list con duy nhất đó thay đổi thành `["An"]`, nên cả `board[0]`, `board[1]`, `board[2]` đều thấy `["An"]`.

Kiểm chứng bằng `is`:

```python
board = [[]] * 3
print(board[0] is board[1])  # True
print(board[1] is board[2])  # True
```

## 2. make_board sau khi sửa; kiểm chứng bằng is

Viết lại bằng list comprehension để mỗi ngày khởi tạo một đối tượng list rỗng riêng biệt:

```python
def make_board(days):
    return [[] for _ in range(days)]
```

Sơ đồ tham chiếu sau khi sửa:

```text
board (list ngoài, 3 ô)
+----------+----------+----------+
| board[0] | board[1] | board[2] |
+----+-----+----+-----+----+-----+
     |          |          |
     v          v          v
    [ ]        [ ]        [ ]   (3 list con độc lập)
```

Kiểm chứng bằng `is`:

```python
board = make_board(3)
print(board[0] is board[1])  # False
print(board[1] is board[2])  # False
print(board[0] is board[2])  # False
```

## 3. Chạy tay remove_absent

Chạy tay mã hiện tại với `drivers = ["An", "Bình", "Chi", "Dũng", "Em"]` và `absent = ["Bình", "Chi"]`:

| Lượt | Chỉ số đang xét | Tên đang xét | List sau lượt |
|---|---|---|---|
| 1 | 0 | An | `['An', 'Bình', 'Chi', 'Dũng', 'Em']` |
| 2 | 1 | Bình | `['An', 'Chi', 'Dũng', 'Em']` (xóa Bình, các phần tử sau dồn trái 1 ô) |
| 3 | 2 | Dũng | `['An', 'Chi', 'Dũng', 'Em']` |
| 4 | 3 | Em | `['An', 'Chi', 'Dũng', 'Em']` |

Vì sao Chi bị bỏ qua: Ở lượt 2 (chỉ số 1), `"Bình"` bị xóa khỏi `drivers`, làm toàn bộ các phần tử phía sau dồn sang trái 1 vị trí nên `"Chi"` dịch từ chỉ số 2 sang chỉ số 1. Tuy nhiên, bộ lặp `for` vẫn tiếp tục tăng chỉ số nội bộ sang lượt tiếp theo là chỉ số 2 (`"Dũng"`), dẫn đến `"Chi"` đang ở chỉ số 1 hoàn toàn bị bỏ qua.

## 4. Danh sách có tên trùng

Với `drivers = ["An", "An", "Bình", "An"]` và `absent = ["An"]`, chạy tay mã hiện tại:

- Lượt 1 (chỉ số 0): xét `"An"` -> khớp -> `drivers.remove("An")` xóa `"An"` đầu tiên -> list còn `["An", "Bình", "An"]`.
- Lượt 2 (chỉ số 1): xét `"Bình"` (bỏ qua `"An"` thứ hai vừa dồn về chỉ số 0) -> không khớp -> list vẫn là `["An", "Bình", "An"]`.
- Lượt 3 (chỉ số 2): xét `"An"` ở cuối -> khớp -> `drivers.remove("An")` xóa lần xuất hiện **đầu tiên** của `"An"` (tại chỉ số 0) -> list còn `["Bình", "An"]`.
- Kết thúc vòng lặp (chỉ số kế tiếp là 3 >= độ dài 2).

Kết quả mã hiện tại trả về: `['Bình', 'An']` (sai, vẫn còn sót một `"An"`).

## 5. remove_absent sau khi sửa; kiểm chứng sửa tại chỗ; Big-O

Mã sau khi sửa:

```python
def remove_absent(drivers, absent):
    absent_set = set(absent)
    drivers[:] = [name for name in drivers if name not in absent_set]
```

Kiểm chứng sửa tại chỗ bằng `is`:

```python
drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
ref = drivers
remove_absent(drivers, ["Bình", "Chi"])
print(ref is drivers)  # True
print(ref)             # ['An', 'Dũng', 'Em']
```

Phép gán lát cắt `drivers[:] = ...` thay thế toàn bộ phần tử bên trong chính đối tượng list hiện tại mà không tạo biến tham chiếu sang đối tượng mới, nên mọi nơi đang giữ `drivers` đều thấy nội dung đã cập nhật.

Độ phức tạp (với $n = \text{len(drivers)}$, $m = \text{len(absent)}$):

- Thời gian: $O(n + m)$ (tạo `absent_set` mất $O(m)$; duyệt `drivers` và kiểm tra `name not in absent_set` mất $O(1)$ trung bình mỗi phần tử, tổng $O(n)$; gán lát cắt mất $O(n)$).
- Bộ nhớ phụ: $O(n + m)$ cho `absent_set` và danh sách tạm trước khi gán lại vào `drivers[:]`.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `drivers = ["An", "Bình", "Chi", "Dũng", "Em"]`, `absent = ["Bình", "Chi"]` (vắng 2 người liền nhau) | `['An', 'Dũng', 'Em']` | `['An', 'Dũng', 'Em']` |
| `drivers = ["An", "An", "Bình", "An"]`, `absent = ["An"]` (tên trùng nhiều lần) | `['Bình']` | `['Bình']` |
| `drivers = ["An", "Bình", "Chi"]`, `absent = []` (không ai vắng) | `['An', 'Bình', 'Chi']` | `['An', 'Bình', 'Chi']` |
| `drivers = ["An", "Bình", "Chi"]`, `absent = ["An", "Bình", "Chi"]` (cả danh sách vắng) | `[]` | `[]` |
