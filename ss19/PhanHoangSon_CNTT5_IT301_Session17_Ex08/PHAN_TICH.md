# Phân tích lỗi: kiểm tra bảng xếp hạng chuyến

## 1. Chạy tay mã hiện tại

| Bảng | k | Cặp được so | Kết quả |
|---|---|---|---|
| Máy chủ A (`dung`) | 0 | `FT101 (250)` vs `FT103 (250)` | `250 >= 250` (`True`) -> trả về `"Sai ở vị trí 1: FT101 đứng trước FT103"` (báo sai dù bảng đúng) |
| Tuyến một chuyến | 0 | `ranking[0]` vs `ranking[1]` | `IndexError: list index out of range` (vì không có phần tử `ranking[1]`) |

## 2. Lỗi báo sai bảng đúng

- Dòng gây ra: `if a[1] >= b[1]:`.
- Quy tắc bị hiểu sai: hai chuyến **cùng giá** (`a[1] == b[1]`) không phải là sai thứ tự, mà phải xét tiếp tiêu chí phụ là giờ khởi hành (và nếu cùng cả giá lẫn giờ thì đứng thứ tự nào cũng hợp lệ). Dùng `>=` làm mọi cặp bằng giá đều bị coi là sai.

## 3. Lỗi IndexError

- Dòng gây ra: `a, b = ranking[k], ranking[k + 1]` kết hợp với `for k in range(len(ranking)):` (khi `k = len(ranking) - 1`, `k + 1` vượt quá chỉ số hợp lệ).
- Với máy chủ B và C, hàm vẫn không báo `IndexError` là nhờ lệnh `return "Sai ở vị trí ..."` đã thoát khỏi hàm sớm ở `k = 0` (máy chủ B) hoặc `k = 1` (máy chủ C) trước khi `k` chạm tới phần tử cuối cùng.

## 4. Điều kiện còn thiếu

- Nếu chỉ đổi `>=` thành `>`, máy chủ B (`[("09:15", 250, "FT103"), ("05:30", 250, "FT101"), ...]`) sẽ **không** bị phát hiện nữa vì `250 > 250` là `False`.
- Điều kiện còn thiếu: **tiêu chí phụ giờ khởi hành** khi hai chuyến có cùng giá (`a[1] == b[1]` và `a[0] > b[0]`).

## 5. Điều kiện đúng hai cách

- **Cách 1 (so sánh tuple)**:
  ```python
  if (a[1], a[0]) > (b[1], b[0]):
  ```
- **Cách 2 (`if` lồng nhau)**:
  ```python
  if a[1] > b[1] or (a[1] == b[1] and a[0] > b[0]):
  ```
- **Chạy tay trên máy chủ B** (`k = 0`, `a = ("09:15", 250, "FT103")`, `b = ("05:30", 250, "FT101")`):
  - Cách 1: `(250, "09:15") > (250, "05:30")` -> `250 == 250`, xét `"09:15" > "05:30"` -> `True` -> trả `"Sai ở vị trí 1: FT103 đứng trước FT101"`.
  - Cách 2: `250 > 250` (`False`) hoặc (`250 == 250` và `"09:15" > "05:30"`) (`True`) -> trả `"Sai ở vị trí 1: FT103 đứng trước FT101"`.

## 6. Lỗi và loại bảng bị ảnh hưởng

- Lỗi `range(len(ranking))`: ảnh hưởng tới **bảng đúng** (không thoát sớm nên chạm cuối list và gây `IndexError`) và **bảng một chuyến** (`IndexError` ngay ở `k = 0`). Bảng rỗng không vào vòng lặp nên không lỗi.
- Lỗi `a[1] >= b[1]` (thiếu tiêu chí giờ và dùng `>=`): ảnh hưởng tới **bảng đúng** có chuyến cùng giá (báo sai oan) và **bảng sai giờ** (nếu sửa thành `>` mà quên tiêu chí giờ thì bỏ lọt bảng sai giờ).

## 7. Độ phức tạp, so với xếp lại

- Số phép so sánh cặp nhiều nhất với bảng $n$ chuyến: **$n - 1$** phép so sánh; độ phức tạp thời gian là **$O(n)$**, bộ nhớ phụ **$O(1)$**.
- So với cách xếp lại bằng `sorted()` rồi so hai list: `sorted()` tốn thời gian **$O(n \log n)$** và bộ nhớ phụ **$O(n)$** để tạo bản sao; trong khi duyệt kiểm tra trực tiếp chỉ tốn **$O(n)$** thời gian, **$O(1)$** bộ nhớ và có thể dừng ngay khi gặp cặp sai đầu tiên.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (bảng rỗng) | `"Đúng thứ tự"` | `"Đúng thứ tự"` (Đạt) |
| `[("07:00", 310, "FT102"), ("07:00", 310, "FT112")]` (trùng cả giá lẫn giờ) | `"Đúng thứ tự"` | `"Đúng thứ tự"` (Đạt) |
| `[("05:30", 250, "FT101"), ("06:30", 290, "FT108"), ("10:00", 275, "FT110")]` (cặp sai ở cuối) | `"Sai ở vị trí 2: FT108 đứng trước FT110"` | `"Sai ở vị trí 2: FT108 đứng trước FT110"` (Đạt) |
| `[("09:15", 250, "FT103"), ("05:30", 250, "FT101"), ("10:00", 275, "FT110")]` (cặp sai ở đầu) | `"Sai ở vị trí 1: FT103 đứng trước FT101"` | `"Sai ở vị trí 1: FT103 đứng trước FT101"` (Đạt) |
