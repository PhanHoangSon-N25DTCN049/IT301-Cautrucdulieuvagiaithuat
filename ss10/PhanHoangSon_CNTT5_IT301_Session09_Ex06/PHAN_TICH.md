# Phân tích lỗi: hàng chờ đóng gói cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần enqueue (mã hiện tại)

- `enqueue("TK101")`: hàng rỗng (`self.tail is None`), nên `head -> [TK101]`, `tail -> [TK101]`.
- `enqueue("TK102")`: vào nhánh `else`, chỉ gán `self.tail.next = [TK102]` mà **quên cập nhật** `self.tail = node`. Lúc này:
  - Chuỗi nút: `[TK101] -> [TK102] -> None`
  - `head` trỏ `[TK101]`, `tail` vẫn trỏ `[TK101]`.
- `enqueue("TK103")`: vào nhánh `else`, gán `self.tail.next = [TK103]`. Vì `tail` vẫn đang trỏ `[TK101]`, phép gán này **ghi đè** `next` của `[TK101]` từ `[TK102]` thành `[TK103]`.
  - Chuỗi nút cuối cùng: `[TK101] -> [TK103] -> None`
  - `head` trỏ `[TK101]`, `tail` vẫn trỏ `[TK101]`.
  - Nút `[TK102]` bị đứt liên kết hoàn toàn khỏi chuỗi nút nên bị mất, dù `_size` vẫn tăng lên `3`.

## 2. Sửa enqueue; vì sao peek lộ lỗi; sửa peek

- Sửa `enqueue`: bổ sung `self.tail = node` ở nhánh `else` (sau `self.tail.next = node`) để `tail` luôn trỏ tới nút mới vừa thêm vào cuối hàng.
- Vì sao sau khi sửa `enqueue`, `peek()` lại trả sai đơn:
  - Trong mã cũ, `peek()` trả về `self.tail.value` thay vì `self.head.value`.
  - Trước khi sửa `enqueue`, `tail` bị kẹt ở `[TK101]` nên `peek()` vô tình trả về `"TK101"` giống đầu hàng. Sau khi sửa `enqueue`, `tail` trỏ đúng vào nút cuối `[TK103]`, làm `peek()` trả về `"TK103"` (đơn vừa vào) thay vì `"TK101"` (đơn đầu hàng).
- Sửa `peek`: đổi `return self.tail.value` thành `return self.head.value`.

## 3. Hàng rỗng rồi thêm 2 đơn

Giả sử đã sửa `enqueue` và `peek`, nhưng chưa sửa `dequeue`:

| Bước | head | tail | Chuỗi nút |
|---|---|---|---|
| Ban đầu (sau 3 lần enqueue) | `[TK101]` | `[TK103]` | `[TK101] -> [TK102] -> [TK103]` |
| `dequeue()` lần 1 (`TK101`) | `[TK102]` | `[TK103]` | `[TK102] -> [TK103]` |
| `dequeue()` lần 2 (`TK102`) | `[TK103]` | `[TK103]` | `[TK103]` |
| `dequeue()` lần 3 (`TK103`) | `None` | `[TK103]` | `None` (nhưng `tail` vẫn trỏ `[TK103]`) |
| `enqueue("TK104")` | `None` | `[TK104]` | `[TK103] -> [TK104]` (`TK104` gắn sau `TK103`, `head` vẫn là `None`) |
| `enqueue("TK105")` | `None` | `[TK105]` | `[TK103] -> [TK104] -> [TK105]` (`head` vẫn là `None`) |

Vì `head` vẫn là `None`, khi gọi `dequeue()` để lấy `TK104` sẽ gặp `IndexError("hàng đợi rỗng")`.

## 4. Sửa dequeue; tail is None

- Sửa `dequeue`: sau khi dịch `self.head = self.head.next`, kiểm tra nếu `self.head is None` thì đặt `self.tail = None`.
- Vì sao `enqueue` dựa vào `tail is None` để nhận biết hàng rỗng:
  - Trong `PackingQueue`, khi hàng rỗng thì cả `head` và `tail` đều phải là `None` (bất biến `head is None <=> tail is None`). Khi `enqueue` kiểm tra `if self.tail is None`, nó biết hàng đang rỗng để gán cả `self.head = node` và `self.tail = node`. Nếu `dequeue` quên đưa `tail` về `None` khi lấy nút cuối, `enqueue` sẽ tưởng hàng còn phần tử và chỉ gắn sau `tail` mà không cập nhật `head`.
- Vì sao test có sẵn kiểm tra `q.tail is None` ngay sau khi lấy hết:
  - Ngay sau khi `dequeue()` phần tử cuối, `dequeue()` vẫn trả về đúng giá trị của phần tử đó; lỗi chỉ lộ ra ở lần `enqueue` tiếp theo hoặc khi kiểm tra trực tiếp bất biến `q.tail is None`.

## 5. Big-O; nếu không có tail

- Độ phức tạp của bốn thao tác khi có `head` và `tail`:
  - `enqueue(order)`: `O(1)`
  - `dequeue()`: `O(1)`
  - `peek()`: `O(1)`
  - `size()`: `O(1)` (nhờ duy trì biến `_size`)
- Nếu không có `tail`: `enqueue` phải duyệt từ `head` đến nút cuối cùng của chuỗi nút để gắn nút mới, nên tốn `O(n)` với `n` là số đơn đang chờ trong hàng.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng 1 đơn: `enqueue("A")`, `peek()`, `dequeue()`, `size()` | `"A"`, `"A"`, `0` | `"A"`, `"A"`, `0` |
| Lấy hết rồi thêm lại: `enqueue("A")`, `dequeue()`, `enqueue("X")`, `enqueue("Y")`, `dequeue()`, `dequeue()` | `"X"`, `"Y"`, `tail is None` trước khi thêm lại | `"X"`, `"Y"`, đúng |
| `peek()` khi hàng rỗng | `IndexError("hàng đợi rỗng")` | `IndexError("hàng đợi rỗng")` |
| Thêm xen kẽ lấy: `enqueue("A")`, `enqueue("B")`, `dequeue()`, `enqueue("C")`, `dequeue()`, `dequeue()` | `"A"`, `"B"`, `"C"` | `"A"`, `"B"`, `"C"` |
