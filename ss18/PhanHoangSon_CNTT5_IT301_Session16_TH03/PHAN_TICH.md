# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | `sub` (`str`: `"1"` theo giờ, `"2"` theo ghế) | Từng dòng `<mã> | <giờ> | <phim> | <ghế hoặc Hết vé>` và `(xếp xong sau <k> lượt)` | Chọn phụ ngoài `1, 2` -> `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`; cùng giờ/ghế xếp theo mã tăng dần; không làm đổi lịch gốc |
| 2. Thêm suất chiếu | `code`, `film`, `time_text` (`HH:MM` 08:00–23:59), `seats_text` (`0`–`200`) | `Đã thêm suất <MÃ>` | Mã trống/trùng -> `Lỗi: Mã suất trống hoặc đã có: <MÃ>`; phim trống -> `Lỗi: Tên phim không được để trống`; giờ sai -> `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; ghế sai -> `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | `code` (`str`), `qty_text` (`str`: `1`–`10`) | `Đặt vé thành công. Còn <số> ghế` | Không có suất -> `Lỗi: Không có suất <MÃ>`; số vé ngoài 1–10 -> `Lỗi: Số vé phải từ 1 đến 10`; vượt ghế còn -> `Lỗi: Suất <MÃ> chỉ còn <k> ghế` |
| 4. Thoát | Không có | `Tạm biệt!` | Lựa chọn ngoài 1-4 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()` gồm 5 suất mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 4 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Chức năng 1: in menu phụ (`1. Theo giờ chiếu`, `2. Theo ghế trống`), đọc `sub`; nếu hợp lệ gọi `sort_shows(shows, mode)` tạo bản sao đã sắp xếp và in danh sách kèm `(xếp xong sau <k> lượt)`.
   - Chức năng 2: đọc mã, tên phim, giờ, số ghế; gọi `add_show(...)`.
   - Chức năng 3: đọc mã suất, số vé; gọi `book(...)`.
   - Chức năng 4: in `Tạm biệt!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Hàm so sánh cho hai cách xếp

- **Theo giờ chiếu (`mode == "gio"`)**: Suất `a` đứng trước suất `b` nếu `a.gio < b.gio`, hoặc `a.gio == b.gio` và `a.ma < b.ma`. Khóa so sánh: `(show[2], show[0])` tăng dần.
- **Theo ghế trống (`mode == "ghe"`)**: Suất `a` đứng trước suất `b` nếu `a.ghe > b.ghe`, hoặc `a.ghe == b.ghe` và `a.ma < b.ma`. Khóa so sánh: `(-show[3], show[0])` tăng dần.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

- **Giải thuật**:
  - B1: Sao chép `shows` sang `result`. Nếu `n <= 1`, trả về `(result, 0)`.
  - B2: Lặp `i` từ `0` đến `n - 2`: tăng `passes += 1`, đặt `swapped = False`.
  - B3: Duyệt `j` từ `0` đến `n - 2 - i`: nếu `key(result[j]) > key(result[j + 1])` thì đổi chỗ và đặt `swapped = True`.
  - B4: Nếu `not swapped` thì `break` ngay. Trả về `(result, passes)`.
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu sort_shows"] --> B["Chép shows -> result; passes = 0; i = 0"]
      B --> C{"i < n - 1?"}
      C -- "Không" --> D["Trả về (result, passes)"]
      C -- "Có" --> E["passes += 1; swapped = False; duyệt j = 0..n-2-i"]
      E --> F{"key(j) > key(j+1)?"}
      F -- "Có" --> G["Đổi chỗ j và j+1; swapped = True"]
      F -- "Không" --> H["Tiếp tục j"]
      G --> H
      H --> I{"swapped == False?"}
      I -- "Có" --> D
      I -- "Không" --> J["i += 1"]
      J --> C
  ```
- **Chạy tay xếp theo giờ trên 5 suất mẫu** (`[S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]`):
  - **Lượt 1**: đổi `(S1, S2)`, `(S1, S3)`, `(S1, S4)` -> `[S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)]`, `swapped = True`.
  - **Lượt 2**: đổi `(S3, S4)` -> `[S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)]`, `swapped = True`.
  - **Lượt 3**: không có cặp nào đổi chỗ, `swapped = False` -> dừng (`3` lượt).
- **Vì sao lượt cuối không đổi chỗ mà vẫn phải chạy**: Vì thuật toán không biết danh sách đã xếp xong ở cuối lượt 2 hay chưa; cần thêm một lượt kiểm tra không phát sinh đổi chỗ nào (`swapped == False`) để xác nhận toàn bộ danh sách đã đúng thứ tự.
