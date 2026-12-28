# Phân tích lỗi: cước giao theo khối lượng

## 1. Bảng tra chín kiện

| Khối lượng (g) | bisect_right | bisect_left | Cước mã hiện tại | Cước đúng |
|---|---|---|---|---|
| 350 | 0 | 0 | 22000 | 22000 |
| 500 | 1 | 0 | 27000 | 22000 |
| 501 | 1 | 1 | 27000 | 27000 |
| 1000 | 2 | 1 | 33000 | 27000 |
| 2000 | 3 | 2 | 45000 | 33000 |
| 5000 | 4 | 3 | 60000 | 45000 |
| 7200 | 4 | 4 | 60000 | 60000 |
| 0 | 0 | 0 | 22000 | `Khối lượng không hợp lệ: 0` |
| -50 | 0 | 0 | 22000 | `Khối lượng không hợp lệ: -50` |

## 2. Vì sao kiện 500 g lên mức trên

- Theo định nghĩa, `bisect_right(LIMITS, 500)` trả về vị trí chèn **sau** mọi phần tử bằng `500` trong `LIMITS = [500, 1000, 2000, 5000]`. Vì `LIMITS[0] == 500`, `bisect_right` trả về chỉ số **`1`** thay vì `0`, dẫn đến tra `FEES[1] = 27000` (mức trên).

## 3. Vì sao kiểm thử trước không lộ lỗi

- Hai hàm `bisect_left` và `bisect_right` chỉ cho kết quả khác nhau khi giá trị cần tìm **có mặt đúng trong `LIMITS`**. Với các giá trị "lẻ" không trùng ngưỡng (`350`, `501`, `7200`), cả hai hàm đều trả cùng một chỉ số (`0`, `1`, `4`), nên đợt kiểm thử trước không phát hiện ra lỗi.

## 4. Chọn bisect_left hay bisect_right

- **Quy tắc chọn**:
  - Dùng `bisect_left` khi giá trị bằng ngưỡng thuộc **mức thấp hơn** (bên trái ngưỡng, quy tắc "đến ngưỡng": `<= limit`).
  - Dùng `bisect_right` khi giá trị bằng ngưỡng thuộc **mức cao hơn** (bên phải ngưỡng, quy tắc "từ ngưỡng trở lên": `>= limit`, như bảng xếp loại điểm ở Lesson 04).
- Vì bảng cước GHN quy định "**đến** 500 g" (500 g vẫn ở mức 0), nên phải dùng **`bisect_left`**.

## 5. Chặn khối lượng không dương

- Cần thêm kiểm tra ở ngay đầu hàm `shipping_fee(weight)` **trước** khi tra `LIMITS`:
  ```python
  if weight <= 0:
      return f"Khối lượng không hợp lệ: {weight}"
  ```
- Phải đặt trước lệnh tra bảng vì nếu để `0` hoặc `-50` đi qua `bisect_left(LIMITS, weight)`, hàm sẽ trả chỉ số `0` và tính nhầm cước `22000` đồng.

## 6. Nếu đổi quy tắc

- Nếu công ty đổi quy tắc thành "**từ 500 g trở lên** tính 27.000 đồng" (bằng ngưỡng thuộc mức trên), thì hàm phù hợp là **`bisect_right`**, và kiện 500 g khi đó sẽ tính **`27000`** đồng (`FEES[1]`).

## 7. Độ phức tạp

- Với $k$ mức cước (`len(LIMITS) = k - 1`):
  - `bisect_left` dùng tìm kiếm nhị phân nên độ phức tạp thời gian là **$O(\log k)$**.
  - Chuỗi `if ... elif` gồm $k$ nhánh kiểm tra tuần tự tốn **$O(k)$**.
  - Khi $k$ nhỏ thì cả hai đều rất nhanh, nhưng khi bảng có nhiều bậc ngưỡng thì `bisect` vừa nhanh hơn ($O(\log k)$) vừa tách biệt dữ liệu (`LIMITS`, `FEES`) khỏi mã lệnh.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `1`, `500`, `1000`, `2000`, `5000` (biên dưới & các ngưỡng) | `22000`, `22000`, `27000`, `33000`, `45000` | Đạt |
| `501`, `1001`, `2001`, `5001` (ngưỡng + 1 g) | `27000`, `33000`, `45000`, `60000` | Đạt |
| `0` (0 gam) | `"Khối lượng không hợp lệ: 0"` | Đạt |
| `-50` (số âm) | `"Khối lượng không hợp lệ: -50"` | Đạt |
