# Phân tích lỗi: đối soát hai khoản đặt cọc

## 1. Chạy tay mã hiện tại (khoản chuyển 700)

Với `amounts = [900, 350, 1250, 600, 350, 800]`, `transfer = 700`:

| j | amounts[j] | seen lúc tra | need | Có trong seen? |
|---|---|---|---|---|
| 0 | 900 | `[900]` | `-200` | Không |
| 1 | 350 | `[900, 350]` | `350` | **Có** (chính `amounts[1]`) -> trả về `(1, 1)` sai! |

## 2. Lỗi ghép một đơn với chính nó

- Dòng gây lỗi: `seen.append(amounts[j])` đặt **trước** khi kiểm tra `if need in seen:`.
- Lỗi này trái với giải thuật **B4–B5** (tra trước, ghi sau): lúc tra, `seen` chỉ được chứa các phần tử đứng trước `j`.
- Khoản `1500` và `1600` không lộ lỗi này vì trong sổ không có đơn nào bằng một nửa khoản chuyển (`750` hoặc `800` chỉ xuất hiện ở cuối `j = 5` sau khi đã tìm thấy cặp ở `j = 2, 3`), nên khi ghép `need == amounts[j]` không xảy ra ở các bước đầu.

## 3. Vì sao một vòng lặp mà vẫn O(n²)

- Với `seen` là `list`, phép kiểm tra `need in seen` phải duyệt tuần tự qua tối đa $j$ phần tử đã lưu.
- Với $n = 60.000$ đơn không khớp, tổng số phép so sánh qua các bước là $0 + 1 + 2 + \dots + (n - 1) = \frac{60000 \times 59999}{2} \approx \mathbf{1,8 \times 10^9}$ phép so sánh.
- Vì bên trong vòng `for` ($n$ lần) chứa thao tác `need in seen` tốn $O(n)$, tổng độ phức tạp của hàm là **$O(n^2)$**.

## 4. Ghi gì vào từ điển

- Phải ghi `seen[amounts[j]] = j` (ánh xạ **số tiền -> vị trí trong sổ**) vì đầu ra yêu cầu trả về cặp chỉ số `(i, j)` của hai đơn trong sổ gốc. Nếu chỉ dùng `set` lưu số tiền thì chỉ biết có tồn tại hay không chứ không lấy được chỉ số `i` trong $O(1)$.

## 5. Chạy tay sau khi sửa (khoản chuyển 700)

- `j = 0`: `amounts[0] = 900`, `need = -200` (không có) -> `seen = {900: 0}`.
- `j = 1`: `amounts[1] = 350`, `need = 350` (không có trong `{900: 0}`) -> `seen = {900: 0, 350: 1}`.
- `j = 2`: `amounts[2] = 1250`, `need = -550` (không có) -> `seen = {900: 0, 350: 1, 1250: 2}`.
- `j = 3`: `amounts[3] = 600`, `need = 100` (không có) -> `seen = {900: 0, 350: 1, 1250: 2, 600: 3}`.
- `j = 4`: `amounts[4] = 350`, `need = 350` (**có** trong `seen` với `seen[350] = 1`) -> dừng ở **`j = 4`**, trả về **`((1, 4), 5)`**.

## 6. Sổ có nhiều đơn cùng số tiền

- Khi `j = 4`, `seen[350]` đang là **`1`** (vị trí của đơn `350` đầu tiên).
- Nếu sổ có ba đơn `350` (ví dụ tại vị trí `1, 4, 5`), hàm vẫn trả về cặp đầu tiên ghép được là **`(1, 4)`** ngay khi gặp đơn `350` thứ hai ở `j = 4`.

## 7. Độ phức tạp, so với hai con trỏ

- Sau khi sửa dùng `dict`:
  - **Thời gian**: $O(n)$ trung bình (mỗi vòng tra và ghi `dict` tốn $O(1)$ trung bình).
  - **Bộ nhớ phụ**: $O(n)$ để lưu `seen`.
- **Vì sao không xếp sổ rồi dùng hai con trỏ**: Xếp lại `amounts` sẽ làm **mất vị trí gốc** trong sổ (hoặc phải tạo bản sao kèm chỉ số gốc tốn $O(n \log n)$ thời gian và $O(n)$ bộ nhớ), chậm hơn phương pháp dùng bảng băm $O(n)$ một lượt.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `find_two_deposits([], 1500)` (sổ rỗng) | `(None, 0)` | `(None, 0)` (Đạt) |
| `find_two_deposits([900], 1800)` (một đơn) | `(None, 1)` | `(None, 1)` (Đạt) |
| `find_two_deposits([900, 900], 1800)` (hai đơn cùng số tiền) | `((0, 1), 2)` | `((0, 1), 2)` (Đạt) |
| `find_two_deposits([900, 350, 1250], 1800)` (bằng 2 lần 1 đơn duy nhất) | `(None, 3)` | `(None, 3)` (Đạt) |
| `find_two_deposits([100, 200, 300], 1000)` (không có cặp) | `(None, 3)` | `(None, 3)` (Đạt) |
