# Phân tích lỗi: bảng giao nhanh nhất

## 1. Chạy tay lượt 1 của mã hiện tại

Dữ liệu ban đầu: `[35, 20, 50, 15, 40, 25]` ($n = 6$, `range(n - 2 - 0)` chạy `j` từ `0` đến `3`):

| j | Cặp so sánh | Đổi chỗ? | List sau bước |
|---|---|---|---|
| 0 | `(35, 20)` | Có | `[20, 35, 50, 15, 40, 25]` |
| 1 | `(35, 50)` | Không | `[20, 35, 50, 15, 40, 25]` |
| 2 | `(50, 15)` | Có | `[20, 35, 15, 50, 40, 25]` |
| 3 | `(50, 40)` | Có | `[20, 35, 15, 40, 50, 25]` |

- Sau lượt 1, cặp cuối `(50, 25)` bị bỏ qua nên phần tử lớn nhất `50` chưa về cuối; đơn `25` bị kẹt ở vị trí cuối qua tất cả các lượt:
  - Sau lượt 1: `[20, 35, 15, 40, 50, 25]` (`25` ở cuối)
  - Sau lượt 2: `[20, 15, 35, 40, 50, 25]` (`25` vẫn ở cuối)
  - Sau lượt 3: `[15, 20, 35, 40, 50, 25]` (`25` vẫn ở cuối)
  - Sau lượt 4 & 5: `[15, 20, 35, 40, 50, 25]` (`25` không bao giờ được xét)

## 2. Lỗi bỏ sót cặp

- Dòng gây lỗi: `for j in range(n - 2 - i):` (lẽ ra phải là `range(n - 1 - i)`).
- Với `range(n - 2 - i)`, cặp cuối cùng của phần chưa xếp (`j = n - 2 - i` so với `j + 1 = n - 1 - i`) luôn bị bỏ sót.
- Lỗi này đôi khi không làm sai kết quả nếu phần tử cuối cùng của list đã nằm đúng vị trí lớn nhất ngay từ đầu (ví dụ `[10, 15, 25, 20, 30, 45, 60]` có `60` ở cuối sẵn, và cặp lệch `(25, 20)` nằm ở đầu/giữa trong phạm vi `j <= 4`).

## 3. Lỗi không dừng sớm (giá trị swapped cuối mỗi lượt)

- Dòng gây lỗi: `swapped = False` đặt ngoài vòng lặp `for i in range(n - 1):` (lẽ ra phải đặt bên trong vòng lặp `for i`, ngay đầu mỗi lượt).
- Khi chạy mã hiện tại trên `[10, 15, 25, 20, 30, 45, 60]` ($n = 7$, tối đa 6 lượt):
  - Lượt 1 (`i = 0`): đổi `25` và `20` -> `swapped = True`
  - Lượt 2 (`i = 1`): không đổi chỗ -> nhưng `swapped` vẫn giữ nguyên là `True` (không dừng)
  - Lượt 3 (`i = 2`): `swapped = True`
  - Lượt 4 (`i = 3`): `swapped = True`
  - Lượt 5 (`i = 4`): `swapped = True`
  - Lượt 6 (`i = 5`): `swapped = True` -> chạy hết cả 6 lượt.

## 4. Vì sao bảng đã xếp vẫn báo đúng

- Với `[5, 10, 15]`, ngay ở lượt 1 không có cặp nào sai thứ tự nên `swapped` vẫn giữ giá trị `False` khởi tạo ban đầu. Điều kiện `if not swapped: break` đúng ngay sau lượt 1 nên trả về 1 lượt, che khuất lỗi đặt `swapped = False` ngoài vòng lặp.

## 5. Lỗi ứng với bước nào

- Đặt `swapped = False` ngoài vòng lặp: sai **B3** (hạ cờ đổi chỗ ở đầu mỗi lượt).
- Dùng `range(n - 2 - i)`: sai **B4** (đi qua từng cặp kề nhau của phần chưa xếp, từ đầu tới cuối).

## 6. Chạy tay sau khi sửa

Với `[10, 15, 25, 20, 30, 45, 60]`:
- **Lượt 1**: đổi chỗ 1 lần tại cặp `(25, 20)` -> `[10, 15, 20, 25, 30, 45, 60]`, `swapped = True`.
- **Lượt 2**: không có lần đổi chỗ nào (0 lần), `swapped = False` -> gặp `if not swapped: break` nên dừng ngay ở lượt 2.

## 7. Số phép so sánh tốt nhất, xấu nhất

- Với $n$ đơn đã xếp sẵn (chỉ chạy 1 lượt, $n - 1$ cặp): tốn **$n - 1$** phép so sánh. Với $n = 1.000$: **$999$** phép so sánh.
- Với $n$ đơn xếp ngược (chạy đủ $n - 1$ lượt): tốn **$\frac{n(n - 1)}{2}$** phép so sánh. Với $n = 1.000$: **$\frac{1000 \times 999}{2} = 499.500$** phép so sánh.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả và số lượt mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (list rỗng) | `[]`, `0` lượt | `[]`, `0` lượt (Đạt) |
| `[5, 10, 15]` (đã xếp) | `[5, 10, 15]`, `1` lượt | `[5, 10, 15]`, `1` lượt (Đạt) |
| `[10, 15, 25, 20, 30, 45, 60]` (lệch 1 cặp kề nhau) | `[10, 15, 20, 25, 30, 45, 60]`, `2` lượt | `[10, 15, 20, 25, 30, 45, 60]`, `2` lượt (Đạt) |
| `[50, 40, 30, 20, 10]` (xếp ngược) | `[10, 20, 30, 40, 50]`, `4` lượt | `[10, 20, 30, 40, 50]`, `4` lượt (Đạt) |
