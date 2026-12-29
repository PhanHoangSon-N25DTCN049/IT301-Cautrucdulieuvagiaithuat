# Phân tích và thiết kế: tra bưu gửi VNPost

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bưu gửi trong kho | Không có | Từng dòng `<vị trí>. <số hiệu>` từ 0 | `codes` luôn bằng `sorted(code_set)` |
| 2. Nhận bưu gửi | `text` (`str`: `EE` + 9 chữ số + `VN`, không phân biệt hoa/thường) | `Đã nhận <số hiệu> ở vị trí <i>` | Sai dạng -> `Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN`; trùng -> `Lỗi: Số hiệu đã có: <số hiệu>` |
| 3. Phát xong bưu gửi | `text` (`str`) | `Đã phát <số hiệu>` | Sai dạng -> lỗi định dạng; không có trong kho -> `Lỗi: Không có số hiệu: <số hiệu>` |
| 4. Kiểm tra hàng loạt | `text` (`str`: nhiều số hiệu cách nhau khoảng trắng hoặc dấu phẩy) | `Có <k>/<n> số hiệu trong kho` và `Không có: <ds>` (nếu thiếu) | Chuỗi rỗng -> `Lỗi: Chưa nhập số hiệu nào`; có 1 số hiệu sai -> báo lỗi định dạng, không xử lý |
| 5. Đo so sánh list và set | Không có | Bảng `n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)` với `n = 100k, 200k, 400k` | Không có |
| 6. Thoát | Không có | `Kho còn <n> bưu gửi. Tạm biệt!` | Lựa chọn ngoài 1-6 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `tracker = Tracker(make_codes())` gồm 8 số hiệu mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in 6 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-6): ").strip()`.
   - `1`: duyệt `tracker.codes` in từng số hiệu theo thứ tự tăng dần.
   - `2`: đọc số hiệu, gọi `tracker.add(text)` chèn đúng vị trí vào `codes` và thêm vào `code_set`.
   - `3`: đọc số hiệu, gọi `tracker.deliver(text)` xóa khỏi cả `codes` và `code_set`.
   - `4`: đọc chuỗi nhiều số hiệu, gọi `tracker.batch(text)` (tra bằng `has_list`).
   - `5`: gọi `benchmark()` và in bảng so sánh thời gian, bộ nhớ.
   - `6`: in số bưu gửi còn lại và `Tạm biệt!`, rồi `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. has_list và deliver: giải thuật, chạy tay

- **Giải thuật `has_list(code)`**:
  - **B1**: Tìm `pos = bisect_left(self.codes, code)`.
  - **B2**: Trả về `pos < len(self.codes) and self.codes[pos] == code` (kiểm tra `pos < len` trước để tránh `IndexError` khi `code` lớn hơn mọi phần tử hoặc list rỗng).
- **Giải thuật `deliver(text)`**:
  - **B1**: Chuẩn hóa và kiểm tra `code = check_code(text)`.
  - **B2**: Nếu `code not in self.code_set` thì báo `ValueError(f"Không có số hiệu: {code}")`.
  - **B3**: Tìm `pos = bisect_left(self.codes, code)`, xóa `self.codes.pop(pos)` và `self.code_set.remove(code)`. Trả về `code`.
- **Chạy tay trên `make_codes()`** (8 phần tử từ `EE100200301VN` đến `EE100200520VN`):
  - Với `EE100200342VN` (có trong kho): `bisect_left` trả `pos = 2`. `2 < 8` và `codes[2] == "EE100200342VN"` -> `has_list` trả `True`; `deliver` gọi `codes.pop(2)` và `code_set.remove(...)`.
  - Với `EE100200999VN` (lớn hơn mọi số hiệu): `bisect_left` trả `pos = 8`. Điều kiện `pos < 8` là `False` -> `has_list` trả `False` an toàn (không lỗi chỉ số); `deliver` báo `Không có số hiệu: EE100200999VN`.

## 4. Số đo và Big-O

Phiên bản Python, máy đo: Python 3.14.2, Windows 11.

| n | list nhị phân (ms) | set (ms) | list (KB) | set (KB) |
|---|---|---|---|---|
| 100000 | 37.2 | 8.4 | 782 | 4096 |
| 200000 | 42.2 | 6.1 | 1586 | 8192 |
| 400000 | 55.8 | 8.0 | 3215 | 16384 |

| Thao tác | `list` xếp sẵn | `set` |
|---|---|---|
| Tra cứu (`has_list` / `has_set`) | $O(\log n)$ | $O(1)$ trung bình |
| Nhận (`add`) | $O(n)$ (tìm `bisect_left` $O(\log n)$, chèn `insert` dịch mảng $O(n)$) | $O(1)$ trung bình |
| Phát xong (`deliver`) | $O(n)$ (tìm `bisect_left` $O(\log n)$, xóa `pop` dịch mảng $O(n)$) | $O(1)$ trung bình |

## 5. Chọn list hay set

- **Khi nào chọn `list` xếp sẵn dù tra chậm hơn `set`**:
  - Cần in hoặc duyệt toàn bộ danh sách theo thứ tự tăng dần mà không phải sắp xếp lại.
  - Cần tìm phần tử lân cận (số hiệu kế tiếp, lọc theo khoảng mã từ A đến B).
  - Bị giới hạn RAM nghiêm ngặt (`list` chỉ tốn ~1/5 bộ nhớ so với `set`: `3215 KB` so với `16384 KB` ở 400.000 phần tử).
- **Đề xuất cho bưu cục**: Trong nghiệp vụ quét nhận/phát liên tục và kiểm tra nhanh theo từng số hiệu tại quầy, nên dùng **`set`** (chỉ tốn thêm vài MB RAM nhưng mọi thao tác tra, thêm, xóa đều đạt $O(1)$); khi cuối ca cần in danh sách theo thứ tự thì gọi `sorted(code_set)` một lần.
