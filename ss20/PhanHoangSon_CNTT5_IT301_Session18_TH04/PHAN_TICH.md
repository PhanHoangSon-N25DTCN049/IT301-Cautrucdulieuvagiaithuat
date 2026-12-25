# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không có | Liệt kê `<st>. <tên>: <số lượng> bưu phẩm` | Danh sách từng bưu cục giữ nguyên sau mọi thao tác xem bảng kê |
| 2. Nhận bưu phẩm | `office_text` (`1..k`), `code` (`VP` + 4 chữ số), `time_text` (`HH:MM` 06:00–21:00) | `Đã nhận <MÃ> tại bưu cục <Tên>` | Kiểm tra theo thứ tự: sai bưu cục -> `Lỗi: Bưu cục phải từ 1 đến <k>`; sai mã -> `Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số`; trùng mã -> `Lỗi: Mã bưu phẩm đã có: <MÃ>`; sai giờ -> `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; giờ sớm hơn cuối -> `Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| 3. Xem bảng kê chung | Không có | Danh sách bưu phẩm theo giờ và `Tổng <n> bưu phẩm, <c> phép so sánh` | Cùng giờ lấy bưu cục trước; mọi bưu cục rỗng -> `0` phép so sánh; 1 bưu cục -> trả list mới |
| 4. Xem bưu phẩm trong khung giờ | `start_text`, `end_text` (`HH:MM`) | Các bưu phẩm có giờ trong `[start, end]` | `start > end` -> `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`; không có bưu phẩm -> `Không có bưu phẩm trong khung giờ này` |
| 5. Thoát | Không có | `Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `offices = make_offices()` gồm 3 bưu cục mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Chức năng 1: duyệt `offices` in tên và số lượng bưu phẩm từng bưu cục.
   - Chức năng 2: đọc số bưu cục, mã, giờ nhận; gọi `add_parcel(...)` kiểm tra đúng thứ tự và thêm vào cuối bưu cục tương ứng.
   - Chức năng 3: gọi `merge_all(offices)` trộn lần lượt các bưu cục, in bảng kê chung và tổng số phép so sánh.
   - Chức năng 4: đọc khung giờ, gọi `in_window(offices, start_text, end_text)`.
   - Chức năng 5: in `Tạm biệt!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

- **Giải thuật `merge_all(offices)`**:
  - **B1**: Khởi tạo `merged = []`, `total_comparisons = 0`.
  - **B2**: Với mỗi `(ten, parcels)` trong `offices`:
    - Gọi `merged, cnt = merge_two(merged, parcels)`.
    - Cộng `total_comparisons += cnt`.
  - **B3**: Trả về `(merged, total_comparisons)`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu merge_all(offices)"] --> B["merged = [], total_comparisons = 0"]
      B --> C{"Còn bưu cục chưa trộn?"}
      C -- "Không" --> D["Trả về (merged, total_comparisons)"]
      C -- "Có" --> E["merged, cnt = merge_two(merged, parcels)"]
      E --> F["total_comparisons += cnt"]
      F --> C
  ```
- **Chạy tay trên dữ liệu mẫu**:
  - **Sau bưu cục 1 (Cầu Giấy)**: trộn `[]` với `[07:10 VP1001, 08:40 VP1004, 10:05 VP1007]` -> `0` phép so sánh (tổng `0`). Kết quả: `[VP1001, VP1004, VP1007]`.
  - **Sau bưu cục 2 (Hà Đông)**: trộn với `[07:10 VP1002, 09:00 VP1005]` -> `4` phép so sánh (`07:10 <= 07:10`, `08:40 <= 07:10`, `08:40 <= 09:00`, `10:05 <= 09:00`), tổng `4`. Kết quả: `[VP1001, VP1002, VP1004, VP1005, VP1007]`.
  - **Sau bưu cục 3 (Long Biên)**: trộn với `[06:55 VP1003, 08:40 VP1006, 11:30 VP1008]` -> `7` phép so sánh (`07:10<=06:55`, `07:10<=08:40`, `07:10<=08:40`, `08:40<=08:40`, `09:00<=08:40`, `09:00<=11:30`, `10:05<=11:30`), tổng `11`. Kết quả: `[VP1003, VP1001, VP1002, VP1004, VP1006, VP1005, VP1007, VP1008]`.

## 4. Quy định cùng giờ

- Trong `merge_two(left, right)`, điều kiện `left[i][0] <= right[j][0]` ưu tiên lấy phần tử của `left` khi giờ bằng nhau.
- Khi `merge_all` trộn lần lượt từ bưu cục 1 đến bưu cục $k$, các bưu cục đứng trước luôn nằm trong `left` (`merged`) khi trộn với bưu cục mới (`right`), do đó khi cùng giờ thì bưu phẩm của bưu cục đứng trước luôn đi trước.

## 5. Chi phí khi có k bưu cục

- Khi có $k$ bưu cục, mỗi bưu cục $m$ bưu phẩm:
  - Lần trộn thứ $t$ ($t = 1..k$): chép khoảng $t \cdot m$ phần tử.
  - Tổng số phần tử được chép qua $k$ lần trộn là $m(1 + 2 + \dots + k) = \frac{k(k + 1)}{2} m \approx \frac{k^2 m}{2}$ (độ phức tạp $O(k^2 m)$).
- **Cách trộn tốn ít hơn**: Trộn theo kiểu **chia để trị (từng cặp giống Merge sort)** — ghép đôi 2 bưu cục kề nhau ở mỗi tầng thành danh sách lớn hơn, giảm số tầng trộn từ $k$ xuống $\lceil \log_2 k \rceil$, tổng số phần tử chép chỉ còn $O(k m \log k)$ (và vẫn giữ nguyên thứ tự cùng giờ nếu luôn đặt nửa trái trước nửa phải).
