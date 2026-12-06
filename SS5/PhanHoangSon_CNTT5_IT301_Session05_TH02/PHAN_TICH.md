# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (`str` -> `int` từ 1.000.000 đến 10.000.000.000), lãi suất (`str` -> `int` điểm cơ bản từ 0 đến 2000) | `Đã lưu: gửi <tiền>, lãi <x.xx>%/năm.` | Tiền gửi sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; lãi suất sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`. Giữ nguyên dữ liệu cũ (nếu có). |
| 2. Số dư sau n tháng | Số tháng (`str` -> `int` từ 1 đến 600) | `Sau <n> tháng: <tiền>` | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; số tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600`. |
| 3. Số tháng để đạt mục tiêu | Số tiền mục tiêu (`str` -> `int` từ 1.000.000 đến 10.000.000.000) | `Cần <k> tháng để đạt <tiền>.` (nếu mục tiêu <= tiền gửi thì `k = 0`) | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; lãi một tháng bằng 0: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`; cần hơn 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`. |
| 4. Bảng số dư cuối mỗi năm | Số năm (`str` -> `int` từ 1 đến 50) | Từng dòng `Năm <i>: <tiền>` với `i` từ 1 đến số năm | Chưa nhập chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`; số năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50`. |
| 5. Thoát / Menu sai | Lựa chọn menu (`str`) | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` rồi kết thúc | Không thuộc `1`..`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu. |

## 2. Luồng chương trình

```text
Khởi tạo principal = None, rate_bp = None
Lặp vô hạn:
    In menu chính (1-5)
    Đọc choice
    Nếu choice == "1":
        Thử đọc và kiểm tra tiền gửi (parse_money) và lãi suất (parse_rate)
        Nếu hợp lệ: lưu principal, rate_bp và in thông báo đã lưu
        Nếu ValueError: in "Lỗi: " + thông báo lỗi
    Ngược lại nếu choice thuộc {"2", "3", "4"}:
        Nếu principal is None hoặc rate_bp is None:
            In "Chưa nhập tiền gửi và lãi suất (chức năng 1)."
            Quay lại đầu vòng lặp
        Thử:
            Nếu choice == "2": đọc số tháng (1..600), gọi balance_after, in kết quả
            Nếu choice == "3": đọc mục tiêu (parse_money), gọi months_to_reach, in kết quả
            Nếu choice == "4": đọc số năm (1..50), gọi yearly_table, in từng năm
        Nếu ValueError:
            In "Lỗi: " + thông báo lỗi
    Ngược lại nếu choice == "5":
        In lời cảm ơn và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months <= 0`: trả về `principal` | Tính `monthly_interest = principal * rate_bp // 120000`, gọi `balance_after(principal + monthly_interest, rate_bp, months - 1)` | Tham số `months` là số nguyên không âm giảm đúng 1 đơn vị sau mỗi lần gọi nên chắc chắn chạm `0`. |
| `months_to_reach(principal, rate_bp, target, months=0)` | (1) `principal >= target`: trả về `months`; (2) `months >= MAX_MONTHS`: báo `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`; (3) `monthly_interest == 0`: báo `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")` | Tính `monthly_interest = principal * rate_bp // 120000`, gọi `months_to_reach(principal + monthly_interest, rate_bp, target, months + 1)` | Nếu `monthly_interest == 0` (lãi suất 0% hoặc số dư quá nhỏ) hàm dừng ngay ở tầng hiện tại. Ngược lại `principal` tăng ít nhất 1 đồng mỗi tháng và `months` tăng 1 mỗi tầng, nên chắc chắn đạt `target` hoặc chạm trần `MAX_MONTHS = 600`. |
| `yearly_table(principal, rate_bp, years)` | `years <= 0`: trả về `[]` | Tính `year_end_balance = balance_after(principal, rate_bp, 12)`, trả về `[year_end_balance] + yearly_table(year_end_balance, rate_bp, years - 1)` | Tham số `years` giảm 1 sau mỗi lần gọi nên chắc chắn về `0`; mỗi lần gọi `balance_after(..., 12)` cũng dừng sau 12 bước. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- Khi gọi `months_to_reach(principal, rate_bp, target, months=0)`, số tầng gọi đệ quy tăng từ `months = 0` đến tối đa `months = 600` (tức là tối đa **601 khung lời gọi** đồng thời trên call stack).
- Trong Python, giới hạn độ sâu đệ quy mặc định (`sys.getrecursionlimit()`) là **1000** khung (trong đó đã bao gồm một số khung của `main()` và runtime).
- Nếu không có giới hạn `MAX_MONTHS = 600`, một mục tiêu lớn với lãi suất nhỏ (ví dụ gửi 1.000.000đ, lãi 6,5%/năm, mục tiêu 10.000.000.000đ cần hơn 1.700 tháng) sẽ đẩy số khung vượt quá 1000 và làm chương trình dừng đột ngột với `RecursionError`.
- Việc đặt giới hạn `MAX_MONTHS = 600` (50 năm, phù hợp thực tế tư vấn tiết kiệm) đảm bảo số khung tối đa là 601, luôn nằm an toàn dưới ngưỡng 1000 của Python và trả về thông báo nghiệp vụ rõ ràng thay vì `RecursionError`.
