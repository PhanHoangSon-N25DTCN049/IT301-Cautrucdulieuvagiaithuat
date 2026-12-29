# Phân tích và thiết kế: lịch khám Tâm Anh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch khám | Không có | Từng dòng `<vị trí>. <BS> | <giờ> | <BN>` từ 0 | Giữ đúng thứ tự tăng dần theo `(BS, giờ)` |
| 2. Tra lượt khám của bác sĩ | `doctor` (`str`: `BS` + 3 chữ số) | Các lượt của bác sĩ và `<BS>: <k> lượt khám, từ vị trí <i> đến <j>` | Mã sai -> `Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số`; chưa có lượt (đầu/giữa/cuối/rỗng) -> `<BS>: chưa có lượt khám (vị trí chèn <i>)` |
| 3. Thêm lượt khám | `doctor` (`BS`+3 số), `time_text` (`07:00`–`17:00`), `patient` (`BN`+4 số) | `Đã thêm <BS> lúc <giờ> ở vị trí <i>` | Mã BS sai, mã BN sai, giờ sai -> lỗi tương ứng; trùng giờ của bác sĩ đó -> `Lỗi: Bác sĩ <mã> đã có lịch lúc <giờ>` |
| 4. Thoát | Không có | `Lịch có <n> lượt khám. Tạm biệt!` | Lựa chọn ngoài 1-4 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `visits = make_visits()` gồm 8 lượt mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 4 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Chức năng 1: gọi `show_rows(visits, 0)`.
   - Chức năng 2: đọc và chuẩn hóa mã bác sĩ, gọi `visits_of(visits, doc)` (dùng `first_position` và `after_last` bằng tìm kiếm nhị phân).
   - Chức năng 3: đọc mã bác sĩ, giờ, mã bệnh nhân; gọi `add_visit(...)` chèn đúng chỗ theo `(mã bác sĩ, giờ)`.
   - Chức năng 4: in tổng số lượt và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. first_position và after_last: giải thuật, chạy tay

- **Giải thuật**:
  - Đặt `lo = 0`, `hi = len(visits)`.
  - Trong khi `lo < hi`: tính `mid = (lo + hi) // 2`.
    - Ở `first_position`: nếu `visits[mid][0] >= doctor` thì `hi = mid`, ngược lại `lo = mid + 1`.
    - Ở `after_last`: nếu `visits[mid][0] > doctor` thì `hi = mid`, ngược lại `lo = mid + 1`.
  - Điểm khác nhau duy nhất: **`>=`** (tìm vị trí đầu tiên lớn hơn hoặc bằng `doctor`) và **`>`** (tìm vị trí đầu tiên lớn hơn hẳn `doctor`).
- **Chạy tay trên 8 lượt mẫu** (`[BS101, BS101, BS104, BS104, BS104, BS108, BS112, BS112]`):
  - Với `BS104`:
    - `first_position`: `(0,8) mid=4 (BS104>=BS104 -> hi=4)` -> `(0,4) mid=2 (BS104>=BS104 -> hi=2)` -> `(0,2) mid=1 (BS101<BS104 -> lo=2)` -> dừng, trả **`2`**.
    - `after_last`: `(0,8) mid=4 (BS104>BS104 False -> lo=5)` -> `(5,8) mid=6 (BS112>BS104 -> hi=6)` -> `(5,6) mid=5 (BS108>BS104 -> hi=5)` -> dừng, trả **`5`**.
  - Với `BS105`:
    - `first_position`: `(0,8) mid=4 (BS104<BS105 -> lo=5)` -> `(5,8) mid=6 (BS112>=BS105 -> hi=6)` -> `(5,6) mid=5 (BS108>=BS105 -> hi=5)` -> trả **`5`**.
    - `after_last`: tương tự trả **`5`**. (`5 - 5 = 0` lượt, vị trí chèn là `5`).

## 4. So với cách "gặp là dừng rồi đi hai phía"

- Cách "gặp là dừng rồi đi ngược, đi xuôi" tốn $O(\log n + k)$ với $k$ là số lượt của bác sĩ; khi một bác sĩ có hàng nghìn lượt khám (hoặc mọi lượt đều của 1 bác sĩ), thời gian suy biến thành **$O(n)$** và dễ mắc lỗi biên khi lùi/tiến chỉ số.
- Dùng hai lần tìm kiếm nhị phân (`first_position` và `after_last`) luôn chỉ tốn **$O(\log n)$**, không phụ thuộc vào $k$.

## 5. Thêm lượt khám và Big-O

- `add_visit` tìm đoạn `[start, end)` của bác sĩ bằng `first_position` và `after_last` ($O(\log n)$), sau đó tìm kiếm nhị phân tiếp trên `[start, end)` theo giờ khám ($O(\log k)$) để kiểm tra trùng giờ và tìm vị trí chèn `lo`, rồi gọi `visits.insert(lo, ...)`.
- **Độ phức tạp**:
  - Tra cứu (`first_position`, `after_last`, `visits_of`): **$O(\log n)$** thời gian (cắt slice kết quả $O(k)$).
  - Thêm lượt (`add_visit`): tìm vị trí $O(\log n)$, chèn vào giữa `list` Python mất **$O(n)$** do phải dịch chuyển các phần tử phía sau.
