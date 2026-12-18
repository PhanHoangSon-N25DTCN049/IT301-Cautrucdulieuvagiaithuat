# Phân tích lỗi: bảng tài xế tự mở rộng

## 1. Chạy tay kịch bản (mã hiện tại)

| Lệnh put | _size | _capacity | load_factor() | Gọi _resize? |
|---|---|---|---|---|
| 1 (`TX1001`) | 1 | 8 | 0 | Không |
| 2 (`TX1002`) | 2 | 8 | 0 | Không |
| 3 (`TX1003`) | 3 | 8 | 0 | Không |
| 4 (`TX1004`) | 4 | 8 | 0 | Không |
| 5 (`TX1005`) | 5 | 8 | 0 | Không |
| 6 (`TX1006`) | 6 | 8 | 0 | Không |
| 7 (`TX1007`) | 7 | 8 | 0 | Không |
| 8 (`TX1008`) | 8 -> 24 | 8 -> 16 -> 32 | 1 -> 0 | Có (2 lần lồng nhau) |
| 9 (`TX1009`) | 25 | 32 | 0 | Không |
| 10 (`TX1010`) | 26 | 32 | 0 | Không |
| 11 (`TX1011`) | 27 | 32 | 0 | Không |
| 12 (`TX1012`) | 28 | 32 | 0 | Không |
| 13 (`TX1013`) | 29 | 32 | 0 | Không |

## 2. Phép chia trong load_factor và lần mở rộng đầu

- `load_factor()` dùng phép chia lấy phần nguyên `//` (`self._size // self._capacity`), nên khi `_size < _capacity` kết quả luôn bằng `0`, chỉ khi `_size == _capacity` mới bằng `1`.
- Với điều kiện `>= 0.75`, bảng 8 ô chỉ kích hoạt mở rộng lần đầu ở tài xế thứ **8** (khi `8 // 8 = 1 >= 0.75`), muộn hơn đặc tả (tài xế thứ 7).

## 3. put bên trong _resize

- Trong `_resize()` của mã cũ, mỗi lần gọi `self.put(pair[0], pair[1])` lại làm `self._size += 1` thêm một lần nữa dù chỉ đang di chuyển cặp cũ sang bảng mới.
- Ở lần mở rộng đầu tiên tại tài xế thứ 8 (`_size = 8`, `_capacity` tăng lên 16):
  - `put` được gọi cho 8 cặp cũ, làm `_size` tăng từ 8 lên 16.
  - Ngay tại cặp thứ 8 (khi `_size = 16`, `_capacity = 16`), `load_factor()` trả về `1 >= 0.75`, kích hoạt tiếp một lần `_resize()` lồng bên trong.
  - Chuỗi gọi: `put(TX1008)` -> `_resize()` (8 -> 16 ô) -> `put(...)` cặp thứ 8 -> `_resize()` (16 -> 32 ô) -> chèn 8 cặp hiện có, làm `_size` nhảy lên `24`.

## 4. Chỉ sửa phép chia thì còn lỗi gì

- Nếu chỉ đổi `//` thành `/` mà giữ `_resize()` gọi `self.put(...)`:
  - Tại tài xế thứ 7 (`7 / 8 = 0.875 >= 0.75`), `_resize()` chạy (8 -> 16 ô), gọi `put` 7 lần làm `_size` tăng từ 7 lên `14`.
  - Lúc này `14 / 16 = 0.875 >= 0.75` nên `_resize()` lại bị gọi tiếp (16 -> 32 ô), `_size` tăng thêm thành `28` (hoặc tiếp tục sai lệch nghiêm trọng).
  - Lỗi còn lại: `_size` bị nhân lên sai lệch và xảy ra mở rộng dây chuyền ngoài ý muốn.

## 5. > 0.75 hay >= 0.75

- Với `>= 0.75`, bảng 8 ô mở rộng ngay ở tài xế thứ **6** (`6 / 8 = 0.75`), sớm hơn đặc tả (`> 0.75` là tài xế thứ **7**).
- Với 1.000 tài xế, cả hai điều kiện đều cho số ô cuối cùng là **2048** ô (nhưng các mốc mở rộng ở `>= 0.75` luôn sớm hơn 1 phần tử ở mỗi ngưỡng).

## 6. Số lần mở rộng và số cặp băm lại với 100 tài xế

- Sau khi sửa đúng đặc tả (`> 0.75`), với 100 tài xế bảng mở rộng **5 lần**:
  - Tài xế thứ **7** (8 -> 16 ô, băm lại 7 cặp)
  - Tài xế thứ **13** (16 -> 32 ô, băm lại 13 cặp)
  - Tài xế thứ **25** (32 -> 64 ô, băm lại 25 cặp)
  - Tài xế thứ **49** (64 -> 128 ô, băm lại 49 cặp)
  - Tài xế thứ **97** (128 -> 256 ô, băm lại 97 cặp)
- Tổng số cặp được băm lại: $7 + 13 + 25 + 49 + 97 = 191$ cặp.

## 7. Gấp đôi hay cộng thêm 8 ô

- Gấp đôi số ô giúp tổng chi phí băm lại cho $n$ lần thêm là $O(n)$ (chi phí trung bình khấu hao mỗi lần `put` là $O(1)$). Nếu chỉ cộng thêm hằng số 8 ô, số lần mở rộng tăng tuyến tính theo $n$ và tổng số lần băm lại trở thành $O(n^2)$.
- Với 1.000 tài xế:
  - Gấp đôi số ô: chỉ mở rộng **8 lần** (tới 2.048 ô).
  - Cộng thêm 8 ô mỗi lần: phải mở rộng tới **166 lần** (tới 1.336 ô), băm lại hàng trăm nghìn lượt.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Thêm 6 tài xế (`TX1001`..`TX1006`) | 8 ô, `size() == 6`, `load_factor() == 0.75` | Đạt (8 ô, size 6, 0.75) |
| Thêm 7 tài xế (`TX1001`..`TX1007`) | 16 ô, `size() == 7`, `load_factor() == 0.4375` | Đạt (16 ô, size 7, 0.4375) |
| Cập nhật tên 20 lần một tài xế (`TX1001`) | Vẫn 8 ô, `size() == 6`, giữ tên mới nhất | Đạt |
| Thêm 100 tài xế (`TX1001`..`TX1100`) | 256 ô, `size() == 100`, mọi cặp nằm đúng `_index(key)` | Đạt |
| Tra mã không có (`get("TX9999")`) | Trả về `None` (hoặc `default`) | Đạt |
