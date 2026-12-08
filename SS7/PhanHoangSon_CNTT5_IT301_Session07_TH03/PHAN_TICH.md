# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách đơn | Không nhập thêm (chọn `1`) | In từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` và `Tổng: <n> đơn` | Danh sách rỗng: `Chưa có đơn nào.` |
| 2. Nhận đơn | Mã đơn (`str`, dạng `PC` + 4 chữ số) và số tiền (`str` biểu diễn số nguyên dương) | Thêm `[mã, "MOI", tiền]` vào cuối, in `Đã nhận đơn <MÃ>.` | Mã sai dạng (`PC12`, rỗng): `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`. Tiền <= 0 hoặc không phải số nguyên: `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Hủy đơn | Mã đơn (`str`, chữ thường được) | Chuyển mọi đơn mã đó đang `"MOI"` sang `"HUY"`, in `Đã hủy <k> đơn.` | Không có đơn đang `"MOI"` ứng với mã đó (không tồn tại hoặc đã hủy): `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4. Dọn danh sách | Menu phụ: `1`, `2` hoặc `3` | `1`: `Đã bỏ <k> đơn hủy. Còn <n> đơn.` `2`: `Đã gộp <k> đơn trùng. Còn <n> đơn.` `3`: `Đã đảo thứ tự danh sách.` | Danh sách rỗng/1 phần tử: không lỗi, giữ nguyên. Đơn trùng không liền nhau (`A, B, A`): không gộp. Chọn menu phụ sai: `Lựa chọn không hợp lệ.` |
| 5. Thoát / Menu sai | Lựa chọn (`str`) | Nhập `5`: `Đã chốt danh sách đơn. Tạm biệt!` và dừng | Nhập khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `orders = make_orders()` (bản sao 9 đơn mẫu).
2. Vòng lặp menu chính:
   - Gọi `show_menu()` và đọc `choice`.
   - `1`: gọi `show_orders(orders)`.
   - `2`: đọc `code` và `amount_text`, gọi `add_order(orders, code, amount_text)` trong `try ... except ValueError`.
   - `3`: đọc `code`, gọi `cancel_order(orders, code)` trong `try ... except ValueError`.
   - `4`: gọi `clean_menu(orders)` để hiện menu phụ và thực hiện `drop_cancelled`, `merge_duplicates`, hoặc `reverse_in_place` tại chỗ.
   - `5`: in lời tạm biệt và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Chạy tay compact

Danh sách mẫu ban đầu (9 đơn):
`[PC1001(MOI), PC1002(HUY), PC1003(MOI), PC1003(MOI), PC1004(HUY), PC1005(MOI), PC1005(MOI), PC1005(MOI), PC1006(MOI)]`.

Thuật toán `compact`: dùng hai chỉ số `read_idx` (duyệt từ `0` đến `n - 1`) và `write_idx` (ban đầu `0`). Khi gặp đơn `"MOI"`, nếu `read_idx != write_idx` thì hoán đổi `orders[write_idx], orders[read_idx]` (+2 lần gán) rồi tăng `write_idx`.

| Chỉ số đọc | Chỉ số ghi (trước -> sau) | Danh sách mã sau bước | Số lần gán (tích lũy) |
|---|---|---|---|
| 0 | 0 -> 1 | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 0 |
| 1 | 1 -> 1 | `[PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 0 |
| 2 | 1 -> 2 | `[PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006]` | 2 |
| 3 | 2 -> 3 | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | 4 |
| 4 | 3 -> 3 | `[PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006]` | 4 |
| 5 | 3 -> 4 | `[PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006]` | 6 |
| 6 | 4 -> 5 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006]` | 8 |
| 7 | 5 -> 6 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006]` | 10 |
| 8 | 6 -> 7 | `[PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004]` | 12 |

Kết quả trả về: `(7, 12)` — 7 đơn `"MOI"` ở đầu giữ nguyên thứ tự gốc, 2 đơn `"HUY"` (`PC1002`, `PC1004`) ở cuối, tổng cộng 12 lần gán phần tử.

## 4. remove trong vòng lặp và dồn tại chỗ

Giả sử danh sách có $n$ đơn, trong đó $n/2$ đơn là `"HUY"` (ví dụ $n = 200.000$, có $100.000$ đơn hủy xen kẽ):

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần `remove` tìm và dịch tới $O(n)$ phần tử phía sau; lặp $n/2$ lần -> xấp xỉ $\frac{n^2}{4}$ lượt dịch (khoảng $10^{10}$ thao tác với $n = 200.000$) | $O(n^2)$ |
| Dồn tại chỗ (`compact` + `del orders[k:]`) | Tối đa $2n$ lần gán trong đúng 1 lượt duyệt (không dịch phần tử phía sau khi xóa) | $O(n)$ |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
Vì các phần tử bị xóa nằm hoàn toàn ở **phần đuôi** của list (không có phần tử nào đứng sau chỉ số `k` cần phải dồn sang trái). Python chỉ cần giảm bộ đếm tham chiếu của $n - k$ phần tử cuối và cập nhật lại độ dài list một lần duy nhất (tối đa $O(n - k)$, không lặp lồng nhau), nên tổng độ phức tạp của cả hàm `drop_cancelled` vẫn giữ nguyên là $O(n)$.
