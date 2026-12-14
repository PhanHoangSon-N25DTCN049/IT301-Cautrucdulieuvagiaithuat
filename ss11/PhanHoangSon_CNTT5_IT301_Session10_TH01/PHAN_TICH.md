# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem tin nhắn | Không có | `Tin nhắn: <nội dung>` (rỗng in `(trống)`) | Không có |
| 2. Gõ một từ | `word` (`str`, bỏ khoảng trắng đầu/cuối, dài 1-20 ký tự, không chứa khoảng trắng) | `Tin nhắn: <nội dung mới>` | Rỗng, chỉ có khoảng trắng, có khoảng trắng ở giữa, hoặc dài > 20 ký tự -> `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| 3. Xóa từ cuối | Không có | `Đã xóa "<từ>". Tin nhắn: <nội dung mới>` | Tin nhắn đang trống -> `Lỗi: Tin nhắn đang trống` |
| 4. Hoàn tác | Không có | `Đã hoàn tác (<loại> "<từ>"). Tin nhắn: <nội dung mới>` | Ngăn xếp hoàn tác rỗng -> `Lỗi: Không có thao tác để hoàn tác` |
| 5. Làm lại | Không có | `Đã làm lại (<loại> "<từ>"). Tin nhắn: <nội dung mới>` | Ngăn xếp làm lại rỗng (hoặc vừa bị xóa sau thao tác gõ/xóa mới) -> `Lỗi: Không có thao tác để làm lại` |
| 6. Thoát | Không có | `Đã lưu bản nháp. Tạm biệt!` | Lựa chọn ngoài 1-6 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `draft = Draft()` và gõ sẵn 3 từ `"Chào"`, `"anh"`, `"Hùng"` bằng `type_word` để đưa vào `undo_stack`.
2. Lặp vô hạn:
   - Gọi `show_menu()` in danh sách 6 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Nếu `choice == "1"`: in `Tin nhắn: {draft.text()}`.
   - Nếu `choice == "2"`: đọc từ, gọi `type_word(draft, raw_word)` (xóa sạch `redo_stack`), bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `delete_word(draft)` (xóa sạch `redo_stack`), bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: gọi `undo(draft)` (pop từ `undo_stack`, đảo ngược tác động lên `words`, push vào `redo_stack`), bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "5"`: gọi `redo(draft)` (pop từ `redo_stack`, áp dụng lại lên `words`, push vào `undo_stack`), bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "6"`: in `Đã lưu bản nháp. Tạm biệt!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Hai ngăn xếp sau từng thao tác

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo mẫu | `Chào anh Hùng` | `("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")` | `[]` |
| Chọn 1 (Xem) | `Chào anh Hùng` | `("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")` | `[]` |
| Chọn 3 (Xóa cuối) | `Chào anh` | `("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")` | `[]` |
| Chọn 2 (Gõ `"Lan"`) | `Chào anh Lan` | `("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")` | `[]` |
| Chọn 4 (Hoàn tác) | `Chào anh` | `("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")` | `("gõ", "Lan")` |

## 4. Đỉnh ở cuối hay ở đầu list

- **Đỉnh ở cuối list** (cách cài đặt đúng):
  - `push` dùng `list.append(x)`: $O(1)$ (khấu hao).
  - `pop` dùng `list.pop()`: $O(1)$.
- **Đỉnh ở đầu list** (cách cài đặt kém hiệu quả):
  - `push` dùng `list.insert(0, x)`: $O(n)$ vì phải dịch toàn bộ $n$ phần tử hiện có sang phải 1 vị trí.
  - `pop` dùng `list.pop(0)`: $O(n)$ vì phải dịch toàn bộ $n - 1$ phần tử còn lại sang trái 1 vị trí.
- Do đó đỉnh ngăn xếp phải đặt ở cuối list để mọi thao tác cơ bản đạt $O(1)$.
