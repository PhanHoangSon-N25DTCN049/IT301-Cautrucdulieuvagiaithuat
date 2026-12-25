# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Không có | Từng dòng `<st>. <mã> <tên> | <hạng> | <điểm> điểm | <giờ>` | Danh sách trống -> `Danh sách chờ đang trống`; cùng hạng & điểm thì giờ sớm hơn trước; không sửa danh sách gốc |
| 2. Thêm hành khách chờ | `code` (`VN` + 4 chữ số), `name`, `tier_text`, `points_text` (`0..10000000`), `time_text` (`HH:MM`) | `Đã thêm <MÃ>` | Kiểm tra theo thứ tự: mã sai -> `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`; trùng -> `Lỗi: Hành khách đã trong danh sách chờ: <MÃ>`; tên trống -> `Lỗi: Tên hành khách không được để trống`; hạng sai -> `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`; điểm sai -> `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`; giờ sai -> `Lỗi: Giờ check-in phải có dạng HH:MM` |
| 3. Cấp ghế Thương gia | `seats_text` (`str`: số nguyên `1..n`) | `Được nâng hạng:` kèm danh sách người được cấp và `Còn <n> hành khách chờ` | Danh sách trống -> `Lỗi: Danh sách chờ đang trống`; số ghế ngoài `1..n` -> `Lỗi: Số ghế phải từ 1 đến <n>`; người còn lại giữ nguyên thứ tự đăng ký |
| 4. Thoát | Không có | `Tạm biệt!` | Lựa chọn ngoài 1-4 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `waitlist = make_waitlist()` gồm 7 hành khách mẫu.
2. Lặp vô hạn:
   - Gọi `show_menu()` in menu 4 chức năng.
   - Đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Chức năng 1: gọi `priority_list(waitlist)` (sắp xếp bản sao bằng `sorted` với khóa tuple) và in ra bằng `show_rows`.
   - Chức năng 2: đọc 5 trường thông tin, gọi `add_passenger(...)` kiểm tra đúng thứ tự và thêm vào cuối `waitlist`.
   - Chức năng 3: đọc số ghế trống, gọi `upgrade(waitlist, seats_text)` cấp ghế cho `k` người ưu tiên nhất và giữ nguyên thứ tự đăng ký của những người còn lại.
   - Chức năng 4: in `Tạm biệt!` và `break`.
   - Bắt mọi `ValueError` để in `Lỗi: <thông báo>`.

## 3. Khóa tuple, chạy tay

- **Khóa tuple của `priority_list`**: `(TIER_RANK[r[2]], -r[3], r[4], r[0])`
  - Phần tử 0: `TIER_RANK[hạng]` (`0..4`, nhỏ hơn = hạng cao hơn).
  - Phần tử 1: `-điểm` (đổi dấu để điểm cao hơn có giá trị nhỏ hơn, đứng trước).
  - Phần tử 2: `giờ check-in` (`"HH:MM"`, chuỗi nhỏ hơn = sớm hơn, đứng trước).
  - Phần tử 3: `mã hành khách` (chuỗi nhỏ hơn đứng trước).
  - Python so sánh từng phần tử từ trái sang phải; chỉ khi phần tử trước bằng nhau mới xét phần tử kế tiếp.
- **Chạy tay trên 7 hành khách mẫu**:
  - `VN1001` (`Bạc`, 52000, `06:40`) -> khóa `(3, -52000, "06:40", "VN1001")`
  - `VN1002` (`Vàng`, 88000, `06:55`) -> khóa `(1, -88000, "06:55", "VN1002")`
  - `VN1003` (`Bạch kim`, 150000, `07:20`) -> khóa `(0, -150000, "07:20", "VN1003")`
  - `VN1004` (`Vàng`, 88000, `06:30`) -> khóa `(1, -88000, "06:30", "VN1004")`
  - `VN1005` (`Titan`, 61000, `06:10`) -> khóa `(2, -61000, "06:10", "VN1005")`
  - `VN1006` (`Thường`, 0, `06:05`) -> khóa `(4, 0, "06:05", "VN1006")`
  - `VN1007` (`Vàng`, 120000, `07:05`) -> khóa `(1, -120000, "07:05", "VN1007")`
- **Thứ tự kết quả**: `VN1003` (0), `VN1007` (1, -120000), `VN1004` (1, -88000, 06:30), `VN1002` (1, -88000, 06:55), `VN1005` (2), `VN1001` (3), `VN1006` (4).

## 4. Hai cách làm sai và kết quả sai

- **Cách sai 1 — So tên hạng thẻ như chuỗi tăng dần**:
  - Theo thứ tự chữ cái Unicode: `"Bạc" < "Bạch kim" < "Thường" < "Titan" < "Vàng"` (vì `'c' < 'h'` trong `"Bạc"` vs `"Bạch kim"`, và `'T' < 'V'`).
  - Kết quả sai: `VN1001` (Bạc) đứng trên `VN1003` (Bạch kim), và `VN1006` (Thường) đứng trên `VN1007` (Vàng).
- **Cách sai 2 — Dùng khóa `(TIER_RANK, điểm, giờ)` kèm `reverse=True`**:
  - Đảo ngược toàn bộ tuple làm `TIER_RANK` bị xếp ngược (Thường `4` lên đầu, Bạch kim `0` xuống cuối), đồng thời **giờ check-in** cũng bị đảo ngược (`06:55` đứng trước `06:30`, người check-in muộn lại được ưu tiên trước).

## 5. Big-O

- **`priority_list`**: $O(n \log n)$ thời gian (Timsort trên $n$ hành khách, mỗi lần tính khóa tra `TIER_RANK` mất $O(1)$) và $O(n)$ bộ nhớ phụ.
- **`upgrade`**: $O(n \log n)$ thời gian (gọi `priority_list` để chọn $k$ người đầu, sau đó dùng `set` $k$ mã để lọc lại `waitlist` trong $O(n)$) và $O(n)$ bộ nhớ phụ.
- **Vì sao tra `TIER_RANK` là $O(1)$**: `TIER_RANK` là `dict` (bảng băm) ánh xạ trực tiếp tên hạng sang số nguyên `0..4`, nên phép tra `TIER_RANK[r[2]]` tính băm và truy cập ô nhớ trực tiếp trong $O(1)$ trung bình, không cần duyệt tuần tự qua `TIERS`.
