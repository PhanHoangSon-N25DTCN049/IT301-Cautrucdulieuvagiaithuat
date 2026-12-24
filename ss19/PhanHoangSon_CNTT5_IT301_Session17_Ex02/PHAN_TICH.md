# Phân tích lỗi: xếp giá vé bằng Merge sort

## 1. Cây chia của mã hiện tại

Với `[290, 250, 310, 250, 275, 330, 265]` ($n = 7$):
- Gốc `[290, 250, 310, 250, 275, 330, 265]`, `mid = 3`:
  - Trái `a[:3]` = `[290, 250, 310]` (mất phần tử `a[3] = 250`)
    - `mid = 1`: Trái `[290]`, Phải `a[2:] = [310]` (mất phần tử `a[1] = 250`)
  - Phải `a[4:]` = `[275, 330, 265]`
    - `mid = 1`: Trái `[275]`, Phải `a[2:] = [265]` (mất phần tử `a[1] = 330`)
- Tổng cộng bị mất **3 phần tử**: `250`, `250`, `330`, nên kết quả chỉ còn 4 phần tử `[265, 275, 290, 310]`.

## 2. Lỗi làm mất phần tử

- Dòng gây lỗi: `right = merge_sort(a[mid + 1:])` (lẽ ra phải là `a[mid:]`).
- Lỗi này trái với **B3** (nửa phải là các phần tử **từ** `mid` tới cuối).
- List một phần tử không bị ảnh hưởng vì dừng ngay ở điều kiện cơ sở `if len(a) == 1: return a[:]` trước khi chia.

## 3. Lỗi với tuyến chưa mở bán

Với `merge_sort([])`, vì điều kiện cơ sở chỉ kiểm tra `len(a) == 1`, list rỗng (`len(a) == 0`) không dừng mà tiếp tục chia vô tận:

| Lần gọi | len(a) | mid | Nửa trái | Nửa phải |
|---|---|---|---|---|
| 1 | 0 | 0 | `[]` | `[]` |
| 2 | 0 | 0 | `[]` | `[]` |
| 3 | 0 | 0 | `[]` | `[]` |

Trong ba câu hỏi kiểm tra đệ quy, cả **cơ sở đúng?** (thiếu `len(a) == 0`) và **mỗi lời gọi tiến về cơ sở?** (kích thước vẫn là 0, không tiến về 1) đều trả lời **"không"**.

## 4. Đầu vào khác gọi đệ quy mãi

- Mọi list có **2 phần tử** (ví dụ `[290, 250]`): `len(a) = 2`, `mid = 1`, nửa trái `a[:1]` có 1 phần tử (dừng), nhưng nửa phải `a[mid + 1:] = a[2:] = []` (list rỗng!), dẫn đến gọi `merge_sort([])` và lặp vô tận `RecursionError`.

## 5. Cây chia và các lần trộn sau khi sửa

Cây chia của `[290, 250, 310, 250, 275, 330, 265]`:
- `[290, 250, 310, 250, 275, 330, 265]` (`mid = 3`)
  - Trái `[290, 250, 310]` (`mid = 1`): `[290]` và `[250, 310]` (`[250]`, `[310]`)
  - Phải `[250, 275, 330, 265]` (`mid = 2`): `[250, 275]` (`[250]`, `[275]`) và `[330, 265]` (`[330]`, `[265]`)

Các lần trộn và số phép so sánh:
1. `merge([250], [310])` -> `[250, 310]` (1 phép so sánh)
2. `merge([290], [250, 310])` -> `[250, 290, 310]` (2 phép so sánh: 290 vs 250, 290 vs 310)
3. `merge([250], [275])` -> `[250, 275]` (1 phép so sánh)
4. `merge([330], [265])` -> `[265, 330]` (1 phép so sánh)
5. `merge([250, 275], [265, 330])` -> `[250, 265, 275, 330]` (3 phép so sánh)
6. `merge([250, 290, 310], [250, 265, 275, 330])` -> `[250, 250, 265, 275, 290, 310, 330]` (5 phép so sánh)

Tổng số phép so sánh: $1 + 2 + 1 + 1 + 3 + 5 = 13$ phép so sánh.

## 6. Vì sao trả a[:]

- Để đảm bảo hàm luôn trả về **list mới**, không dùng chung tham chiếu với list đầu vào `a`. Nếu trả về `a` trực tiếp với list 1 phần tử:
  ```python
  data = [280]
  result = merge_sort(data)
  result.append(1)
  # Nếu trả về a thì data cũng bị đổi thành [280, 1]; trả a[:] thì data vẫn là [280].
  ```

## 7. Độ sâu đệ quy

- Khi $n = 7$: $\lceil \log_2 7 \rceil = 3$ (tính cả lời gọi gốc là 4 tầng hàm trên stack).
- Khi $n = 4.000$: $\lceil \log_2 4000 \rceil = 12$ (vì $2^{11} = 2048 < 4000 \le 4096 = 2^{12}$), rất nhỏ so với giới hạn stack mặc định của Python (~1000).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (list rỗng) | `[]` | `[]` (Đạt) |
| `[300]` (một phần tử) | `[300]` | `[300]` (Đạt) |
| `[300, 200]` (hai phần tử giảm dần) | `[200, 300]` | `[200, 300]` (Đạt) |
| `[290, 250, 310, 250, 275, 330, 265]` (có giá trùng) | `[250, 250, 265, 275, 290, 310, 330]` | `[250, 250, 265, 275, 290, 310, 330]` (Đạt) |
