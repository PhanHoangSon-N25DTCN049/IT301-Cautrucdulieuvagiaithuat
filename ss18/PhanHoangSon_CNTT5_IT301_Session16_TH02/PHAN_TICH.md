# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng | Không có | Từng dòng `<mã> | <tên> | <hạn>` xếp theo hạn dùng tăng dần, cùng hạn theo mã | Kho trống -> `Kho trống` |
| 2. Nhập lô mới | `code` (`str`), `drug` (`str`), `date_text` (`str`: `YYYY-MM-DD`) | `Đã nhập lô <MÃ>` | Mã rỗng -> `Lỗi: Mã lô không được để trống`; tên rỗng -> `Lỗi: Tên thuốc không được để trống`; mã trùng (kể cả viết thường) -> `Lỗi: Mã lô đã có: <MÃ>`; ngày sai -> `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ` |
| 3. Xuất lô hết hạn trước | Không có | `Xuất lô <mã> (<tên>, hạn <ngày>)` | Kho trống -> `Lỗi: Kho trống`; cùng hạn thì xuất mã nhỏ hơn trước |
| 4. Lô đã hết hạn tính đến ngày | `today_text` (`str`: `YYYY-MM-DD`) | Danh sách lô có hạn dùng `< today` | Không có lô hết hạn (kể cả hết hạn đúng ngày kiểm tra) -> `Không có lô hết hạn`; ngày sai -> `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ` |
| 5. Thoát | Không có | `Còn <số> lô trong kho. Tạm biệt!` | Lựa chọn ngoài 1-5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `lots = make_lots()` gồm 4 lô mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 5 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Chức năng 1: gọi `sort_by_expiry(lots)` tạo bản sao đã sắp xếp bằng Insertion sort và in ra bằng `show_lots`.
   - Chức năng 2: đọc mã, tên, hạn dùng; gọi `add_lot(lots, code, drug, date_text)`.
   - Chức năng 3: gọi `next_to_sell(lots)` lấy lô sớm nhất ra khỏi `lots`.
   - Chức năng 4: đọc ngày, gọi `expired(lots, today_text)` lọc các lô có hạn `< today`.
   - Chức năng 5: in số lô còn lại và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. So sánh ngày dạng chuỗi

- Chuỗi `YYYY-MM-DD` (có đủ 4 chữ số năm, 2 chữ số tháng, 2 chữ số ngày) đặt phần có trọng số lớn nhất (**năm**) lên đầu, rồi tới **tháng**, cuối cùng là **ngày**. Khi so sánh theo thứ tự từ điển (từng ký tự từ trái sang phải), kết quả luôn khớp đúng thứ tự thời gian.
- Chuỗi `DD/MM/YYYY` đặt **ngày** (trọng số nhỏ nhất) lên đầu, nên so sánh chuỗi bị sai hoàn toàn.
  - Ví dụ: `"01/12/2026" < "15/03/2026"` là `True` (vì `'0' < '1'`), dù thực tế 01/12/2026 ở **sau** 15/03/2026. Với `YYYY-MM-DD`, `"2026-12-01" > "2026-03-15"` là chính xác.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

- **Giải thuật**:
  - B1: Sao chép `lots` sang `result`.
  - B2: Lặp `i` từ `1` đến `len(result) - 1`: lấy `key_lot = result[i]`.
  - B3: So sánh `(result[j][2], result[j][0]) > (key_lot[2], key_lot[0])` với `j = i - 1` giảm dần; nếu đúng thì dịch `result[j]` sang `result[j + 1]`.
  - B4: Đặt `result[j + 1] = key_lot`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu sort_by_expiry(lots)"] --> B["Sao chép lots -> result; i = 1"]
      B --> C{"i < len(result)?"}
      C -- "Không" --> D["Trả về result"]
      C -- "Có" --> E["key = result[i], j = i - 1"]
      E --> F{"j >= 0 và result[j] > key?"}
      F -- "Có" --> G["result[j+1] = result[j]; j = j - 1"]
      G --> F
      F -- "Không" --> H["result[j+1] = key; i = i + 1"]
      H --> C
  ```
- **Số phép so sánh**:
  - Đã xếp sẵn: mỗi phần tử chỉ so 1 lần với phần tử đứng trước -> **$n - 1$** phép so sánh ($O(n)$).
  - Gần xếp xong (Bẫy 5: 3.000 lô đã xếp + 1 lô lệch ở cuối): 2.999 lô đầu mỗi lô 1 phép, lô cuối dịch tối đa 3.000 vị trí -> khoảng **$2n \approx 6.000$** phép so sánh ($O(n)$), chạy dưới 1 giây.
  - Xếp ngược: **$\frac{n(n - 1)}{2}$** phép so sánh ($O(n^2)$).
