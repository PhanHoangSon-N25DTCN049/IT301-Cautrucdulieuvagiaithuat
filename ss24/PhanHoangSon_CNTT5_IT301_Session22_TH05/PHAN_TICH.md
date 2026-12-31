# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không có | Từng dòng `<st>. <mã> | <tên> | <giá>` và `Có <n> phụ kiện` | Danh mục luôn xếp theo `(giá, mã)` |
| 2. Ghép vừa đúng ngân sách | `budget` (`int` 1.000–50.000.000) | `<ngân sách>: <món 1> + <món 2>, <s> bước` | Không có cặp (hoặc chỉ có 1 món giá `budget/2`) -> `<ngân sách>: không có hai món nào vừa đúng, <s> bước`; tiền sai -> `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000` |
| 3. Ghép sát ngân sách nhất | `budget` (`int` 1.000–50.000.000) | `<ngân sách>: <món 1> + <món 2>, còn dư <tiền dư>` | Rỗng, 1 món, hoặc `budget <` tổng 2 món rẻ nhất -> `<ngân sách>: không đủ mua hai món` |
| 4. Thêm phụ kiện | `price_text`, `code` (`FS`+3 số), `name` (1–40 ký tự) | `Đã thêm <MÃ> ở vị trí <i>` (từ 1) | Sai giá, sai mã, trùng mã, sai độ dài tên -> `Lỗi: ...`, danh mục không đổi |
| 5. Thoát | Không có | `Danh mục có <n> phụ kiện. Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `catalog = make_catalog()` và `codes = {item[1] for item in catalog}`.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `1`: in từng phụ kiện và tổng số lượng.
   - `2`: đọc ngân sách qua `check_amount`, gọi `exact_pair(catalog, budget)`.
   - `3`: đọc ngân sách qua `check_amount`, gọi `closest_pair(catalog, budget)`.
   - `4`: đọc giá, mã, tên; gọi `add_item(catalog, codes, ...)` chèn đúng chỗ bằng `bisect_left`.
   - `5`: in tổng số phụ kiện và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Các bước, lưu đồ của exact_pair; chạy tay

- **Các bước của `exact_pair(catalog, budget)`**:
  - **B1**: Đặt `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
  - **B2**: Trong khi `lo < hi`: tăng `steps += 1`, tính `total = catalog[lo][0] + catalog[hi][0]`.
    - Nếu `total == budget`: trả về `((catalog[lo], catalog[hi]), steps)`.
    - Nếu `total < budget`: tăng `lo += 1`.
    - Ngược lại (`total > budget`): giảm `hi -= 1`.
  - **B3**: Hết vòng lặp (hai con trỏ gặp nhau) -> trả về `(None, steps)`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu exact_pair"] --> B["lo = 0, hi = n - 1, steps = 0"]
      B --> C{"lo < hi?"}
      C -- "Không" --> D["Trả (None, steps)"]
      C -- "Có" --> E["steps += 1; total = price[lo] + price[hi]"]
      E --> F{"total == budget?"}
      F -- "Có" --> G["Trả ((catalog[lo], catalog[hi]), steps)"]
      F -- "Không" --> H{"total < budget?"}
      H -- "Có" --> I["lo += 1"]
      H -- "Không" --> J["hi -= 1"]
      I --> C
      J --> C
  ```
- **Chạy tay với ngân sách `800.000đ`**:

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 (`90.000`) | 7 (`890.000`) | `980.000` | `> 800.000` | `hi -= 1` (`6`) |
| 2 | 0 (`90.000`) | 6 (`650.000`) | `740.000` | `< 800.000` | `lo += 1` (`1`) |
| 3 | 1 (`150.000`) | 6 (`650.000`) | `800.000` | `== 800.000` | Dừng, trả `(FS201, FS202), 3 bước` |

- **Chạy tay với ngân sách `180.000đ`** (chỉ có 1 món `90.000`):

| Bước | lo | hi | Tổng | So với ngân sách | Dịch |
|---|---|---|---|---|---|
| 1 | 0 (`90k`) | 7 (`890k`) | `980k` | `> 180k` | `hi = 6` |
| 2 | 0 (`90k`) | 6 (`650k`) | `740k` | `> 180k` | `hi = 5` |
| 3 | 0 (`90k`) | 5 (`490k`) | `580k` | `> 180k` | `hi = 4` |
| 4 | 0 (`90k`) | 4 (`390k`) | `480k` | `> 180k` | `hi = 3` |
| 5 | 0 (`90k`) | 3 (`250k`) | `340k` | `> 180k` | `hi = 2` |
| 6 | 0 (`90k`) | 2 (`250k`) | `340k` | `> 180k` | `hi = 1` |
| 7 | 0 (`90k`) | 1 (`150k`) | `240k` | `> 180k` | `hi = 0` (`lo == hi`, dừng -> `None, 7 bước`) |

## 4. Vì sao bỏ được một món

- Nhờ danh mục đã **xếp tăng dần theo giá**:
  - Khi `catalog[lo] + catalog[hi] < budget`: vì `catalog[hi]` đã là món đắt nhất còn lại trong đoạn `[lo, hi]`, nên ghép `catalog[lo]` với bất kỳ món nào khác trong `[lo + 1, hi]` cũng cho tổng `<= catalog[lo] + catalog[hi] < budget`. Do đó loại bỏ hoàn toàn `catalog[lo]` (`lo += 1`) mà không sót nghiệm.
  - Tương tự khi `total > budget`: vì `catalog[lo]` đã là món rẻ nhất trong `[lo, hi]`, ghép `catalog[hi]` với bất kỳ món nào khác đều `> budget`, nên bỏ được `catalog[hi]` (`hi -= 1`).

## 5. Thiết kế closest_pair; chạy tay 1.000.000đ

- **Thiết kế**: Dùng hai con trỏ `lo = 0, hi = n - 1`, `best_sum = -1, best_pair = None`:
  - Khi `total <= budget`: ghi kỷ lục nếu `total > best_sum` (`best_sum = total; best_pair = (catalog[lo], catalog[hi])`). Nếu `total == budget` trả về ngay; ngược lại dịch **`lo += 1`** để tìm cặp có tổng lớn hơn mà vẫn có thể `<= budget`.
  - Khi `total > budget`: dịch **`hi -= 1`** để giảm tổng.
- **Chạy tay với `1.000.000đ`**:
  - Bước 1: `lo = 0 (90.000), hi = 7 (890.000)` -> `total = 980.000 <= 1.000.000` -> ghi kỷ lục `best_sum = 980.000`, `best_pair = (FS204, FS205)`, dịch `lo = 1`.
  - Bước 2: `lo = 1 (150.000), hi = 7 (890.000)` -> `1.040.000 > 1.000.000` -> `hi = 6`.
  - Các bước 3..7: các tổng đều `<= 800.000` hoặc không vượt `980.000`, kết thúc trả về `(FS204, FS205)` (tổng `980.000đ`, còn dư `20.000đ`).

## 6. Big-O

- **`exact_pair` và `closest_pair`**: **$O(n)$** thời gian (mỗi bước thu hẹp `hi - lo` đi 1, tối đa $n - 1$ bước) và **$O(1)$** bộ nhớ phụ. Nhanh hơn rất nhiều so với bản cũ thử mọi cặp ($O(n^2)$, với 300.000 món tốn $\approx 4,5 \times 10^{10}$ phép tính).
- **`add_item`**: kiểm tra mã trong `codes` ($O(1)$), tìm vị trí bằng `bisect_left` ($O(\log n)$), chèn vào list bằng `insert` dịch mảng tốn **$O(n)$** thời gian.
