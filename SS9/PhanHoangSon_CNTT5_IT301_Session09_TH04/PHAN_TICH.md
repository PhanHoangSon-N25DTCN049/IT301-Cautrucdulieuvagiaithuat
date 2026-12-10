# Phân tích và thiết kế: lịch sử xem Galaxy Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử | Chọn menu phụ `1` (mới nhất trước) hoặc `2` (cũ nhất trước) (`str`) | In chuỗi `to_text_backward()` hoặc `to_text()` kèm dòng `<size> mục` | Menu phụ khác `1`, `2`: `Lựa chọn không hợp lệ.`. Danh sách rỗng in `None` và `0 mục` |
| 2. Xem một phim | Tên phim (`str`, 1–40 ký tự sau khi bỏ khoảng trắng hai đầu) | Ghi vào cuối (`tail`), in `Đã ghi <tên> vào lịch sử.`; nếu vượt 6 mục thì xóa `head` và in thêm `Đã bỏ mục cũ nhất: <tên cũ>.` | Tên rỗng, toàn khoảng trắng hoặc > 40 ký tự: `Lỗi: Tên phim phải có từ 1 đến 40 ký tự` |
| 3. Xóa mục vừa xem | Không nhập thêm (chọn `3`) | Xóa node `tail`, in `Đã xóa <tên> khỏi lịch sử.` | Lịch sử rỗng (`remove_last` báo `IndexError`): `Lỗi: Lịch sử xem đang trống` |
| 4. Nhập mục cũ từ thiết bị khác | Tên phim cũ (`str`, 1–40 ký tự) | Chèn vào đầu (`head`), in `Đã nhập <tên> vào đầu lịch sử.` | Tên sai độ dài (kiểm tra trước): `Lỗi: Tên phim phải có từ 1 đến 40 ký tự`. Đã đủ 6 mục: `Lỗi: Lịch sử đã đủ 6 mục, không nhập thêm mục cũ` |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: in `Hẹn gặp lại trên Galaxy Play!` và kết thúc | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử mẫu `history = make_history()` gồm 4 phim (`head` là mục cũ nhất `Hành trình biển xanh`, `tail` là mục vừa xem `Hoạt hình Thỏ con`, `size = 4`).
2. Lặp vô hạn cho đến khi người dùng chọn `5`:
   - In menu chính bằng `show_menu()` và đọc `choice`.
   - `choice == "1"`: in menu phụ `1. Mới nhất trước  2. Cũ nhất trước`, đọc `order`:
     - `order == "1"`: in `history.to_text_backward()` và `<size> mục`.
     - `order == "2"`: in `history.to_text()` và `<size> mục`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - `choice == "2"`: đọc tên phim, gọi `watch(history, raw_title)` trong `try ... except ValueError`:
     - Kiểm tra tên bằng `check_title`, gọi `history.add_last(title)`.
     - Nếu `history.size > 6`, gọi `history.remove_first()` lấy mục bị bỏ.
     - In `Đã ghi <tên> vào lịch sử.` và dòng bỏ mục cũ nhất nếu có.
   - `choice == "3"`: gọi `undo_last(history)` trong `try ... except ValueError`; thành công in `Đã xóa <tên> khỏi lịch sử.`.
   - `choice == "4"`: đọc tên phim cũ, gọi `import_old(history, raw_title)` trong `try ... except ValueError`; kiểm tra tên trước, sau đó kiểm tra `size >= 6`, nếu chưa đủ 6 thì `add_first(title)` và in `Đã nhập <tên> vào đầu lịch sử.`.
   - `choice == "5"`: in `Hẹn gặp lại trên Galaxy Play!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ prev, next

### Trường hợp 3 node (`A <-> B <-> C`)

Trước khi xóa (`size = 3`):

```text
         head                      tail
          |                         |
          v                         v
None <- [ A ] <---> [ B ] <---> [ C ] -> None
```

Sau `remove_first()` (`size = 2`, trả về `"A"`, `head.prev = None`):

```text
         head        tail
          |           |
          v           v
None <- [ B ] <---> [ C ] -> None
```

Sau `remove_last()` từ trạng thái 3 node (`size = 2`, trả về `"C"`, `tail.next = None`):

```text
         head        tail
          |           |
          v           v
None <- [ A ] <---> [ B ] -> None
```

### Trường hợp 1 node duy nhất (`B`)

Trước khi xóa (`size = 1`):

```text
        head, tail
            |
            v
  None <- [ B ] -> None
```

Sau `remove_first()` hoặc `remove_last()` (`size = 0`, trả về `"B"`):

```text
head = None
tail = None
```

## 4. Danh sách đơn và danh sách đôi

| Thao tác | Danh sách đơn (Big-O) | Danh sách đôi (Big-O) | Ghi chú |
|---|---|---|---|
| `add_first` (thêm đầu) | $O(1)$ | $O(1)$ | Đôi cần cập nhật thêm `old_head.prev = new_node` |
| `add_last` (thêm cuối, có `tail`) | $O(1)$ | $O(1)$ | Đôi cần gán thêm `new_node.prev = old_tail` |
| `remove_first` (xóa đầu) | $O(1)$ | $O(1)$ | Đôi cần đặt `head.prev = None` nếu còn phần tử |
| `remove_last` (xóa cuối) | $O(n)$ | $O(1)$ | Danh sách đơn phải duyệt từ `head` để tìm node ngay trước `tail`; danh sách đôi lùi trực tiếp qua `tail.prev` |
| In mới nhất trước (`to_text_backward`) | $O(n)$ (cần đảo danh sách hoặc dùng mảng/stack phụ $O(n)$) | $O(n)$ (duyệt trực tiếp từ `tail` theo `prev`) | Danh sách đôi không cần đảo cấu trúc hay lưu tạm mảng ngược |

Bộ nhớ thêm mỗi node: mỗi `DNode` trong danh sách liên kết đôi lưu thêm 1 con trỏ `prev` (1 tham chiếu, tương đương 8 byte trên hệ thống 64-bit, cộng chi phí thuộc tính trong `__dict__` của object Python) so với `Node` chỉ có `value` và `next` của danh sách liên kết đơn.
