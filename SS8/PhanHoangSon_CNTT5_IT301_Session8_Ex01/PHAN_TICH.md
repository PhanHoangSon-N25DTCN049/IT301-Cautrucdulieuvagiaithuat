# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

Danh sách: `ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`. Trước vòng lặp: `total = 0`, `current = ZM001`.

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | `ZM001` | 1 | `ZM002` |
| 2 | `ZM002` | 2 | `ZM003` |
| 3 | `ZM003` | 3 | `ZM004` |

Vòng lặp dừng khi `current` ở node **`ZM004`** (node cuối cùng, vì `ZM004.next` là `None` nên điều kiện `while current.next is not None` sai). Node `ZM004` **chưa được đếm**, dẫn đến kết quả trả về là `3` thay vì `4`.

## 2. Điều kiện đúng của vòng while trong count

Đổi điều kiện thành:

```python
while current is not None:
```

Khi đó, node cuối (`ZM004`) vẫn thỏa `current is not None`, được cộng thêm `1` vào `total`, rồi `current` mới chuyển sang `None` và vòng lặp dừng.

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

Với danh sách rỗng `empty = Playlist()`, `self.head` là `None`, nên `current` mang giá trị `None`. Ở mã cũ, điều kiện `while current.next is not None:` cố truy cập thuộc tính `.next` của `None`, gây ra `AttributeError: 'NoneType' object has no attribute 'next'`.

Sau khi đổi thành `while current is not None:`, khi danh sách rỗng thì điều kiện `current is not None` sai ngay từ đầu, vòng lặp không chạy lần nào và hàm trả về `0` an toàn, không còn lỗi.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

Trong mã cũ của `find`, thuộc tính **`self.head`** của chính đối tượng `Playlist` bị dời đi sau mỗi bước (`self.head = self.head.next`).

Sau lệnh `find("ZM003")`, `self.head` dừng lại và trỏ tới node **`ZM003`**.

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

Do `self.head` đã dời sang `ZM003` và trong `Playlist` không còn biến nào khác giữ tham chiếu tới `ZM001` hay `ZM002`, nên:

- Về mặt logic danh sách liên kết đơn: **không còn cách nào đi tới** `ZM001` và `ZM002` được nữa (vì liên kết chỉ đi một chiều từ `head` tới `tail`).
- Về mặt bộ nhớ Python: khi không còn tham chiếu nào trỏ tới, bộ đếm tham chiếu của `ZM001` và `ZM002` giảm về `0` và chúng sẽ bị trình dọn rác (garbage collector) thu hồi khỏi bộ nhớ.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

Trước khi gọi `find("ZM999")`, `self.head` đang ở `ZM003` (chỉ còn 2 node là `ZM003 -> ZM004 -> None`). Vòng lặp duyệt qua 2 node đó (`position` tăng từ `0` lên `1` rồi `2`), `self.head` trở thành `None` và vòng lặp thoát. Dòng cuối của mã cũ viết `return position` thay vì `return None`, nên nó trả về giá trị `2`.

Khi không tìm thấy, `find` phải trả về **`None`**.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head
    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1
    return None
```

## 8. Big-O thời gian của count và find, kèm lý do

- **`count()`**: **$O(n)$** — luôn phải duyệt qua toàn bộ $n$ node từ `head` đến `None` để đếm đủ số bài.
- **`find(code)`**: **$O(n)$** — trong trường hợp xấu nhất (bài cần tìm nằm ở cuối danh sách hoặc không có trong danh sách), thuật toán phải duyệt qua tất cả $n$ node.
