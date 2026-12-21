# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | `text` (`str`: số điện thoại, có thể có khoảng trắng/dấu chấm) | `Thành viên <số>: <điểm> điểm` | SĐT sai dạng -> `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; chưa đăng ký / đã hủy -> `Lỗi: Không có thành viên <số>` |
| 2. Đăng ký thành viên | `text` (`str`: số điện thoại) | `Đã đăng ký <số>, điểm: 0` | SĐT sai dạng -> `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; trùng SĐT đã có -> `Lỗi: Số điện thoại đã là thành viên` |
| 3. Tích điểm theo hóa đơn | `text` (`str`), `amount_text` (`str`: số nguyên >= 1000) | `Cộng <điểm cộng> điểm. Tổng: <tổng> điểm` | SĐT sai/không tồn tại -> lỗi tương ứng; tiền không phải số nguyên >= 1000 -> `Lỗi: Số tiền phải là số nguyên từ 1000 trở lên` |
| 4. Đổi điểm | `text` (`str`), `points_text` (`str`: số nguyên dương <= điểm hiện có) | `Đổi điểm thành công. Còn lại: <còn lại> điểm` | SĐT sai/không tồn tại -> lỗi tương ứng; điểm <= 0 hoặc không phải số nguyên -> `Lỗi: Số điểm đổi phải là số nguyên dương`; vượt số điểm -> `Lỗi: Không đủ điểm (hiện có <điểm>)` |
| 5. Hủy thẻ | `text` (`str`: số điện thoại) | `Đã hủy thẻ <số> (<điểm> điểm bị hủy)` | SĐT sai/không tồn tại -> lỗi tương ứng |
| 6. Thoát | Không có | `Đang có <số lượng> thành viên. Tạm biệt!` | Lựa chọn ngoài 1-6 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `members = make_members()` (dict 4 thành viên mẫu).
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 6 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Với các lựa chọn 1–5: đọc dữ liệu tương ứng, gọi hàm nghiệp vụ trong `the_thanh_vien.py` (tự chuẩn hóa và kiểm tra hợp lệ), in kết quả; nếu phát sinh `ValueError` thì bắt và in `Lỗi: <thông báo>`.
   - Với lựa chọn `6`: in tổng số thành viên hiện tại và `Tạm biệt!`, rồi thoát vòng lặp.
   - Lựa chọn khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Dict hay list

- **`dict` (bảng băm)**: Mỗi lần tra cứu `phone in members` hoặc `members[phone]` có độ phức tạp trung bình $O(1)$. Với $100.000$ lần tra trên $200.000$ thành viên, số phép so sánh chỉ khoảng $100.000$ (vài chục mili-giây).
- **`list` (duyệt tuần tự)**: Mỗi lần tra phải quét trung bình $n/2 = 100.000$ phần tử, tức $O(n)$. Với $100.000$ lần tra trên $200.000$ thành viên, tổng số phép so sánh lên tới $100.000 \times 100.000 = 10^{10}$ phép so sánh trung bình (tối đa $2 \times 10^{10}$), rất chậm và không đáp ứng được giờ cao điểm.

## 4. Chuẩn hóa số điện thoại

- Phải chuẩn hóa (`normalize_phone`: bỏ khoảng trắng và dấu chấm) **trước** khi tra `dict` để mọi cách gõ cùng một số (`0912 345 678`, `0912.345.678`, `0912345678`) đều ánh xạ về cùng một khóa chuẩn `"0912345678"`.
- Nếu bỏ bước chuẩn hóa, hai chuỗi khác nhau về khoảng trắng/dấu chấm sẽ có giá trị băm khác nhau: tra cứu sẽ báo không tìm thấy thành viên dù đã đăng ký, hoặc tạo ra nhiều thẻ trùng lặp cho cùng một khách hàng.
