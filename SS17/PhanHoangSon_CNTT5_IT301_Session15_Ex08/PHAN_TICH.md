# Phân tích lỗi: chọn cách xếp

## 1. Chạy tay count_out_of_order

Với `[75, 99, 99, 129, 149]` ($n = 5$), vòng lặp cũ `for k in range(5):` chạy `k = 0..4`:

| k | Cặp | Kết quả so sánh |
|---|---|---|
| 0 | `(75, 99)` | `75 >= 99` -> `False` (`count = 0`) |
| 1 | `(99, 99)` | `99 >= 99` -> `True` (`count = 1`) |
| 2 | `(99, 129)` | `99 >= 129` -> `False` (`count = 1`) |
| 3 | `(129, 149)` | `129 >= 149` -> `False` (`count = 1`) |
| 4 | `prices[4] >= prices[5]` | `IndexError: list index out of range` |

Lỗi xảy ra ở **`k = 4`** (phần tử cuối cùng không có phần tử kế tiếp `k + 1`).

## 2. Lỗi với giá bằng nhau

- Nếu chỉ sửa phạm vi vòng lặp thành `range(len(prices) - 1)`, list `[75, 99, 99, 129, 149]` vẫn đếm được **1** cặp lệch (do `99 >= 99` là `True`) và nhận gợi ý sai là `Gần xếp xong: Insertion sort` thay vì `Đã xếp: không cần xếp`.
- Dòng gây ra: `if prices[k] >= prices[k + 1]:` (phải là `>`).

## 3. Lỗi với list một phần tử

- Với `[120]` ($n = 1$), `bad = 0` và `len(prices) - 1 = 0`.
- Vì `if bad == len(prices) - 1:` được đặt **trước** `if bad == 0:`, điều kiện `0 == 0` đúng ngay nhánh đầu tiên và trả về `"Xếp ngược: đảo list"`.
- Cách sửa không cần thêm trường hợp riêng: đưa nhánh `if bad == 0: return "Đã xếp: không cần xếp"` lên **trước** `if bad == len(prices) - 1:`.

## 4. Danh sách lỗi và dữ liệu làm lộ

Có **3 lỗi** tất cả:

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| 1. Vượt chỉ số cuối list (`range(len(prices))`) | `for k in range(len(prices)):` | `[1]` (list 1 phần tử; `[]` không vào vòng lặp) |
| 2. Tính nhầm hai giá bằng nhau là lệch (`>=`) | `if prices[k] >= prices[k + 1]:` | `[5, 5]` (hai phần tử bằng nhau) |
| 3. Xếp sai thứ tự nhánh `if` cho list 1 phần tử | `if bad == len(prices) - 1:` đứng trước `if bad == 0:` | `[120]` (1 phần tử) |

## 5. List xếp ngược

- List xếp ngược (giảm chặt) gồm $n$ phần tử có **$n - 1$** cặp lệch (mọi cặp kề nhau đều sai thứ tự).
- Chỉ cần đảo list (`O(n)`, đổi chỗ $n // 2$ cặp) thay vì chạy Bubble sort ($O(n^2)$). Với $n = 1.000$, Bubble sort tốn $\frac{1000 \times 999}{2} = 499.500$ phép so sánh, chậm hơn rất nhiều so với đảo ngược mảng trực tiếp.

## 6. Chi phí đo trước

- `count_out_of_order` duyệt đúng một lượt $n - 1$ cặp kề nhau, tốn **$n - 1$** phép so sánh ($O(n)$).
- Với list gần xếp xong (chỉ lệch 1–2 phần tử kề nhau), Insertion sort cũng chỉ tốn khoảng $n - 1$ đến $n + 1$ phép so sánh, nhưng nếu list đã xếp sẵn thì việc đo trước giúp bỏ qua bước xếp; còn nếu list xếp ngược thì phát hiện để đảo list trong $O(n)$ thay vì $O(n^2)$, và nếu xáo trộn thì chuyển sang `sorted()` ($O(n \log n)$) ngay. Do đó chi phí $O(n)$ để phân loại trước là hoàn toàn xứng đáng.

## 7. Một cặp lệch mà vẫn tốn nhiều

- Ví dụ với $n = 6$: `[20, 30, 40, 50, 60, 10]` chỉ có đúng **1** cặp lệch là `(60, 10)` ở cuối.
- Tuy nhiên khi chạy Insertion sort: 4 phần tử đầu (`30, 40, 50, 60`) mỗi phần tử tốn 1 phép so sánh (4 phép), riêng phần tử `10` ở cuối phải dịch và so sánh ngược qua cả 5 phần tử đứng trước (`60, 50, 40, 30, 20`), tốn thêm 5 phép. Tổng cộng tốn **$4 + 5 = 9$** phép so sánh (với $n$ bất kỳ là $2n - 3$ phép so sánh; nếu có nhiều phần tử nhỏ ở cuối thì vẫn chậm).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (rỗng) | `0 | Đã xếp: không cần xếp` | `0 | Đã xếp: không cần xếp` (Đạt) |
| `[120]` (một phần tử) | `0 | Đã xếp: không cần xếp` | `0 | Đã xếp: không cần xếp` (Đạt) |
| `[5, 5]` (hai phần tử bằng nhau) | `0 | Đã xếp: không cần xếp` | `0 | Đã xếp: không cần xếp` (Đạt) |
| `[20, 10]` (hai phần tử giảm dần) | `1 | Xếp ngược: đảo list` | `1 | Xếp ngược: đảo list` (Đạt) |
| `[75, 99, 99, 129, 149]` (có giá trùng đã xếp) | `0 | Đã xếp: không cần xếp` | `0 | Đã xếp: không cần xếp` (Đạt) |
| `[259, 99, 389, 149, 459, 129]` (xáo trộn) | `3 | Xáo trộn: sorted()` | `3 | Xáo trộn: sorted()` (Đạt) |
