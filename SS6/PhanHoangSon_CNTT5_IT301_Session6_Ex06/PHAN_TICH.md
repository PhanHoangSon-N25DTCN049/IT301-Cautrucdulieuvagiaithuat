# Phân tích lỗi: chèn điểm dừng vào lộ trình

## 1. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

Trạng thái ban đầu sau khi thêm 3 điểm `"Đón khách"`, `"Bến Thành"`, `"Sân bay"`:
`_capacity = 4`, `_size = 3`, `_data = ['Đón khách', 'Bến Thành', 'Sân bay', None]`.

Gọi `route.insert(1, "Chợ Lớn")`, vòng lặp `for j in range(1, 3)` chạy từ đầu tới cuối:

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| 1 | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', None]` |
| 2 | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Bến Thành']` |

Sau vòng lặp, lệnh `self._data[1] = "Chợ Lớn"` và `self._size += 1` cho kết quả:
`_data = ['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Bến Thành']`, `_size = 4`.

Vòng làm mất "Sân bay": **Vòng `j = 1`**, vì lệnh `_data[2] = _data[1]` ghi đè trực tiếp lên ô `_data[2]` (đang chứa `"Sân bay"`) trước khi `"Sân bay"` kịp được dịch sang ô `_data[3]`.

## 2. Vòng dịch đúng chiều; chạy tay lại

Vòng dịch phải đi **từ cuối về đầu** (từ `self._size` giảm dần xuống `index + 1`):

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
```

Chạy tay lại với `index = 1`, `_size = 3`, `_data = ['Đón khách', 'Bến Thành', 'Sân bay', None]`:

| Vòng (j) | Lệnh gán | _data sau vòng | moves |
|---|---|---|---|
| 3 | `_data[3] = _data[2]` | `['Đón khách', 'Bến Thành', 'Sân bay', 'Sân bay']` | 1 |
| 2 | `_data[2] = _data[1]` | `['Đón khách', 'Bến Thành', 'Bến Thành', 'Sân bay']` | 2 |

Sau vòng lặp, gán `_data[1] = "Chợ Lớn"` và `_size = 4`:
`_data = ['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay']`.
Tổng số lần dịch: **2** (đúng bằng $n - i = 3 - 1 = 2$).

## 3. Vì sao lần chèn thứ hai báo IndexError

Sau lần chèn thứ nhất (`"Chợ Lớn"`), mảng có `_size = 4` và `_capacity = 4` (vùng lưu trữ đã đầy).

Ở lần chèn thứ hai (`route.insert(-1, "Quận 3")`), mã hiện tại không kiểm tra `self._size == self._capacity` để gọi `self._resize(2 * self._capacity)` trước khi dịch phần tử. Khi vòng dịch chạy đến `j = 3`, lệnh `self._data[j + 1] = self._data[j]` ghi vào `self._data[4]`, vượt quá chỉ số hợp lệ `0..3` của `_data` (độ dài 4) nên phát sinh `IndexError: list assignment index out of range`.

## 4. Chỉ số âm

- **Mã hiện tại:** không có nhánh xử lý `index < 0`. Khi `index = -1`, `range(-1, 4)` chạy từ `j = -1` (gán `_data[0] = _data[-1]` làm sai lệch dữ liệu ngay từ ô đầu) và cuối cùng gán `_data[-1] = value`.
- **Theo đặc tả (giống `list.insert`):**
  - Nếu `index < 0`, cộng thêm `self._size`: `index += self._size`.
  - Nếu sau khi cộng vẫn nhỏ hơn `0`, gán `index = 0` (chèn vào đầu).
  - Với lộ trình có `_size = 4`:
    - `index = -1` chuyển thành `-1 + 4 = 3` (chèn ngay trước điểm cuối đang ở chỉ số 3).
    - `index = -99` chuyển thành `-99 + 4 = -95 < 0`, được kẹp về `0` (chèn vào đầu lộ trình).

## 5. Số tham chiếu phải dịch; Big-O

Với lộ trình 6 điểm ($n = 6$), số tham chiếu phải dịch khi chèn vào chỉ số $i$ là $n - i$:

| Chèn vào | Số tham chiếu dịch |
|---|---|
| 0 | 6 |
| 2 | 4 |
| len (6) | 0 |

Độ phức tạp thời gian của `insert`:

- **Trường hợp xấu nhất:** $O(n)$ (chèn tại đầu danh sách `index = 0` phải dịch toàn bộ $n$ phần tử, hoặc khi đầy mảng phải gọi `_resize` sao chép $n$ phần tử sang vùng nhớ mới).
- **Trường hợp tốt nhất:** $O(1)$ (chèn vào cuối `index >= len` khi vùng nhớ còn chỗ trống: không dịch phần tử nào và không cần mở rộng).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Lộ trình rỗng `[]`, `insert(0, "A")` | `['A']` | `['A']` |
| Chèn khi đầy `['A', 'B']` (`_capacity = 2`), `insert(0, "X")`, `insert(0, "Y")` | `['Y', 'X', 'A', 'B']` | `['Y', 'X', 'A', 'B']` |
| Chỉ số âm `['A', 'B', 'C']`, `insert(-1, "X")`, `insert(-99, "Y")` | `['Y', 'A', 'B', 'X', 'C']` | `['Y', 'A', 'B', 'X', 'C']` |
| Chỉ số vượt `['A', 'B', 'C']`, `insert(99, "Z")` | `['A', 'B', 'C', 'Z']` | `['A', 'B', 'C', 'Z']` |
