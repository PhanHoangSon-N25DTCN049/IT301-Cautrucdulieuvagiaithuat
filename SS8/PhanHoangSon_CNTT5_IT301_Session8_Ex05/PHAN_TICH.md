# Phân tích lỗi: thống kê thời lượng danh sách phát

## 1. 8:48 là bao nhiêu giây? Thiếu số giây của bài nào? Vòng lặp bắt đầu từ node nào?

- `8:48` tương ứng với $8 \times 60 + 48 = 528$ giây.
- So với tổng thực tế $743$ giây, kết quả thiếu đúng $743 - 528 = 215$ giây — chính là thời lượng của bài đầu tiên **`ZM001 - 215`**.
- Nguyên nhân là mã cũ khởi tạo `current = playlist.head.next`, bỏ qua node đầu `playlist.head`. Vòng lặp phải bắt đầu từ **`playlist.head`**.

## 2. Dòng khởi tạo current đã sửa; kết quả trên danh sách rỗng

Sửa dòng khởi tạo thành:

```python
current = playlist.head
```

Sau khi sửa, khi chạy trên danh sách rỗng (`playlist.head` là `None`), `current` là `None` nên điều kiện `while current is not None:` sai ngay lập tức, hàm không truy cập `.next` hay `.value`, trả về `0` và không còn báo `AttributeError`.

## 3. Kiểu dữ liệu đang được so sánh trong longest_song; vì sao "95" > "248" là True

`current.value.split(" - ")[1]` trả về kiểu chuỗi (**`str`**).

Trong Python, so sánh hai chuỗi là so sánh theo thứ tự từ điển (từng ký tự từ trái sang phải theo mã ASCII/Unicode). Ở vị trí đầu tiên, ký tự `'9'` (mã 57) lớn hơn ký tự `'2'` (mã 50), nên `"95" > "248"` cho kết quả **`True`**.

## 4. Với "ZM001 - 95", "ZM002 - 1000" mã hiện tại chọn bài nào? Phép so sánh đúng

Với cách so sánh chuỗi của mã hiện tại, `'9' > '1'` nên `"95" > "1000"` là `True` -> hàm chọn nhầm **`ZM001 - 95`**.

Phép so sánh đúng phải ép kiểu sang số nguyên `int`:

```python
int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1])
```

## 5. Hai bài cùng số giây: giữ bài nào, vì sao

Khi hai bài có cùng số giây, mã sau khi sửa phép so sánh vẫn giữ **bài đứng trước**.

Lý do: phép so sánh dùng dấu lớn hơn nghiêm ngặt **`>`** (không phải `>=`). Khi gặp bài phía sau có thời lượng bằng `best`, điều kiện `current_duration > best_duration` là `False`, nên `best` không bị cập nhật và vẫn giữ nguyên bài đầu tiên.

## 6. Kiểm tra cần thêm để danh sách rỗng trả về None

Ở đầu hàm `longest_song(playlist)`, cần thêm kiểm tra:

```python
if playlist.head is None:
    return None
```

Nhờ đó, hàm thoát sớm với `None` trước khi truy cập `playlist.head.next` hay `best.value`.

## 7. Vì sao format_duration(185) ra 3:5; cách sửa

Với `seconds = 185`, `minutes = 3` và `rest = 5`. Phép nối chuỗi `str(minutes) + ":" + str(rest)` chuyển số `5` thành `"5"` (chỉ 1 chữ số) nên tạo ra `"3:5"`.

Cách sửa để phần giây luôn đủ hai chữ số (thêm `0` ở đầu nếu nhỏ hơn 10): dùng f-string định dạng 2 chữ số:

```python
return f"{minutes}:{rest:02d}"
```

## 8. Các hàm có làm đổi danh sách không? Big-O thời gian

- **Có làm đổi danh sách không?** **Không**. Cả `total_seconds`, `longest_song` và `format_duration` chỉ đọc giá trị từ các node qua biến tạm `current` và `best`, không thay đổi `head`, `tail`, `size` hay liên kết `.next`.
- **Big-O thời gian** (với $n$ là số bài hát):
  - `total_seconds(playlist)`: **$O(n)$** (duyệt qua từng node đúng một lần).
  - `longest_song(playlist)`: **$O(n)$** (duyệt qua từng node đúng một lần).
