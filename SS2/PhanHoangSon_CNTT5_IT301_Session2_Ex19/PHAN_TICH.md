# Phân tích và thiết kế: công cụ tra cứu cho chăm sóc khách hàng

## 1. Input / Output

`orders` là `list[dict]`; mỗi đơn có các trường chuỗi `code`, `buyer` và
`status`. `line` là một chuỗi lệnh. Các hàm chỉ đọc dữ liệu đơn, không sửa
list `orders`.

| Hàm | Đầu vào | Kết quả thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `find_order(orders, code)` | List đơn và mã đơn dạng chuỗi. So sánh mã chính xác; việc đổi mã gõ vào thành chữ hoa do `handle` thực hiện. | Trả về `(vị_trí_1_based, số_đơn_đã_xét)` khi tìm thấy. | Không tìm thấy trả về `(None, len(orders))`; tìm ở đơn đầu trả `(1, 1)`. |
| `count_status(orders, status)` | List đơn và trạng thái dạng chuỗi. | Số đơn có trạng thái trùng, không phân biệt hoa thường nhờ `casefold()`. | Không có đơn phù hợp trả `0`; trạng thái nhiều từ được `handle` ghép bằng một dấu cách. |
| `orders_of(orders, buyer)` | List đơn và mã khách dạng chuỗi. | List mã đơn của khách, theo thứ tự gốc. | Khách không có đơn trả list rỗng; so sánh mã khách không phân biệt hoa thường. |
| `duplicate_codes(orders)` | List đơn có trường `code` dạng chuỗi. | List mã xuất hiện ít nhất hai lần, mỗi mã một lần và theo thứ tự tăng dần. | List rỗng hoặc không có mã lặp trả `[]`; mã lặp ba lần vẫn chỉ trả một lần. |
| `handle(orders, line)` | List đơn và dòng lệnh dạng chuỗi. | Trả một dòng thông báo cho `TIM`, `DEM`, `KHACH` hoặc `TRUNG`. | Dòng trống, thiếu tham số, lệnh lạ, không tìm thấy mã/khách và không có mã trùng đều có thông báo riêng theo đề. |

## 2. Cách làm, trường hợp tốt nhất và xấu nhất của từng hàm

- **`find_order` — tìm kiếm tuần tự:** duyệt từ đầu list, tăng bộ đếm số đơn đã
  xét và dừng ngay khi thấy mã. Trường hợp tốt nhất là mã ở đơn đầu, Θ(1);
  trường hợp xấu nhất là mã ở cuối hoặc không có mã, Θ(n). Trả về số đơn thực
  tế đã xét để `handle` in đúng vị trí và số lượng.
- **`count_status` — đếm bằng một lượt duyệt:** chuẩn hóa trạng thái truy vấn
  một lần rồi so sánh với trạng thái của từng đơn bằng `casefold()`. Luôn phải
  duyệt hết list nên cả trường hợp tốt nhất và xấu nhất đều Θ(n).
- **`orders_of` — lọc bằng một lượt duyệt:** so sánh mã khách với từng đơn và
  thêm mã đơn khớp vào list kết quả. Luôn duyệt hết list, Θ(n); thứ tự kết quả
  giữ nguyên thứ tự đầu vào.
- **`duplicate_codes` — sắp xếp bản sao rồi gom nhóm:** tạo list mã mới, sắp
  xếp list đó và đi qua từng nhóm mã liền nhau. Nếu một nhóm có ít nhất hai
  phần tử, thêm mã nhóm đúng một lần. Với Timsort, đầu vào đã có thứ tự có
  trường hợp tốt Θ(n); trường hợp xấu là Θ(n log n). Việc gom nhóm luôn Θ(n).
- **`handle` — phân tích và điều phối lệnh:** `split()` xử lý các khoảng trắng,
  tên lệnh được đổi thành chữ hoa, rồi gọi hàm phù hợp. `DEM` ghép phần trạng
  thái còn lại bằng một dấu cách; mã đơn đổi thành chữ hoa và mã khách thành
  chữ thường. Các lỗi cú pháp, dòng trống và tên lệnh lạ được trả thông báo
  riêng. Chi phí phụ thuộc lệnh: `TIM`, `DEM`, `KHACH` là O(n), còn `TRUNG`
  là O(n log n).

Các ví dụ đầu ra theo bẫy của đề:

```text
TIM dh1004       -> Đơn DH1004: Đang giao (vị trí 4, đã xét 4 đơn).
TIM DH9999       -> Không tìm thấy DH9999 (đã xét 6 đơn).
  dem   đang giao -> Có 2 đơn "đang giao".
KHACH An.Nguyen  -> Khách an.nguyen có 3 đơn: DH1001, DH1003, DH1005.
KHACH dung.pham  -> Khách dung.pham chưa có đơn.
TRUNG            -> Có 1 mã đơn trùng: DH1002.
TIM              -> Thiếu thông tin. Cú pháp: TIM <mã đơn>
XOA DH1001       -> Lệnh không hợp lệ: XOA
dòng chỉ có khoảng trắng -> Chưa nhập lệnh.
```

## 3. `duplicate_codes`: so sánh hai cách, mã giả

### Cách 1 — so sánh từng cặp

So sánh mỗi mã với các mã phía sau. Khi thấy cặp trùng, chỉ thêm mã nếu mã ấy
chưa có trong kết quả; sau cùng sắp xếp kết quả để thỏa yêu cầu thứ tự tăng
dần.

```text
duplicates = []
với i từ 0 đến n - 1:
    với j từ i + 1 đến n - 1:
        nếu code[i] == code[j] và code[i] chưa có trong duplicates:
            thêm code[i] vào duplicates
sắp xếp duplicates
trả về duplicates
```

Hai vòng lặp có thể xét n(n-1)/2 cặp, tức **19.999.900.000 cặp** với 200.000
đơn; kiểm tra mã đã thêm trong list kết quả còn có thể tốn thêm thời gian. Đây
là Θ(n²), không phù hợp giới hạn ba giây. Không chạy phép đo trực tiếp ở kích
thước này vì số phép so sánh tối đa đã lên tới hàng chục tỷ.

### Cách 2 — sắp xếp bản sao và gom nhóm (được dùng trong `cskh.py`)

Sắp xếp các mã trong một list mới. Mỗi nhóm mã giống nhau nằm liền nhau; khi
độ dài nhóm từ hai trở lên, thêm mã nhóm một lần rồi chuyển đến nhóm tiếp
theo. Chính thao tác thêm một lần sau khi đếm xong cả nhóm bảo đảm mã xuất
hiện nhiều lần vẫn chỉ xuất hiện một lần trong kết quả.

```text
codes = sắp xếp(list mới gồm code của mỗi đơn)
duplicates = []
i = 0
trong khi i < độ dài(codes):
    end = i + 1
    trong khi end < độ dài(codes) và codes[end] == codes[i]:
        end = end + 1
    nếu end - i >= 2:
        thêm codes[i] vào duplicates
    i = end
trả về duplicates
```

Thời gian xấu nhất O(n log n), bộ nhớ phụ O(n). Với 200.000 đơn, cách này chỉ
cần sắp xếp bản sao rồi duyệt tuyến tính một lần; trong kiểm tra tự động, kết
quả đáp ứng giới hạn ba giây. Vì vậy chọn cách sắp xếp thay vì so từng cặp.
List `orders` gốc không bị thay đổi.

## 4. Độ phức tạp

Với n là số đơn và k là số mã được trả về bởi `orders_of`:

| Hàm | Thời gian xấu nhất | Bộ nhớ phụ |
|---|---:|---:|
| `find_order` | O(n) | O(1) |
| `count_status` | O(n) | O(1) |
| `orders_of` | O(n) | O(k) cho list kết quả |
| `duplicate_codes` | O(n log n) | O(n) |
| `handle` — lệnh thường / `TRUNG` | O(n) / O(n log n) | O(k) / O(n) |

## Nghiên cứu mở rộng

### Vì sao `dict` tra cứu khóa thường không phải duyệt toàn bộ list?

`dict` lưu khóa theo cấu trúc băm: Python tính giá trị băm của khóa rồi dùng nó
để tìm vị trí lưu trữ, thay vì so sánh khóa lần lượt từ đầu đến cuối như tìm
trong list. Vì vậy, tra cứu thường có thời gian trung bình O(1), với giả định
hàm băm phân bố tốt; nếu nhiều khóa va chạm, trường hợp xấu nhất có thể là
O(n). `Counter` là lớp con của `dict`, dùng khóa là phần tử cần đếm và giá trị
là số lần xuất hiện.

### So sánh bằng `timeit`

`nghien_cuu.py` tạo 200.000 đơn theo cùng mẫu dữ liệu của kiểm tra: 150.000 mã
khác nhau, trong đó có 50.000 mã xuất hiện hai lần. Cả hai hàm được đo trên
cùng list, mỗi lượt chạy một lần, lặp năm lượt và lấy trung vị. Cách sắp xếp
tạo bản sao mã, gom các mã đứng cạnh nhau và thêm mã vào kết quả một lần cho
mỗi nhóm có ít nhất hai phần tử. Cách `Counter` đếm mỗi mã rồi lọc các mã có
số đếm từ hai trở lên.

| Cách làm | Thời gian với 200.000 đơn |
|---|---:|
| Sắp xếp bản sao | 0.035356 giây |
| `Counter` | 0.033826 giây |

`Counter` chỉ được dùng trong `nghien_cuu.py` cho mục mở rộng; phần chính
`cskh.py` dùng sắp xếp vì đề không cho dùng `dict` hay `collections` để cài
đặt các hàm.

Phiên bản Python: **3.14.2 (64-bit)**. Máy đo: **Windows 11**, Intel Core
i5-12450HX, model hệ thống 83GS. Số đo phụ thuộc máy và tải hệ thống.

`Counter` giữ thứ tự chèn khi duyệt các khóa, không tự sắp xếp theo mã. Vì vậy,
để kết quả theo thứ tự tăng dần như yêu cầu, cần bọc các mã trùng trong
`sorted(...)`. Trong lần đo này `Counter` nhanh hơn một chút, với độ phức tạp
trung bình O(n + d log d), trong đó d là số mã trùng phân biệt; cách sắp xếp
có O(n log n). Chênh lệch nhỏ và có thể thay đổi theo dữ liệu, máy và tải hệ
thống, nên đây không phải bảo đảm `Counter` luôn nhanh hơn.

### Nguồn đã đọc

1. Python Software Foundation, [`collections.Counter`](https://docs.python.org/3/library/collections.html#collections.Counter): mô tả `Counter` là lớp con của `dict` để đếm các đối tượng hashable.
2. Python Software Foundation, [Time complexity of built-in types](https://docs.python.org/3/builtins/time-complexity.html): độ phức tạp trung bình và trường hợp xấu của thao tác trên `dict` trong CPython.
