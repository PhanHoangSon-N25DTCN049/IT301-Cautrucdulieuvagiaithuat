# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Kiểm tra mã vận đơn (1: kiểm tra mã) | Lựa chọn phụ `1` (`str`), mã vận đơn (`str`, có thể chứa khoảng trắng, gạch ngang, chữ thường) | `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`. |
| 1. Kiểm tra mã vận đơn (2: tính chữ số kiểm tra) | Lựa chọn phụ `2` (`str`), 9 chữ số đầu (`str`) | `Mã đầy đủ: JT<10 chữ số>` | Không đủ hoặc không phải 9 chữ số: `Lỗi: Cần đúng 9 chữ số`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Nhận đơn | Mã vận đơn (`str`), tên người nhận (`str`) | `Đã nhận <MÃ> cho <tên>. Có <n> đơn.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; sai Luhn: `Lỗi: Mã vận đơn sai chữ số kiểm tra`; trùng mã: `Lỗi: Mã <MÃ> đã được nhận`; thiếu tên: `Lỗi: Người nhận không được để trống`. Danh sách không bị thay đổi khi có lỗi. |
| 3. Kiểm tra lô mã của đối tác | Chuỗi các mã cách nhau bởi dấu phẩy (`str`) | `Hợp lệ <a>/<n> mã.` và `Mã sai: <mã 1>, <mã 2>, ...` (giữ thứ tự, bỏ khoảng trắng hai đầu) | Lô rỗng: `Hợp lệ 0/0 mã.`, không in dòng `Mã sai`; lô không có mã sai: chỉ in `Hợp lệ <n>/<n> mã.`. |
| 4. Xem đơn đã nhận | Không có | Từng dòng `<stt>. <MÃ> \| <người nhận>` | Danh sách rỗng: `Chưa có đơn nào.` |
| 5. Thoát / Menu sai | Lựa chọn menu chính (`str`) | `Đã đóng ca nhận hàng. Tạm biệt!` rồi kết thúc | Không thuộc `1`..`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo parcels = make_parcels()
Lặp vô hạn:
    In menu chính (1-5)
    Đọc choice
    Nếu choice == "1":
        In menu phụ (1: kiểm tra một mã, 2: tính chữ số kiểm tra)
        Đọc sub_choice
        Thử xử lý theo sub_choice (normalize + is_valid hoặc kiểm tra 9 chữ số + check_digit)
        Nếu ValueError: in "Lỗi: " + thông báo
    Ngược lại nếu choice == "2":
        Đọc mã vận đơn và tên người nhận
        Thử gọi receive(parcels, code_text, name) và in xác nhận
        Nếu ValueError: in "Lỗi: " + thông báo
    Ngược lại nếu choice == "3":
        Đọc chuỗi lô mã, tách theo dấu phẩy (chuỗi rỗng -> list rỗng)
        Gọi invalid_codes(codes), in số mã hợp lệ và danh sách mã sai (nếu có)
    Ngược lại nếu choice == "4":
        In danh sách các đơn đã nhận theo thứ tự
    Ngược lại nếu choice == "5":
        In lời tạm biệt và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean(text)` | `text == ""`: trả về `""` | Xét ký tự đầu `text[0]`: nếu là dấu cách hoặc `-` thì bỏ qua, ngược lại đổi thành chữ hoa rồi ghép trước `clean(text[1:])` | Độ dài chuỗi `text` giảm đúng 1 ký tự sau mỗi lần gọi nên chắc chắn về 0. |
| `luhn_sum(digits, double)` | `digits == ""`: trả về `0` | Lấy chữ số cuối `int(digits[-1])`, nếu `double` là `True` thì nhân 2 (trừ 9 nếu > 9), cộng với `luhn_sum(digits[:-1], not double)` | Độ dài chuỗi `digits` giảm đúng 1 chữ số sau mỗi lần gọi nên chắc chắn về 0. |
| `invalid_codes(codes)` | `codes == []`: trả về `[]` | Lấy mã đầu `codes[0].strip()`, kiểm tra `normalize` và `is_valid`; nếu sai thì ghép `[raw_code]` trước `invalid_codes(codes[1:])`, nếu đúng thì trả về `invalid_codes(codes[1:])` | Số phần tử của `codes` giảm đúng 1 sau mỗi lần gọi nên chắc chắn rỗng. |

Chạy tay `luhn_sum("8402193752", False)`:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---:|---:|---|---:|
| 1 | 2 | Không (`False`) | 2 |
| 2 | 5 | Có (`True`) | 1 (5 x 2 = 10 -> 10 - 9 = 1) |
| 3 | 7 | Không (`False`) | 7 |
| 4 | 3 | Có (`True`) | 6 (3 x 2 = 6) |
| 5 | 9 | Không (`False`) | 9 |
| 6 | 1 | Có (`True`) | 2 (1 x 2 = 2) |
| 7 | 2 | Không (`False`) | 2 |
| 8 | 0 | Có (`True`) | 0 (0 x 2 = 0) |
| 9 | 4 | Không (`False`) | 4 |
| 10 | 8 | Có (`True`) | 7 (8 x 2 = 16 -> 16 - 9 = 7) |
| 11 | `""` | Không (`False`) | 0 (trường hợp cơ sở) |

Tổng cộng: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40`. Vì `40 % 10 == 0` nên mã `JT8402193752` hợp lệ.

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

- Chuỗi (`str`) trong Python là bất biến (immutable), nên mỗi lần cắt `text[1:]` tạo ra một đối tượng chuỗi mới và sao chép toàn bộ các ký tự còn lại.
- Với chuỗi đầu vào dài $n$ ký tự:
  - Tầng 1 gọi `text[1:]` sao chép $n - 1$ ký tự.
  - Tầng 2 sao chép $n - 2$ ký tự.
  - ...
  - Tầng $n - 1$ sao chép $1$ ký tự; tầng $n$ sao chép $0$ ký tự.
- Tổng số ký tự phải sao chép chỉ riêng cho phép cắt `text[1:]` là:

$$(n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$

- Do đó, độ phức tạp thời gian của thao tác cắt chuỗi lặp lại là $O(n^2)$ (và tương tự khi nối `first_char.upper() + rest` cũng tốn tổng $O(n^2)$). Với mã vận đơn ngắn (khoảng 12-20 ký tự), chi phí này không đáng kể, nhưng với chuỗi dài thì đệ quy theo chỉ số hoặc dùng vòng lặp sẽ hiệu quả hơn nhiều.
