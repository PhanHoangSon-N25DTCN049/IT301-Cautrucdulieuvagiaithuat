# Phân tích và thiết kế: cước theo vùng và khối lượng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `table_error` | `limits` (`list[int]`), `fees` (`list[int]`) | `None` | Sai số lượng mức cước -> `"số mức cước phải nhiều hơn số ngưỡng một"`; có ngưỡng <= 0 hoặc không tăng ngặt -> `"ngưỡng phải dương và tăng dần"` |
| `quote` | `zone` (`str`), `weight` (`int`), `tables` (`dict`) | `int` (cước đồng) | Vùng lạ -> `"Vùng không hợp lệ: <vùng>"`; `weight <= 0` -> `"Khối lượng không hợp lệ: <weight>"`; bảng lỗi -> `"Bảng cước lỗi (<vùng>): <lý do>"` |
| `quote_many` | `orders` (`list[tuple]`), `tables` (`dict`) | `list[str]` từng dòng cước và dòng `"Tổng cước: <tổng>"` | Đơn lỗi in `"<mã> | lỗi: <thông báo>"` và không cộng vào tổng; `orders` rỗng trả `["Tổng cước: 0"]` |

## 2. Chọn bisect_left hay bisect_right

- Chọn **`bisect_left`** vì quy tắc **"đến ngưỡng"** gồm cả giá trị bằng ngưỡng vào mức thấp hơn (bên trái ngưỡng). `bisect_left(limits, w)` chèn vào **trước** phần tử bằng `w` trong `limits`, nên trả đúng chỉ số của mức thấp hơn.
- Bảng đối chiếu ở vùng **liên tỉnh** (`limits = [500, 1000, 2000, 3000, 5000]`, `fees = [32000, 37000, 45000, 52000, 68000, 90000]`):

| Gam (liên tỉnh) | bisect_left | bisect_right | Cước đúng |
|---|---|---|---|
| 500 | 0 | 1 | 32000 |
| 501 | 1 | 1 | 37000 |
| 3000 | 3 | 4 | 52000 |
| 3001 | 4 | 4 | 68000 |

## 3. Bảng lỗi [500, 500, 2000]

Với bảng lỗi `limits = [500, 500, 2000]`, `fees = [22000, 27000, 33000, 45000]`:
- Với `weight = 500`: `bisect_left([500, 500, 2000], 500)` trả về `0` -> `fees[0] = 22000`.
- Với `weight = 700`: `bisect_left([500, 500, 2000], 700)` trả về `2` -> `fees[2] = 33000`!
- Do ngưỡng `500` bị lặp hai lần, toàn bộ mức cước `fees[1] = 27000` (ứng với khoảng `(500, 500]` rỗng) bị **nhảy qua**, khiến kiện 700 g bị tính nhảy cóc lên mức `33000`. `bisect` không tự kiểm tra tính tăng ngặt nên vẫn trả ra một chỉ số hợp lệ nhưng sai nghĩa hoàn toàn.

## 4. Thiết kế quote và lưu đồ

- **Các bước của `quote(zone, weight, tables)`**:
  - **B1**: Chuẩn hóa `norm_zone = normalize(zone)`. Nếu `norm_zone not in tables` -> trả `f"Vùng không hợp lệ: {norm_zone}"`.
  - **B2**: Nếu `weight <= 0` -> trả `f"Khối lượng không hợp lệ: {weight}"`.
  - **B3**: Lấy `limits, fees = tables[norm_zone]`. Gọi `err = table_error(limits, fees)`; nếu `err is not None` -> trả `f"Bảng cước lỗi ({norm_zone}): {err}"`.
  - **B4**: Trả về `fees[bisect_left(limits, weight)]`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu quote"] --> B["norm_zone = normalize(zone)"]
      B --> C{"norm_zone in tables?"}
      C -- "Không" --> D["Trả: Vùng không hợp lệ"]
      C -- "Có" --> E{"weight <= 0?"}
      E -- "Có" --> F["Trả: Khối lượng không hợp lệ"]
      E -- "Không" --> G{"table_error != None?"}
      G -- "Có" --> H["Trả: Bảng cước lỗi"]
      G -- "Không" --> I["Trả fees[bisect_left(limits, weight)]"]
  ```

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `quote("nội thành", 500, TABLES)` và `501` (Bẫy 1) | `22000`, `27000` | `22000`, `27000` (Đạt) |
| `quote(" LIÊN TỈNH ", 120, TABLES)` và `"hải đảo"` (Bẫy 2) | `32000`, `"Vùng không hợp lệ: hải đảo"` | Khớp hoàn toàn |
| `quote("nội thành", 700, {"nội thành": ([500, 500, 2000], [1,2,3,4])})` (Bẫy 3) | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` | Khớp hoàn toàn |
| `table_error([500, 1000], [1, 2])` (Bẫy 3) | `"số mức cước phải nhiều hơn số ngưỡng một"` | Khớp hoàn toàn |
| `quote_many([], TABLES)` và `weight = 0` (Bẫy 4) | `["Tổng cước: 0"]`, `"Khối lượng không hợp lệ: 0"` | Khớp hoàn toàn |
| `quote_many` với `100.000` đơn (Bẫy 5) | Xong trong < 2 giây, tổng cước chính xác | Đạt (~0.1–0.2 giây) |

## 6. Độ phức tạp và kiểm tra bảng một lần

- Gọi $m$ là số đơn, $k$ là số ngưỡng mỗi bảng:
  - Mỗi lần `quote` riêng lẻ: `table_error` tốn $O(k)$ và `bisect_left` tốn $O(\log k)$, nên một lần gọi tốn $O(k)$. Nếu gọi `quote` $m$ lần trong `quote_many` sẽ tốn $O(m \cdot k)$ (làm chậm nếu $k$ lớn).
  - **Giải pháp kiểm tra mỗi bảng một lần**: Trong `quote_many`, kiểm tra `table_error` một lần cho mỗi vùng trong `tables` trước vòng lặp (tốn $O(V \cdot k)$ với $V$ là số vùng), rồi mỗi đơn trong $m$ đơn chỉ cần tra `checked_errors[norm_zone]` ($O(1)$) và `bisect_left` ($O(\log k)$). Tổng thời gian giảm xuống còn **$O(V \cdot k + m \log k)$**.
