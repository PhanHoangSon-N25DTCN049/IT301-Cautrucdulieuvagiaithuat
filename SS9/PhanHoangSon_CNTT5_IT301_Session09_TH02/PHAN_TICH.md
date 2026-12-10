# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Không nhập thêm (chọn `1`) | Chuỗi `to_text()` dạng `A -> B -> None` và dòng `Có <n> chương trình` | Danh sách rỗng in `None` và `Có 0 chương trình` |
| 2. Mở một chương trình | Tên chương trình (`str`, 1–40 ký tự sau khi bỏ khoảng trắng hai đầu) | Đưa lên đầu danh sách (không trùng); in `Đang xem: <tên>.`; nếu vượt 5 chương trình thì bỏ node ở `tail` và in thêm `Đã bỏ chương trình cũ nhất: <tên cũ>.` | Tên rỗng, toàn khoảng trắng hoặc > 40 ký tự: `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự`. Mở lại chương trình ở đầu/cuối không tạo bản trùng, `tail` được cập nhật đúng |
| 3. Xem tiếp | Không nhập thêm (chọn `3`) | In `Tiếp tục xem: <chương trình ở head>` | Danh sách rỗng: `Danh sách xem tiếp đang trống.` |
| 4. Đánh dấu đã xem xong | Tên chương trình (`str`) | Xóa chương trình khỏi danh sách và in `Đã xem xong <tên>.` | Tên sai độ dài: `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự`. Không có trong danh sách: `Lỗi: Không có <tên> trong danh sách xem tiếp` |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: in `Hẹn gặp lại trên FPT Play!` và kết thúc chương trình | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `shows = make_list()` gồm 4 chương trình (`Cà phê sáng` ở `head`, `Phim tối thứ Bảy` ở `tail`).
2. Lặp vô hạn cho đến khi người dùng chọn `5`:
   - In menu bằng `show_menu()` và đọc `choice`.
   - `choice == "1"`: gọi `shows.to_text()` và `shows.count()`, in danh sách và số lượng.
   - `choice == "2"`: đọc tên chương trình, gọi `watch(shows, raw_title)` trong `try ... except ValueError`:
     - Kiểm tra tên hợp lệ bằng `check_title`.
     - Gọi `shows.remove(title)` để gỡ bản cũ nếu đã tồn tại, sau đó gọi `shows.add_first(title)`.
     - Nếu `shows.count() > MAX_SHOWS` (5), lấy `oldest = shows.tail.value` rồi `shows.remove(oldest)`.
     - In `Đang xem: <tên>.` và nếu có `dropped` thì in `Đã bỏ chương trình cũ nhất: <dropped>.`.
   - `choice == "3"`: gọi `next_show(shows)`; nếu khác `None` in `Tiếp tục xem: <tên>`, ngược lại thông báo trống.
   - `choice == "4"`: đọc tên chương trình, gọi `finish(shows, raw_title)` trong `try ... except ValueError`; thành công in `Đã xem xong <tên>.`, lỗi in `Lỗi: <thông báo>`.
   - `choice == "5"`: in `Hẹn gặp lại trên FPT Play!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ head, tail

### Trường hợp 1: Mở lại chương trình đang ở cuối (`Phim tối thứ Bảy`)

Trước khi mở lại:

```text
head                                                                 tail
  |                                                                    |
  v                                                                    v
[Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> [Phim tối thứ Bảy] -> None
```

Bước 1 — `remove("Phim tối thứ Bảy")` (xóa `tail`, lùi `tail` về node trước):

```text
head                                      tail
  |                                         |
  v                                         v
[Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> None
```

Bước 2 — `add_first("Phim tối thứ Bảy")` (thêm vào đầu, `tail` giữ nguyên):

```text
head                                                                 tail
  |                                                                    |
  v                                                                    v
[Phim tối thứ Bảy] -> [Cà phê sáng] -> [V-League vòng 5] -> [Thời sự 19h] -> None
```

### Trường hợp 2: Mở chương trình thứ sáu (`Hoạt hình cho bé`) khi đã có 5 chương trình

Trước khi mở (5 node):

```text
head                                                                                  tail
  |                                                                                     |
  v                                                                                     v
[Đố vui cuối tuần] -> [Thời sự 19h] -> [Cà phê sáng] -> [V-League vòng 5] -> [Phim tối thứ Bảy] -> None
```

Sau `add_first("Hoạt hình cho bé")` (tạm thời 6 node > `MAX_SHOWS`), sau đó `remove(tail.value)` xóa `Phim tối thứ Bảy` và lùi `tail` về `V-League vòng 5`:

```text
head                                                                                    tail
  |                                                                                       |
  v                                                                                       v
[Hoạt hình cho bé] -> [Đố vui cuối tuần] -> [Thời sự 19h] -> [Cà phê sáng] -> [V-League vòng 5] -> None
```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `add_first(x)` | Danh sách rỗng | `head = None, tail = None` | `head = tail = Node(x)`, `head.next = None` |
| `add_first(x)` | Có 1 hoặc nhiều node | `head -> A -> ... -> tail` | `head = Node(x) -> A -> ... -> tail` (`tail` giữ nguyên) |
| `remove(x)` | Danh sách rỗng | `head = None, tail = None` | Không đổi, trả về `False` |
| `remove(x)` | Một node duy nhất (trúng cả `head` và `tail`) | `head = tail = Node(x)` | `head = None, tail = None`, trả về `True` |
| `remove(x)` | Trúng `head` (có ≥ 2 node) | `head = A -> B -> ... -> tail` | `head = B -> ... -> tail` (`tail` giữ nguyên), trả về `True` |
| `remove(x)` | Trúng `tail` (có ≥ 2 node) | `head -> ... -> P -> tail(x) -> None` | `P.next = None`, `tail = P`, trả về `True` |
| `remove(x)` | Không có `x` | `head -> ... -> tail` | Danh sách không đổi, trả về `False` |

## 5. Big-O

Với số chương trình hiện có trong danh sách là $n$:

- `check_title(text)`: $O(1)$ (độ dài tên bị chặn tối đa 40 ký tự).
- `shows.remove(title)`: $O(n)$ vì danh sách liên kết đơn phải duyệt tuyến tính từ `head` để tìm node cần xóa và node đứng trước nó.
- `shows.add_first(title)`: $O(1)$ vì chỉ gán lại con trỏ `head` (và `tail` nếu rỗng).
- `shows.count()`: $O(n)$ vì duyệt từ `head` đến `None`.
- Nếu vượt `MAX_SHOWS`, xóa node `tail` bằng `shows.remove(oldest_title)`: $O(n)$ vì danh sách liên kết đơn không có con trỏ `prev` để lùi trực tiếp từ `tail`.
- **Tổng độ phức tạp của `watch(shows, text)`**: $O(n)$ (trong bài toán FPT Play có chặn cứng $n \le 5$ nên thời gian thực tế là hằng số nhỏ).
