# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code: str`, `title: str` | Chuẩn hóa `code` (bỏ khoảng trắng, chữ hoa) và `title` (bỏ khoảng trắng), thêm cuối hàng chờ, trả về `"Đã thêm: <MÃ> - <TÊN>"` | Bẫy 1 (thừa khoảng trắng, chữ thường): tự chuẩn hóa thành `"Đã thêm: ZM002 - Mưa đêm"`. Bẫy 2 (mã đã có trong hàng chờ): không thêm, trả về `"Bài <MÃ> đã có trong hàng chờ."` |
| `play_next()` | Không có | Lấy node đầu hàng chờ, cập nhật `head` (và `tail = None` nếu hết bài), giảm `size`, trả về `"Đang phát: <MÃ> - <TÊN>"` | Bẫy 3 (hàng chờ rỗng): trả về `"Hàng chờ đang trống, không có bài để phát."` |
| `remove_song(code)` | `code: str` | Chuẩn hóa `code`, gỡ node có mã khớp, cập nhật `head`/`tail`/`size`, trả về `"Đã bỏ: <MÃ> - <TÊN>"` | Bẫy 4 (không có trong hàng chờ): giữ nguyên hàng chờ, trả về `"Không tìm thấy bài <MÃ> trong hàng chờ."`. Bẫy 5 (gỡ bài cuối): lùi `tail` về node đứng trước |
| `to_lines()` | Không có | Trả về `list[str]` dạng `"<i>. <MÃ> - <TÊN>"` đánh số từ 1 theo thứ tự phát | Hàng chờ rỗng: trả về `["Hàng chờ đang trống."]` |

## 2. Giải pháp cho remove_song

Khi duyệt để gỡ node trong danh sách liên kết đơn, cần theo dõi **hai con trỏ**:

- `current`: node đang xét ở bước hiện tại.
- `prev_node`: node đứng ngay trước `current` (ban đầu là `None`).

Khi cần sửa `head` và `tail`:

- **Sửa `head`:** khi node cần bỏ là node đầu tiên (`prev_node is None`), gán `self.head = current.next`.
- **Sửa `tail`:** khi node cần bỏ là node cuối cùng (`current is self.tail`), gán `self.tail = prev_node` (nếu danh sách chỉ có 1 phần tử thì `prev_node` là `None`, nên cả `head` và `tail` đều thành `None`).

Hình vẽ ba trường hợp (bỏ bài đầu, bỏ bài giữa, bỏ bài cuối) và các liên kết phải sửa:

```text
1) Bỏ bài đầu (ZM001): prev_node = None, current = ZM001
   head                                    tail
    |                                       |
   [ZM001]  -/->  [ZM002]  ->  [ZM003]  ->  None
                   |
   Sửa: self.head = current.next (head trỏ sang ZM002)

2) Bỏ bài giữa (ZM002): prev_node = ZM001, current = ZM002
   head                                    tail
    |                                       |
   [ZM001]  - - - - - - - - -> [ZM003]  ->  None
       \-> [ZM002] (bị gỡ)
   Sửa: prev_node.next = current.next (ZM001.next trỏ sang ZM003)

3) Bỏ bài cuối (ZM003): prev_node = ZM002, current = ZM003 (current is tail)
   head                        tail
    |                           |
   [ZM001]  ->  [ZM002]  ->  None   (ZM003 bị gỡ)
   Sửa: prev_node.next = None
        self.tail = prev_node (tail lùi về ZM002)
```

## 3. Mã giả

### add_song

```text
hàm add_song(code, title):
    norm_code <- code.strip().upper()
    norm_title <- title.strip()
    current <- head
    trong khi current != None:
        nếu mã bài của current == norm_code:
            trả về "Bài " + norm_code + " đã có trong hàng chờ."
        current <- current.next

    node <- Node(norm_code + " - " + norm_title)
    nếu head == None:
        head <- node
        tail <- node
    ngược lại:
        tail.next <- node
        tail <- node
    size <- size + 1
    trả về "Đã thêm: " + node.value
```

### remove_song

```text
hàm remove_song(code):
    norm_code <- code.strip().upper()
    prev_node <- None
    current <- head
    trong khi current != None:
        nếu mã bài của current == norm_code:
            nếu prev_node == None:
                head <- current.next
            ngược lại:
                prev_node.next <- current.next
            nếu current == tail:
                tail <- prev_node
            size <- size - 1
            trả về "Đã bỏ: " + current.value
        prev_node <- current
        current <- current.next
    trả về "Không tìm thấy bài " + norm_code + " trong hàng chờ."
```

## 4. Big-O thời gian (n là số bài đang chờ)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | $O(n)$ (hoặc $O(1)$ cho thao tác nối cuối) | Thao tác nối node vào `tail` tốn $O(1)$, nhưng để kiểm tra trùng mã (Bẫy 2) phải duyệt tối đa $n$ node trong danh sách |
| `play_next` | $O(1)$ | Chỉ đọc `head.value` và dời `head = head.next` trực tiếp, không duyệt danh sách |
| `remove_song` | $O(n)$ | Trường hợp xấu nhất bài cần bỏ nằm ở cuối hoặc không có trong hàng chờ, phải duyệt qua cả $n$ node |
| `to_lines` | $O(n)$ | Phải duyệt qua toàn bộ $n$ node từ `head` đến `None` để định dạng từng dòng |
