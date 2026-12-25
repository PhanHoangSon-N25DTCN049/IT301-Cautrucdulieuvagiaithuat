# Phân tích và thiết kế: lịch giao đơn Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem đơn của hai kho | Không có | Liệt kê đơn của `Kho A (Quận 1)` và `Kho B (Thủ Đức)` theo mẫu | Kho giữ nguyên thứ tự sau mọi thao tác |
| 2. Thêm đơn vào một kho | `wh` (`"A"`/`"B"`), `code` (`LC` + 4 chữ số), `time_text` (`HH:MM` 06:00–22:00) | `Đã thêm <MÃ> vào kho <A/B>` | Kho sai -> `Lỗi: Kho phải là A hoặc B`; mã sai -> `Lỗi: Mã đơn phải có dạng LC và 4 chữ số`; mã trùng ở bất kỳ kho nào -> `Lỗi: Mã đơn đã có: <MÃ>`; giờ sai -> `Lỗi: Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00`; giờ sớm hơn đơn cuối kho -> `Lỗi: Giờ giao không được sớm hơn đơn cuối của kho (<giờ>)` |
| 3. Xem lịch giao chung | Không có | Danh sách trộn theo giờ và dòng `Tổng <n> đơn, <c> phép so sánh` | Cùng giờ thì đơn kho A trước; một kho rỗng thì `0` phép so sánh; không sửa hai kho gốc |
| 4. Xem k đơn sớm nhất | `k_text` (`str`: số nguyên `1..n`) | `k` dòng đầu của lịch giao chung | `k` ngoài `1..n` hoặc không phải số nguyên -> `Lỗi: Số đơn phải từ 1 đến <n>` |
| 5. Thoát | Không có | `Đang có <n> đơn. Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `store_a, store_b = make_sources()`.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Chức năng 1: in `store_a` và `store_b` bằng `show_rows`.
   - Chức năng 2: đọc kho (`A`/`B`), mã đơn, giờ giao; gọi `add_order(...)` kiểm tra mã, giờ, trùng mã và giữ thứ tự đã xếp.
   - Chức năng 3: gọi `merge_orders(store_a, store_b)` rồi in lịch chung và số phép so sánh.
   - Chức năng 4: đọc `k_text`, gọi `earliest(store_a, store_b, k_text)` và in `k` đơn.
   - Chức năng 5: in tổng số đơn và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Phép trộn: giải thuật, lưu đồ, chạy tay

- **Giải thuật**:
  - **B1**: Khởi tạo `result = []`, `i = 0`, `j = 0`, `comparisons = 0`.
  - **B2**: Lặp khi `i < len(store_a)` và `j < len(store_b)`:
    - Tăng `comparisons += 1`.
    - Nếu `store_a[i][0] <= store_b[j][0]` thì đưa `store_a[i]` vào `result`, tăng `i += 1`; ngược lại đưa `store_b[j]` vào `result`, tăng `j += 1`.
  - **B3**: Nối phần còn lại `store_a[i:]` và `store_b[j:]` vào `result` (không đếm so sánh).
  - **B4**: Trả về `(result, comparisons)`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu merge_orders"] --> B["result = [], i = 0, j = 0, comparisons = 0"]
      B --> C{"i < len_a và j < len_b?"}
      C -- "Không" --> D["Nối store_a[i:] và store_b[j:] vào result -> trả (result, comparisons)"]
      C -- "Có" --> E["comparisons += 1"]
      E --> F{"store_a[i][0] <= store_b[j][0]?"}
      F -- "Có" --> G["result.append(store_a[i]); i += 1"]
      F -- "Không" --> H["result.append(store_b[j]); j += 1"]
      G --> C
      H --> C
  ```
- **Chạy tay trên dữ liệu mẫu** (`A = [(08:00, LC1001), (09:30, LC1003), (11:15, LC1006)]`, `B = [(07:45, LC1002), (09:30, LC1004), (10:00, LC1005), (13:20, LC1007)]`):
  1. `i=0, j=0`: `08:00 <= 07:45` (False, 1 phép) -> lấy `LC1002`, `j=1`
  2. `i=0, j=1`: `08:00 <= 09:30` (True, 2 phép) -> lấy `LC1001`, `i=1`
  3. `i=1, j=1`: `09:30 <= 09:30` (True, 3 phép) -> lấy `LC1003` (kho A), `i=2`
  4. `i=2, j=1`: `11:15 <= 09:30` (False, 4 phép) -> lấy `LC1004`, `j=2`
  5. `i=2, j=2`: `11:15 <= 10:00` (False, 5 phép) -> lấy `LC1005`, `j=3`
  6. `i=2, j=3`: `11:15 <= 13:20` (True, 6 phép) -> lấy `LC1006`, `i=3` (hết kho A)
  - Nối phần dư kho B (`LC1007`), tổng cộng **6 phép so sánh**.

## 4. Số phép so sánh và Big-O

- Với hai kho kích thước $n$ và $m$:
  - **Ít nhất**: $\min(n, m)$ phép so sánh (khi toàn bộ đơn của một kho đều sớm hơn đơn đầu tiên của kho kia; nếu một kho rỗng thì là 0).
  - **Nhiều nhất**: $n + m - 1$ phép so sánh (khi hai kho xen kẽ nhau cho tới gần phần tử cuối).
- **Độ phức tạp**:
  - Thời gian: $O(n + m)$ vì mỗi bước vòng lặp tăng `i` hoặc `j` lên 1.
  - Bộ nhớ phụ: $O(n + m)$ để tạo list mới `result` mà không làm thay đổi hai kho gốc.

## 5. Vì sao dùng <=

- Dùng `store_a[i][0] <= store_b[j][0]` đảm bảo khi hai đơn có cùng giờ giao (`==`), nhánh `True` được chọn nên đơn của **kho A** luôn được lấy trước đơn của **kho B** (giữ tính ổn định của phép trộn). Nếu dùng `<`, đơn kho B sẽ bị lấy trước khi hai giờ bằng nhau.
