# Phân tích lỗi: báo giá kỳ lưu trú theo giá từng đêm

## 1. Mảng cộng dồn hiện tại và mảng đúng

- Mảng `build_prefix(nightly)` hiện tại: `[800, 1600, 2550, 3750, 4950, 5750, 6500]` (độ dài 7, thiếu phần tử `0` ở đầu).
- Mảng đúng: `[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]` (độ dài 8, `prefix[0] = 0`).
- Khác nhau ở phần tử mở đầu `0`, làm toàn bộ chỉ số `k` của mã hiện tại bị lệch đi 1 vị trí (`prefix[k]` là tổng $k + 1$ đêm thay vì $k$ đêm).

## 2. stay_total(prefix, 2, 5) đang cộng những đêm nào

- Với mảng cũ, `prefix[5] = 5750` (tổng đêm 0..5) và `prefix[2] = 2550` (tổng đêm 0..2).
- `prefix[5] - prefix[2] = 5750 - 2550 = 3200` thực chất đang cộng **đêm 3, đêm 4 và đêm 5** (`1200 + 1200 + 800 = 3200`), bị dịch sang phải 1 đêm so với 3 đêm đúng là đêm 2, 3, 4 (`950 + 1200 + 1200 = 3350`).

## 3. IndexError khi đặt cả tuần; ví dụ đúng do may mắn

- Nhận `0`, trả `7`: vì `prefix` cũ chỉ có 7 phần tử (chỉ số `0..6`), nên `prefix[7]` gây `IndexError: list index out of range`.
- Nhận `0`, trả `1`: `prefix[1] - prefix[0] = 1600 - 800 = 800`, thực chất đang lấy giá của **đêm 1** thay vì **đêm 0**; trùng hợp là cả đêm 0 và đêm 1 đều có giá `800` nên kết quả tiền vẫn là `800`. Nếu đêm 1 có giá `950`, dòng đó sẽ in sai là `Nhận 0, trả 1: 2 đêm, 950 nghìn đồng`.

## 4. Lỗi số đêm

- Dòng gây lỗi: `nights = checkout - checkin + 1` (lẽ ra là `checkout - checkin`).
- Khách nhận `2`, trả `5` chỉ ở **3 đêm**: đêm 2 (`950`), đêm 3 (`1200`) và đêm 4 (`1200`); ngày trả phòng (ngày 5) không tính đêm.

## 5. Chạy tay sau khi sửa

Với `prefix = [0, 800, 1600, 2550, 3750, 4950, 5750, 6500]`:
- `stay_total(prefix, 5, 6)` = `prefix[6] - prefix[5]` = `5750 - 4950` = **`800`**.
- `stay_total(prefix, 0, 7)` = `prefix[7] - prefix[0]` = `6500 - 0` = **`6500`**.

## 6. 10.000 lượt báo giá trên 365 đêm

- Nếu cộng lại từ đầu mỗi lượt (trường hợp xấu nhất 365 đêm tốn 364 phép cộng): $10.000 \times 364 = 3.640.000$ phép cộng.
- Dùng mảng cộng dồn: dựng `prefix` 1 lần tốn $365$ phép cộng, $10.000$ lượt báo giá mỗi lượt 1 phép trừ = $10.000$ phép tính (tổng cộng chỉ ~10.365 phép tính, nhanh hơn hàng trăm lần).

## 7. Độ phức tạp

- `build_prefix(nightly)`: $O(n)$ thời gian, $O(n)$ bộ nhớ phụ cho list `prefix` độ dài $n + 1$.
- `stay_total(prefix, checkin, checkout)`: $O(1)$ thời gian (chỉ 1 phép trừ), $O(1)$ bộ nhớ phụ.

## 8. Bộ dữ liệu thử

| Nhận, trả | Kết quả mong đợi (cộng tay) | Kết quả sau khi sửa |
|---|---|---|
| `(0, 1)` (1 đêm đầu tuần) | `Nhận 0, trả 1: 1 đêm, 800 nghìn đồng` | Đạt |
| `(3, 4)` (1 đêm cuối tuần) | `Nhận 3, trả 4: 1 đêm, 1200 nghìn đồng` | Đạt |
| `(0, 7)` (cả tuần) | `Nhận 0, trả 7: 7 đêm, 6500 nghìn đồng` | Đạt |
| `(6, 7)` (đêm cuối cùng) | `Nhận 6, trả 7: 1 đêm, 750 nghìn đồng` | Đạt |
| `(1, 3)` (2 đêm khác giá: 800 + 950) | `Nhận 1, trả 3: 2 đêm, 1750 nghìn đồng` | Đạt |
