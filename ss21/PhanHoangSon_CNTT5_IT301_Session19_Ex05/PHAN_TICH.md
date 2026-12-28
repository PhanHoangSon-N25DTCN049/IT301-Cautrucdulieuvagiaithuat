# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

Với `routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]` ($n = 6$):

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn (`hi - lo + 1`) |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | `"Q1-07"` | `lo = mid = 2` | 6 |
| 2 | 2 | 5 | 3 | `"Q3-02"` | `lo = mid = 3` | 4 |
| 3 | 3 | 5 | 4 | `"TD-05"` | `lo = mid = 4` | 3 |
| 4 | 4 | 5 | 4 | `"TD-05"` | `lo = mid = 4` | 2 |
| 5 | 4 | 5 | 4 | `"TD-05"` | `lo = mid = 4` | 2 (đứng yên mãi) |

## 2. Câu hỏi soát lỗi trả lời "không"

- Câu hỏi 3: **"Đoạn từ `lo` đến `hi` có ngắn đi ít nhất một phần tử sau mỗi vòng không?"** trả lời **"không"** từ **vòng 4** trở đi (khi `lo = 4, hi = 5`, `mid = 4`, sau khi gán `lo = mid` thì `lo` vẫn là `4`, độ dài đoạn vẫn là `2`).
- Dòng lệnh gây ra: `lo = mid` (phải là `lo = mid + 1`).

## 3. Lỗi thứ hai (tra AA-00)

- Nếu chỉ sửa `lo = mid + 1` mà giữ nguyên `hi = mid`, khi chạy `find_route(routes, "AA-00")`:
  - Vòng 1: `lo = 0, hi = 5, mid = 2` (`"Q1-07" > "AA-00"`) -> `hi = 2` (độ dài 3)
  - Vòng 2: `lo = 0, hi = 2, mid = 1` (`"Q1-01" > "AA-00"`) -> `hi = 1` (độ dài 2)
  - Vòng 3: `lo = 0, hi = 1, mid = 0` (`"BT-02" > "AA-00"`) -> `hi = 0` (độ dài 1)
  - Vòng 4: `lo = 0, hi = 0, mid = 0` (`"BT-02" > "AA-00"`) -> `hi = 0` (độ dài vẫn là 1, lặp vô tận!).
- Hàm **không dừng** vì dòng lỗi thứ hai là `hi = mid` (phải là `hi = mid - 1`).

## 4. Vì sao Q1-07, BT-02, Q1-01 không bị treo

- `"Q1-07"`: nằm đúng tại `mid = 2` ngay vòng 1 nên `return 2` luôn.
- `"BT-02"` (vị trí `0`): vòng 1 `mid = 2` -> `hi = 2`; vòng 2 `mid = 1` -> `hi = 1`; vòng 3 `mid = 0` -> trúng `routes[0] == "BT-02"` nên `return 0` trước khi bị kẹt ở đoạn độ dài 1.
- `"Q1-01"` (vị trí `1`): vòng 1 `mid = 2` -> `hi = 2`; vòng 2 `mid = 1` -> trúng `routes[1] == "Q1-01"` nên `return 1`.

## 5. Vì sao hàm sau khi sửa luôn dừng

- Gọi độ dài đoạn hiện tại là $L = hi - lo + 1 \ge 1$ với $lo \le mid \le hi$.
- Nếu chưa tìm thấy tại `mid`:
  - Nhánh `routes[mid] < route` đặt `lo_mới = mid + 1`: độ dài mới $hi - (mid + 1) + 1 = hi - mid \le hi - lo < L$ (giảm ít nhất $1$).
  - Nhánh ngược lại đặt `hi_mới = mid - 1`: độ dài mới $(mid - 1) - lo + 1 = mid - lo \le hi - lo < L$ (giảm ít nhất $1$).
- Vì $L$ là số nguyên dương giảm ít nhất $1$ sau mỗi vòng, vòng lặp chắc chắn kết thúc (tìm thấy hoặc `lo > hi` trả `None`).

## 6. Số vòng nhiều nhất với 500 tuyến

- Với $n = 500$, sau mỗi vòng độ dài đoạn giảm ít nhất một nửa, số vòng nhiều nhất là $\lfloor \log_2 500 \rfloor + 1 = 8 + 1 = \mathbf{9}$ vòng (vì $2^8 = 256 < 500 < 512 = 2^9$).

## 7. Độ phức tạp

- **Thời gian**: $O(\log n)$ ở trường hợp trung bình và xấu nhất ($O(1)$ ở trường hợp tốt nhất nếu trúng ngay `mid` đầu tiên).
- **Bộ nhớ phụ**: $O(1)$ (chỉ dùng ba biến nguyên `lo`, `hi`, `mid`).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `find_route([], "Q1-01")` (list rỗng) | `None` | `None` (Đạt) |
| `find_route(["Q1-01"], "AA-00")` và `"ZZ-99"` (1 tuyến, nhỏ/lớn hơn) | `None`, `None` | `None`, `None` (Đạt) |
| `find_route(["Q1-01", "Q1-07"], "Q1-01")` và `"Q1-07"` (2 tuyến) | `0`, `1` | `0`, `1` (Đạt) |
| `find_route(ROUTES, "BT-02")` (tuyến đầu) | `0` | `0` (Đạt) |
| `find_route(ROUTES, "TD-11")` (tuyến cuối) | `5` | `5` (Đạt) |
| `find_route(ROUTES, "Q2-04")` (mã không có) | `None` | `None` (Đạt) |
