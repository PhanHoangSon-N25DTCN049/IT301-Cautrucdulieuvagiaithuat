# Phân tích và thiết kế: số vé theo khoảng ngày Galaxy Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số vé từng ngày | Không có | `Ngày <d>: <số> vé` (1..n) và `Có <n> ngày` | Ngày mới thêm hiện ở cuối |
| 2. Tổng vé trong khoảng ngày | `first`, `last` (`int` 1..n) | `Ngày <a> đến <b>: <tổng> vé` (gồm cả hai đầu) | Ngày ngoài `1..n` -> `Lỗi: Ngày phải là số nguyên từ 1 đến <n>`; `first > last` -> `Lỗi: Khoảng ngày không hợp lệ: <a> - <b>` |
| 3. Trung bình trong khoảng ngày | `first`, `last` (`int` 1..n) | `Trung bình ngày <a> đến <b>: <x> vé/ngày` (1 chữ số thập phân) | Kiểm tra ngày và khoảng tương tự chức năng 2 |
| 4. Thêm ngày mới | `text` (`str`: số nguyên `0..100000`) | `Đã thêm ngày <d>: <số> vé` | Sai định dạng / âm / > 100000 -> `Lỗi: Số vé phải là số nguyên từ 0 đến 100000`, không thêm vào `sales` hay `prefix`; số `0` hợp lệ |
| 5. Thoát | Không có | `Tổng <t> vé trong <n> ngày. Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `sales = make_sales()` và dựng `prefix = build_prefix(sales)` **một lần duy nhất**.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `1`: duyệt `sales` in từng ngày và tổng số ngày.
   - `2`: gọi `ask_range(len(sales))`, tính `tickets_between(prefix, first, last)`.
   - `3`: gọi `ask_range(len(sales))`, tính `average_between(prefix, first, last)`.
   - `4`: đọc số vé, gọi `add_day(sales, prefix, text)` (nối vào `sales` và `prefix.append(prefix[-1] + qty)`).
   - `5`: in tổng vé `prefix[-1]` trong `len(sales)` ngày và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Mảng cộng dồn của 14 ngày mẫu; công thức và chạy tay

| Ngày | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| prefix | 0 | 120 | 215 | 295 | 445 | 655 | 995 | 1305 | 1435 | 1525 | 1610 | 1770 | 2000 | 2360 | 2690 |

- **Công thức**: Tổng từ ngày `a` đến ngày `b` (tính từ 1, gồm cả hai đầu) là `prefix[b] - prefix[a - 1]`.
- **Vì sao là `a - 1` mà không phải `a`**: `prefix[b]` là tổng từ ngày 1 đến ngày `b`; `prefix[a - 1]` là tổng từ ngày 1 đến ngày `a - 1`. Trừ đi `prefix[a - 1]` sẽ giữ lại đúng ngày `a` (nếu trừ `prefix[a]` thì ngày `a` bị trừ mất).
- **Chạy tay**:
  - Ngày `5` đến `7`: `prefix[7] - prefix[4] = 1305 - 445 = 860` (đúng `210 + 340 + 310 = 860`).
  - Ngày `7` đến `7`: `prefix[7] - prefix[6] = 1305 - 995 = 310` (đúng vé ngày 7).

## 4. Thêm ngày mới; sửa ngày cũ

- **Thêm ngày mới**: Tổng của $n + 1$ ngày đầu bằng tổng $n$ ngày đầu (`prefix[-1]`) cộng thêm số vé ngày mới, nên chỉ cần `prefix.append(prefix[-1] + qty)` trong $O(1)$.
- **Nếu sửa số vé của một ngày cũ $k$**: Mọi phần tử `prefix[i]` với $i \ge k$ đều bị thay đổi theo lượng chênh lệch `delta = gia_moi - gia_cu`, nên phải cập nhật lại toàn bộ đoạn `prefix[k:]` ($O(n)$).

## 5. Số phép cộng và Big-O

- **Bản cũ** (cộng lại mỗi câu hỏi): với $200.000$ câu hỏi trên $300.000$ ngày (trường hợp xấu nhất cả kỳ cần $299.999$ phép cộng), tổng số phép cộng lên tới $200.000 \times 299.999 \approx 6 \times 10^{10}$.
- **Bản mới**:
  - Dựng mảng (`build_prefix`): **$O(n)$** thời gian ($300.000$ phép cộng), $O(n)$ bộ nhớ phụ.
  - Một câu hỏi (`tickets_between`, `average_between`): **$O(1)$** thời gian (1 phép trừ -> $200.000$ phép trừ cho $200.000$ câu hỏi).
  - Thêm ngày (`add_day`): **$O(1)$** thời gian (1 phép cộng + `append`).
