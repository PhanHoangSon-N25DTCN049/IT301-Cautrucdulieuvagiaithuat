# Phân tích và thiết kế: khung giờ đông chuyến của Be

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số chuyến từng giờ | Không có | `<giờ>h: <số> chuyến` (0h–23h) và `Có <n> giờ` | List gốc giữ nguyên sau mọi chức năng |
| 2. Khung giờ đông nhất | `k` (`int` 1..n) | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Bằng nhau chọn khung sớm nhất; `k` ngoài `1..n` hoặc chữ -> `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` |
| 3. Khung giờ vắng nhất | `k` (`int` 1..n) | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Bằng nhau chọn khung sớm nhất; `k` không hợp lệ -> `Lỗi: ...` |
| 4. Trung bình trượt | `k` (`int` 1..n) | `Trung bình trượt <k> giờ (<m> khung): <các giá trị 1 chữ số thập phân>` | `k = 1` cho 24 khung, `k = 24` cho 1 khung; `k` sai -> `Lỗi: ...` |
| 5. Thoát | Không có | `Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `trips = make_trips()` (24 giờ).
2. Lặp vô hạn:
   - Gọi `show_menu()` in 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - `1`: in số chuyến từng giờ `0h..23h`.
   - `2`: đọc `k` qua `check_window`, gọi `busiest(trips, k)` và in khung đông nhất.
   - `3`: đọc `k` qua `check_window`, gọi `quietest(trips, k)` và in khung vắng nhất.
   - `4`: đọc `k` qua `check_window`, gọi `moving_average(trips, k)` và in các giá trị.
   - `5`: in `Tạm biệt!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

- **Các bước**:
  - **B1**: Nếu `k <= 0` hoặc `k > len(trips)` -> trả `[]`.
  - **B2**: Tính `total = sum(trips[:k])`, khởi tạo `sums = [total]`.
  - **B3**: Lặp `i` từ `k` đến `len(trips) - 1`: `total = total + trips[i] - trips[i - k]`, thêm `total` vào `sums`.
  - **B4**: Trả về `sums`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu window_sums"] --> B{"k <= 0 hoặc k > len(trips)?"}
      B -- "Có" --> C["Trả []"]
      B -- "Không" --> D["total = sum(trips[:k]); sums = [total]; i = k"]
      D --> E{"i < len(trips)?"}
      E -- "Không" --> F["Trả sums"]
      E -- "Có" --> G["total = total + trips[i] - trips[i - k]; sums.append(total); i += 1"]
      G --> E
  ```
- **Chạy tay với `k = 3`** trên `trips = [40, 25, 15, 10, 20, 60, 180, ...]`:

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| `0h-2h` | (khởi tạo `40+25+15`) | - | `80` |
| `1h-3h` | `3h (10)` | `0h (40)` | `50` |
| `2h-4h` | `4h (20)` | `1h (25)` | `45` |
| `3h-5h` | `5h (60)` | `2h (15)` | `90` |
| `4h-6h` | `6h (180)` | `3h (10)` | `260` |

## 4. Số khung; dấu so sánh trong busiest

- Với $n$ giờ và khung dài $k$ giờ ($1 \le k \le n$): số khung là **$n - k + 1$**. Khi $k > n$, không thể ghép đủ $k$ giờ liên tiếp nào từ $n$ giờ nên số khung bằng 0 (trả `[]` / `None`).
- Trong `busiest`, phải dùng **`>`** (không dùng `>=`): với `k = 1`, giờ `8` có `510` chuyến nên `best_start = 8, best_total = 510`. Khi duyệt tới giờ `18` cũng có `510` chuyến, `510 > 510` là `False` nên `best_start` giữ nguyên là **`8`** (khung sớm nhất). Nếu dùng `>=`, `best_start` sẽ bị ghi đè thành `18`.

## 5. Số phép cộng và Big-O

- Với $n = 300.000$, $k = 100.000$ (có $200.001$ khung):
  - **Bản cũ** (cộng lại từng khung): $200.001 \times 99.999 \approx \mathbf{2 \times 10^{10}}$ phép cộng; độ phức tạp **$O(n \cdot k)$**.
  - **Bản mới** (cửa sổ trượt): khung đầu $99.999$ phép cộng + $200.000$ bước trượt mỗi bước 1 cộng + 1 trừ ($400.000$ phép tính) $\approx \mathbf{5 \times 10^5}$ phép tính; độ phức tạp **$O(n)$**.
