# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Quét vé | `code_text` (`str`: mã vé, không phân biệt hoa/thường, bỏ khoảng trắng hai đầu) | `Mời vào, ghế <ghế>.` | Vé lạ hoặc đã hoàn -> `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`; vé quét lần 2 -> `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` |
| 2. Hoàn vé | `code_text` (`str`: mã vé) | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | Vé không thuộc suất -> `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`; vé đã quét -> `Lỗi: Vé đã quét, không hoàn được` |
| 3. Thống kê suất chiếu | `sub` (`str`: `"1"` hoặc `"2"`) | `1`: `Đã vào k/n khách`; `2`: `Chưa vào: <ds>` | Nếu tất cả đã vào -> `Chưa vào: không có`; chọn mục phụ sai -> `Lựa chọn không hợp lệ.` |
| 4. Thoát | Không có | `Đã vào k/n khách. Đóng cửa phòng chiếu!` | Lựa chọn chính ngoài 1-4 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `tickets = make_show()` (8 vé mẫu) và `scanned = set()`.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 4 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Nếu `choice == "1"`: đọc mã vé, gọi `scan(tickets, scanned, code_text)` in ghế mời vào.
   - Nếu `choice == "2"`: đọc mã vé, gọi `refund(tickets, scanned, code_text)` xóa vé khỏi `tickets` và in ghế được mở bán lại.
   - Nếu `choice == "3"`: đọc lựa chọn phụ `"1"` (in `arrived_line`) hoặc `"2"` (in `not_arrived`).
   - Nếu `choice == "4"`: in tổng kết `Đã vào k/n khách. Đóng cửa phòng chiếu!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Sau từng thao tác

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---|---|
| Ban đầu | `set()` | 8 | Chưa có khách vào |
| Quét `LT1001` | `{"LT1001"}` | 8 | `Mời vào, ghế F07.` |
| Quét `lt1001` | `{"LT1001"}` | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| Quét `LT2001` | `{"LT1001"}` | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| Quét `lt1003` | `{"LT1001", "LT1003"}` | 8 | `Mời vào, ghế G01.` |

## 4. Dict, set và Big-O

- `tickets` là **`dict`** (`mã vé -> ghế`) vì mỗi vé cần gắn với một số ghế và `dict` trong Python giữ nguyên thứ tự bán ban đầu, đồng thời tra cứu/xóa theo mã vé đạt $O(1)$ trung bình.
- `scanned` là **`set`** vì chỉ cần lưu tập hợp các mã vé đã vào cổng (không cần giá trị đi kèm) và kiểm tra `code in scanned` đạt $O(1)$ trung bình, nhanh hơn rất nhiều so với `list` ($O(n)$).
- Độ phức tạp thời gian:
  - `scan`: $O(1)$ trung bình (tra `tickets` và `scanned`, thêm vào `scanned`).
  - `refund`: $O(1)$ trung bình (tra `tickets`, `scanned`, gọi `tickets.pop(code)`).
  - `not_arrived`: $O(n)$ với $n$ là số vé của suất (duyệt qua `tickets.items()` theo thứ tự bán, mỗi lần kiểm tra `code not in scanned` tốn $O(1)$).
