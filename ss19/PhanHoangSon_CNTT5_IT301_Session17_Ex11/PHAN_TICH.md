# Phân tích và thiết kế: phân trang kết quả tìm chuyến

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `page_count` | `total` (`int` >= 0), `size` (`int` >= 1) | `int`: tổng số trang | `total == 0` -> `0` |
| `get_page` | `trips` (`list[tuple]`), `criterion` (`str`), `page` (`int`), `size` (`int`) | `list[str]` các dòng của trang `page` (số thứ tự trên toàn bảng) | Bẫy 2 (trang cuối thiếu): trả đúng số dòng còn lại; Bẫy 3 (`page` ngoài `[1, total_pages]`): `["Trang <page> không tồn tại (có <total_pages> trang)"]`; Bẫy 4 (thứ tự kiểm tra): `size` ngoài `1..50` -> `["Kích thước trang phải từ 1 đến 50"]`, tiêu chí sai -> `["Tiêu chí không hợp lệ: <tên>"]`, `trips` rỗng -> `["Không có chuyến"]` |

## 2. Công thức số trang và vị trí

- **Số trang** (không dùng số thực): `(total + size - 1) // size`
- **Vị trí đầu** (chỉ số 0-based): `start = (page - 1) * size`
- **Vị trí cuối** (chỉ số 0-based, exclusive để cắt lát): `end = start + size` (hay `min(start + size, total)`).
- Kiểm tra công thức `page_count(total, 3)` với `size = 3`:
  - `total = 0`: `(0 + 3 - 1) // 3 = 2 // 3 = 0` trang.
  - `total = 1`: `(1 + 2) // 3 = 3 // 3 = 1` trang (`start=0, end=3`).
  - `total = 3`: `(3 + 2) // 3 = 5 // 3 = 1` trang (`start=0, end=3`).
  - `total = 4`: `(4 + 2) // 3 = 6 // 3 = 2` trang (trang 2: `start=3, end=6`).
  - `total = 7`: `(7 + 2) // 3 = 9 // 3 = 3` trang (trang 3: `start=6, end=9`, chỉ có 1 phần tử ở chỉ số `6` tức thứ tự `7.`).

## 3. Giải thuật get_page và lưu đồ

- **Các bước**:
  - **B1**: Kiểm tra `1 <= size <= 50`. Sai -> trả `["Kích thước trang phải từ 1 đến 50"]`.
  - **B2**: Chuẩn hóa `norm_criterion = normalize(criterion)`. Nếu không có trong `KEYS` -> trả `[f"Tiêu chí không hợp lệ: {norm_criterion}"]`.
  - **B3**: Nếu `trips` rỗng -> trả `["Không có chuyến"]`.
  - **B4**: Tính `total_pages = page_count(len(trips), size)`. Nếu `page` ngoài `[1, total_pages]` -> trả `[f"Trang {page} không tồn tại (có {total_pages} trang)"]`.
  - **B5**: Sắp xếp bằng `sorted(trips, key=KEYS[norm_criterion])` (ổn định, không sửa `trips`).
  - **B6**: Cắt đoạn `[start:end]` với `start = (page - 1) * size`, `end = start + size` và định dạng từng dòng kèm số thứ tự `start + i + 1`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu get_page"] --> B{"1 <= size <= 50?"}
      B -- "Không" --> C["Trả lỗi kích thước trang"]
      B -- "Có" --> D{"normalize(criterion) in KEYS?"}
      D -- "Không" --> E["Trả lỗi tiêu chí"]
      D -- "Có" --> F{"trips rỗng?"}
      F -- "Có" --> G["Trả: Không có chuyến"]
      F -- "Không" --> H{"1 <= page <= page_count?"}
      H -- "Không" --> I["Trả lỗi trang không tồn tại"]
      H -- "Có" --> J["sorted(trips, key=...) -> cắt [start:end] -> định dạng dòng"]
  ```

## 4. Vì sao cần cách xếp ổn định

- Nếu dùng thuật toán sắp xếp **không ổn định**, các phần tử có khóa bằng nhau có thể đổi chỗ qua lại tùy thuộc vào vị trí ban đầu hoặc cách chia mảng giữa các lần gọi (hoặc khi thêm/bớt phần tử không liên quan).
- Ví dụ: Có 3 chuyến cùng giá 250 nghìn là `A`, `B`, `C` và kích thước trang là 2:
  - Khi gọi trang 1, thứ tự có thể ra `[A, B, C]` -> trang 1 hiện `A, B`.
  - Khi gọi trang 2, thuật toán không ổn định có thể xếp thành `[B, C, A]` -> trang 2 hiện `A`! Kết quả là `A` xuất hiện ở **cả trang 1 và trang 2**, còn `C` biến mất hoàn toàn.
- `sorted()` của Python dùng Timsort (ổn định), luôn giữ nguyên thứ tự mở bán ban đầu cho các chuyến cùng khóa, đảm bảo ghép mọi trang lại luôn khớp đúng 100%.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `get_page(TRIPS, "giá tăng", 1..3, 3)` (Bẫy 1 & 2) | Trang 1: `FT101, FT103, FT112`; Trang 2: `FT110, FT105, FT108`; Trang 3: `7. FT102 ...` | Khớp hoàn toàn |
| `get_page(TRIPS, "giá tăng", 4, 3)` và `page=0` (Bẫy 3) | `['Trang 4 không tồn tại (có 3 trang)']`, `['Trang 0 không tồn tại (có 3 trang)']` | Khớp hoàn toàn |
| `get_page(TRIPS, "rẻ", 9, 0)` (Bẫy 4) | `['Kích thước trang phải từ 1 đến 50']` (kiểm tra `size` trước) | Khớp hoàn toàn |
| `get_page([], "rẻ", 1, 5)` (Bẫy 4) | `['Tiêu chí không hợp lệ: rẻ']` (kiểm tra tiêu chí trước rỗng) | Khớp hoàn toàn |
| `get_page([], "giờ sớm", 2, 5)` (Bẫy 4) | `['Không có chuyến']` | Khớp hoàn toàn |
| 10.000 chuyến, đọc 100 trang `size=50` (Bẫy 5) | Xong < 3 giây, không sửa list gốc | Đạt (~0.24 giây cho cả 6 test) |

## 6. Độ phức tạp

- Một lần gọi `get_page` với $n$ chuyến và kích thước trang $s$:
  - **Thời gian**: $O(n \log n)$ do `sorted(trips, key=...)` sắp xếp lại toàn bộ $n$ chuyến (cắt lát và định dạng chỉ tốn $O(s)$ với $s \le 50$).
  - **Bộ nhớ phụ**: $O(n)$ cho danh sách mới do `sorted()` tạo ra.
- Khi khách đọc liên tiếp $p$ trang, tổng chi phí là **$O(p \cdot n \log n)$** vì mỗi lần đổi trang lại sắp xếp lại từ đầu.
- **Cách giảm chi phí**: Sắp xếp danh sách chuyến **một lần duy nhất** khi nhận kết quả tìm kiếm (hoặc lưu cache danh sách đã xếp theo cặp `(danh_sách_chuyến, tiêu_chí)`), sau đó mỗi lần khách bấm sang trang tiếp theo chỉ cần cắt lát `[start:end]` trong **$O(s)$** ($O(1)$ vì $s \le 50$).
