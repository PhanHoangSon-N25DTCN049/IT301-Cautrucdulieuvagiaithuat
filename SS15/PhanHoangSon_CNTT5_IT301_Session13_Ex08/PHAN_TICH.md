# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)

| Lần hỏi | Khóa | Gọi dịch vụ? | _cache sau lần hỏi |
|---|---|---|---|
| `quote(5.2, "Bike")` | `5` | Có (`35400`) | `{5: 35400}` |
| `quote(5.2, "Car")` | `5` | Không | `{5: 35400}` |
| `quote(5.8, "Bike")` | `5` | Không | `{5: 35400}` |
| `quote(5.24, "Bike")` | `5` | Không | `{5: 35400}` |

## 2. Khóa thiếu loại xe; vì sao không dùng list

- Khóa cũ chỉ là `int(distance_km)` nên thiếu thông tin `vehicle` (loại xe). Vì vậy `Car` 5,2 km trùng khóa `5` với `Bike` 5,2 km và trả về nhầm giá của `Bike` (`35400`).
- Không thể dùng `list` `[quãng đường, loại xe]` làm khóa `dict` vì `list` là kiểu có thể thay đổi (mutable), không băm được (unhashable) và sẽ gây `TypeError: unhashable type: 'list'`. Phải dùng `tuple` `(round(distance_km, 1), vehicle)` vì `tuple` bất biến và hashable.

## 3. int hay round

- `int(distance_km)` cắt bỏ toàn bộ phần thập phân:
  - `5.2`, `5.24`, `5.25`, `5.8` đều cho `5` (cả 4 giá trị trùng khóa).
- `round(distance_km, 1)` làm tròn đến 0,1 km (Python dùng làm tròn tới số chẵn gần nhất ở `.x5`):
  - `5.2` -> `5.2`, `5.24` -> `5.2` (trùng khóa `5.2`), `5.25` -> `5.2` (do 2 là số chẵn), `5.8` -> `5.8` (khác khóa).

## 4. Gọi dịch vụ với quãng đường nào

- Nếu gọi `self._service.price(distance_km, vehicle)` bằng quãng đường gốc chưa làm tròn thì giá lưu trong `_cache` phụ thuộc vào **lần hỏi đầu tiên** rơi vào khóa đó.
- Ví dụ với cùng khóa `(5.2, "Car")`:
  - Hỏi `5.24` trước rồi `5.2`: `price(5.24, "Car")` cho `91300`, lưu `91300` cho cả `5.2`.
  - Hỏi `5.2` trước rồi `5.24`: `price(5.2, "Car")` cho `90700`, lưu `90700` cho cả `5.24`.
- Gọi dịch vụ với quãng đường đã làm tròn `round(distance_km, 1)` đảm bảo kết quả nhất quán, không phụ thuộc thứ tự hỏi.

## 5. clear và clear()

- `self._cache.clear` chỉ là tham chiếu tới đối tượng phương thức `clear` của `dict`, không thực thi lệnh gọi hàm nên Python không báo lỗi cú pháp hay ngoại lệ, nhưng `_cache` không hề bị xóa.
- Cách sửa: thêm dấu ngoặc `self._cache.clear()` để gọi phương thức xóa toàn bộ phần tử trong `_cache`.

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

- Trong kịch bản (4 lần hỏi đầu + 1.000 lần hỏi `Car` 5,2 km + 1 lần hỏi sau `reset()` = **1.005** lần hỏi giá):
  - Sau khi sửa, số lần gọi dịch vụ thực tế là **4 lần** (3 lần trước `reset()` và 1 lần sau `reset()`).
  - Nếu không có bộ nhớ đệm: phải gọi dịch vụ **1.005 lần**.
  - Với mỗi lần gọi tốn 300 ms, thời gian tiết kiệm được là: $(1005 - 4) \times 300\text{ ms} = 300.300\text{ ms} = 300,3\text{ giây}$ (~5 phút).

## 7. Kích thước bộ nhớ đệm

- Bộ nhớ đệm có giới hạn tự nhiên theo số lượng cặp `(quãng đường làm tròn 0,1 km, loại xe)` phổ biến, nhưng nếu chạy lâu với quãng đường quá dài/lạ vẫn nên có chính sách giới hạn hoặc xóa định kỳ.
- Ước lượng với quãng đường từ `0.1` đến `50.0` km (500 mức 0,1 km) và 2 loại xe (`Bike`, `Car`): tối đa $500 \times 2 = 1.000$ khóa (rất nhỏ).
- Bộ nhớ đệm không đáng dùng khi dữ liệu đầu vào ít lặp lại (tỉ lệ trúng cache thấp), dữ liệu thay đổi liên tục khiến phải `reset()` quá thường xuyên, hoặc chi phí tính trực tiếp nhỏ hơn chi phí quản lý cache.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Cùng quãng đường 2 loại xe: `(5.2, "Bike")`, `(5.2, "Car")` | `35400` và `90700`, `calls == 2` | Đạt |
| Hai quãng đường cùng làm tròn 0,1 km: `(5.2, "Bike")`, `(5.24, "Bike")` | Cả hai trả `35400`, `calls == 1` | Đạt |
| Đổi `surge = 1.5`, gọi `reset()`, hỏi `(5.2, "Car")` | `size() == 0` sau reset, trả `136100` | Đạt |
| Đổi `surge = 1.5` nhưng **không** `reset()`, hỏi `(5.2, "Car")` | Vẫn trả giá cũ `90700` từ cache (chứng minh vai trò của `reset()`) | Đạt |
| Hỏi `(5.2, "Car")` 1.000 lần liên tiếp | Chỉ gọi dịch vụ 1 lần, `size() == 1` | Đạt |
