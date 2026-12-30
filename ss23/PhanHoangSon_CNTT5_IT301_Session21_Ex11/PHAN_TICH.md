# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly` (`list[int]`), `k` (`int`) | `list[int]` độ dài `n - k + 1` | `k <= 0` -> `ValueError("số đêm phải lớn hơn 0")`; `k > n` hoặc `nightly` rỗng -> `[]`; `k = 1` -> bản sao `nightly` |
| `cheapest_stay` | `nightly` (`list[int]`), `k` (`int`) | `(ngày, tổng)` rẻ nhất | `k <= 0` -> `ValueError`; `k > n` -> `None`; nhiều kỳ bằng giá -> chọn ngày sớm nhất |
| `stays_within` | `nightly` (`list[int]`), `k` (`int`), `budget` (`int`) | `list[int]` các ngày có tổng `<= budget` | `k <= 0` -> `ValueError`; `k > n` -> `[]`; không ngày nào vừa -> `[]` |
| `stay_report` | `nightly` (`list[int]`), `k` (`int`), `budget` (`int`) | `list[str]` gồm 2 dòng báo cáo | `k > n` -> `["<k> đêm: bảng giá chỉ có <n> đêm"]`; không ngày vừa ngân sách -> dòng 2 ghi `nhận ngày không có ngày nào` |

## 2. Quy trình bốn bước

- **Bước 1 (Lời giải tính lại từ đầu)**: Với mỗi ngày nhận phòng `d` từ `0` đến `n - k`, gọi `sum(nightly[d : d + k])` -> tốn $O((n - k + 1) \cdot k)$, khi $k \approx n/2$ sẽ thành $O(n^2)$.
- **Bước 2 (Phần việc lặp thừa)**: Hai kỳ nghỉ liên tiếp `[d .. d+k-1]` và `[d+1 .. d+k]` có tới **$k - 1$ đêm trùng nhau** (`d+1 .. d+k-1`), nhưng cách tính lại vẫn cộng lại cả $k - 1$ đêm đó.
- **Bước 3 (Bỏ phần lặp bằng cửa sổ trượt)**: Tính tổng cửa sổ đầu tiên `total = sum(nightly[:k])`, sau đó với mỗi `i` từ `k` đến `n - 1`, chỉ cần `total = total + nightly[i] - nightly[i - k]`.
- **Bước 4 (Đối chiếu)**: Dùng `test_doi_chieu_cach_tinh_lai` so sánh kết quả của cửa sổ trượt với `[sum(a[i:i+k]) ...]` trên 300 bộ dữ liệu ngẫu nhiên để bảo đảm chính xác tuyệt đối.

## 3. Giải thuật window_totals và lưu đồ

- **Giải thuật**:
  - **B1**: Nếu `k <= 0` -> báo `ValueError("số đêm phải lớn hơn 0")`.
  - **B2**: Nếu `k > len(nightly)` -> trả về `[]`.
  - **B3**: Tính `total = sum(nightly[:k])`, khởi tạo `totals = [total]`.
  - **B4**: Lặp `i` từ `k` đến `len(nightly) - 1`: cập nhật `total = total + nightly[i] - nightly[i - k]`, thêm `total` vào `totals`.
  - **B5**: Trả về `totals`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu window_totals"] --> B{"k <= 0?"}
      B -- "Có" --> C["Báo ValueError"]
      B -- "Không" --> D{"k > len(nightly)?"}
      D -- "Có" --> E["Trả []"]
      D -- "Không" --> F["total = sum(nightly[:k]); totals = [total]; i = k"]
      F --> G{"i < len(nightly)?"}
      G -- "Không" --> H["Trả totals"]
      G -- "Có" --> I["total = total + nightly[i] - nightly[i - k]; totals.append(total); i += 1"]
      I --> G
  ```

## 4. Chạy tay k = 3

Với `NIGHTLY = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]` (cửa sổ đầu `0..2` tổng `2550`):

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | `1200` | `800` | `2950` | `1` |
| 4 | `1200` | `800` | `3350` | `2` |
| 5 | `800` | `950` | `3200` | `3` |
| 6 | `750` | `1200` | `2750` | `4` |
| 7 | `750` | `1200` | `2300` | `5` |
| 8 | `800` | `800` | `2300` | `6` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `cheapest_stay([500, 300, 300, 500, 300, 300], 2)` (Bẫy 1: bằng giá) | `(1, 600)` (chọn ngày 1 sớm hơn ngày 4) | `(1, 600)` (Đạt) |
| `stay_report(NIGHTLY, 15, 9999)` và `window_totals([], 2)` (Bẫy 2: `k > n`) | `["15 đêm: bảng giá chỉ có 14 đêm"]`, `[]` | Khớp hoàn toàn |
| `window_totals(NIGHTLY, 0)` và `k = -1` (Bẫy 3: `k <= 0`) | `ValueError("số đêm phải lớn hơn 0")` | Đạt |
| `window_totals(NIGHTLY, 1)` và `stay_report(NIGHTLY, 14, 14000)` (Bẫy 4) | `NIGHTLY`, `14 đêm rẻ nhất: nhận ngày 0, tổng 13150` | Khớp hoàn toàn |
| `cheapest_stay` với `365.000` đêm, `k = 90.000` (Bẫy 5) | Hoàn thành < 2 giây | Đạt (< 0.1 giây) |
| `stay_report(NIGHTLY, 3, 2000)` (không ngày vừa ngân sách) | Dòng 2: `"Vừa ngân sách 2000: nhận ngày không có ngày nào"` | Khớp hoàn toàn |

## 6. Độ phức tạp, số phép cộng

- **Cách tính lại từ đầu**:
  - Thời gian: $O((n - k + 1) \cdot k) = O(n \cdot k)$.
  - Với $n = 365.000, k = 90.000$: có $275.001$ cửa sổ, mỗi cửa sổ cần $89.999$ phép cộng -> khoảng **$2,475 \times 10^{10}$** phép cộng.
- **Cách cửa sổ trượt**:
  - Thời gian: **$O(n)$**; bộ nhớ phụ: $O(n - k + 1)$ cho list `totals`.
  - Với $n = 365.000, k = 90.000$: cửa sổ đầu cần $89.999$ phép cộng, $275.000$ bước trượt mỗi bước 1 phép cộng và 1 phép trừ ($550.000$ phép tính) -> tổng chỉ khoảng **$6,4 \times 10^5$** phép tính (nhanh hơn gần **38.000 lần**).
