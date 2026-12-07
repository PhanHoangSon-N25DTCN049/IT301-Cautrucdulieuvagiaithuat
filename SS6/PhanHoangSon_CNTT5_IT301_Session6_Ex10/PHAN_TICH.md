# Phân tích và thiết kế: hàng chờ đơn ở bếp trung tâm

## 1. Input / Output

| Thao tác | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `KitchenQueue(capacity)` | `capacity: int` (số nguyên dương) | Khởi tạo hàng chờ rỗng với `_data` có đúng `capacity` ô `None` | `capacity <= 0` hoặc không phải `int` (`0`, `-3`, `2.5`, `"3"`, `bool`): ném `ValueError("Sức chứa phải là số nguyên dương")` |
| `enqueue(code)` | `code` (mã đơn hàng, ví dụ `str` hoặc `int`) | Thêm đơn vào cuối hàng, trả về `True` | Hàng đã đầy (`_size == _capacity`): không sửa hàng, trả về `False` |
| `dequeue()` | Không có | Lấy và xóa đơn đầu hàng (gán `None` vào ô cũ để không giữ tham chiếu thừa), trả về mã đơn | Hàng rỗng (`_size == 0`): trả về `None` |
| `peek()`, `size()`, `is_full()`, `to_list()` | Không có | `peek()` trả mã đơn đầu hàng; `size()` trả `int` số đơn; `is_full()` trả `bool`; `to_list()` trả `list` các đơn theo thứ tự đầu tới cuối | Hàng rỗng: `peek()` trả `None`, `size()` trả `0`, `is_full()` trả `False`, `to_list()` trả `[]`. Khi vòng quanh: `to_list()` vẫn giữ đúng thứ tự đơn cũ trước, đơn mới sau |

## 2. Thông tin cần lưu thêm; vùng lưu trữ qua từng bước của bẫy 2

Ngoài mảng cố định `_data = [None] * capacity`, cần lưu thêm 3 thuộc tính:

- `_capacity`: sức chứa cố định của hàng chờ.
- `_front`: chỉ số của ô chứa đơn đứng đầu hàng (khởi tạo `0`).
- `_size`: số đơn hiện đang chờ trong hàng (khởi tạo `0`).

Lưu `_front` và `_size` giúp xác định chính xác trạng thái rỗng (`_size == 0`), trạng thái đầy (`_size == _capacity`) và vị trí ghi đơn mới mà không cần dồn phần tử.

Diễn biến vùng lưu trữ 3 ô qua từng bước của bẫy 2 (`capacity = 3`):

| Bước | _data | Đầu hàng (`_front`) | Số đơn (`_size`) |
|---|---|---|---|
| Khởi tạo `KitchenQueue(3)` | `[None, None, None]` | 0 | 0 |
| `enqueue("A")` | `['A', None, None]` | 0 | 1 |
| `enqueue("B")` | `['A', 'B', None]` | 0 | 2 |
| `enqueue("C")` | `['A', 'B', 'C']` | 0 | 3 |
| `dequeue()` -> `'A'` | `[None, 'B', 'C']` | 1 | 2 |
| `dequeue()` -> `'B'` | `[None, None, 'C']` | 2 | 1 |
| `enqueue("D")` (ghi vào ô `(2 + 1) % 3 = 0`) | `['D', None, 'C']` | 2 | 2 |
| `enqueue("E")` (ghi vào ô `(2 + 2) % 3 = 1`) | `['D', 'E', 'C']` | 2 | 3 |

Lúc này `to_list()` duyệt theo `(2 + i) % 3` với `i = 0, 1, 2`, thu được `['C', 'D', 'E']`, giữ đúng thứ tự vào trước ra trước.

## 3. Công thức ô ghi và ô đầu hàng

- **Ô ghi đơn mới khi `enqueue`:**
  `rear = (self._front + self._size) % self._capacity`
- **Ô đầu hàng mới sau khi `dequeue`:**
  `self._front = (self._front + 1) % self._capacity`

**Giải thích cách "quay về đầu vùng":** Phép chia lấy dư `% self._capacity` luôn đưa chỉ số về trong khoảng `0 .. capacity - 1`. Khi chỉ số tiến tới `capacity` (tức vừa vượt qua ô cuối `capacity - 1`), phép tính `capacity % capacity` cho kết quả `0`, giúp con trỏ tự động vòng về ô đầu tiên của mảng để tái sử dụng các ô trống đã giải phóng mà không phải dịch chuyển bất kỳ phần tử nào.

## 4. So với list và pop(0)

- **Bản cũ dùng `list` và `pop(0)`:** mỗi lần lấy đơn đầu hàng trên danh sách có $k$ đơn, Python phải dịch $k - 1$ tham chiếu còn lại sang trái 1 ô ($O(k)$).
  - Nếu hàng luôn giữ 40 đơn (như kịch bản chạy thử 200.000 đơn, lấy ra 199.960 đơn): mỗi lần `pop(0)` dịch 40 tham chiếu, tổng cộng dịch khoảng $199.960 \times 40 = 7.998.400$ tham chiếu.
  - Nếu hàng đầy 50 đơn khi lấy 200.000 đơn: tổng số tham chiếu phải dịch lên tới $200.000 \times 49 = 9.800.000$ tham chiếu.
- **Mảng vòng (`KitchenQueue`):** số tham chiếu phải dịch là **0**, mỗi lần `enqueue` và `dequeue` đều chạy trong thời gian hằng số $O(1)$.

**Thiết kế mở rộng mảng vòng khi đầy (nếu sau này cần tự mở rộng):**
Khi `_size == _capacity`, không thể chỉ sao chép thẳng `new_data[j] = self._data[j]` vì nếu `_front != 0` thì các đơn nằm cuối mảng sẽ bị tách rời khỏi các đơn đã vòng về đầu mảng. Thay vào đó, phải "trải phẳng" hàng chờ theo đúng thứ tự FIFO:

```python
new_capacity = 2 * self._capacity
new_data = [None] * new_capacity
for i in range(self._size):
    new_data[i] = self._data[(self._front + i) % self._capacity]
self._data = new_data
self._capacity = new_capacity
self._front = 0
```

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1 (đầy và rỗng): `q = KitchenQueue(2)`, `enqueue("A")`, `enqueue("B")`, `enqueue("C")`; `dequeue()` 3 lần | Thêm: `[True, True, False]`; lấy: `['A', 'B', None]`, `peek() == None` | Đúng như mong đợi |
| Bẫy 2 (vòng quanh): `q = KitchenQueue(3)`, thêm A, B, C; lấy 2 đơn; thêm D, E | `to_list() == ['C', 'D', 'E']`, `is_full() == True`, lấy hết ra `['C', 'D', 'E']` | Đúng như mong đợi |
| Bẫy 3 (1 chỗ): `q = KitchenQueue(1)`, lặp 5 lần thêm `k`, thêm `99`, lấy ra | Thêm `k` -> `True`, thêm `99` -> `False`, lấy ra -> `k` | Đúng như mong đợi |
| Bẫy 4 (không giữ tham chiếu thừa): `q = KitchenQueue(3)`, `enqueue("A")`, `dequeue()` | `q._data == [None, None, None]` | Đúng như mong đợi |
| Bẫy 5 (200.000 đơn, không dồn): `q = KitchenQueue(50)`, lặp 200.000 lần thêm và lấy khi `size > 40` | Xong dưới 1 giây; đã nấu `199960`, còn `40`, đầu hàng `'GF199960'` | Xong trong ~0.09 giây; đã nấu `199960`, còn `40`, đầu hàng `'GF199960'` |
| Sức chứa không hợp lệ: `capacity` lần lượt là `0`, `-3`, `2.5`, `"3"` | Ném `ValueError("Sức chứa phải là số nguyên dương")` | Đúng như mong đợi |

## 6. Độ phức tạp

Đặt $C = \text{capacity}$ và $k = \text{size} \le C$.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `enqueue(code)` | $O(1)$ | $O(1)$ |
| `dequeue()` | $O(1)$ | $O(1)$ |
| `peek()` | $O(1)$ | $O(1)$ |
| `size()` | $O(1)$ | $O(1)$ |
| `is_full()` | $O(1)$ | $O(1)$ |
| `to_list()` | $O(k)$ (tối đa $O(C)$) | $O(k)$ (tối đa $O(C)$ cho list trả về) |

Tổng bộ nhớ của đối tượng `KitchenQueue` là $O(C)$, được cấp phát cố định một lần duy nhất trong `__init__`.
