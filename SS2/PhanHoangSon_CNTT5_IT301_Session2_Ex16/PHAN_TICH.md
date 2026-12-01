# Phân tích và thiết kế: đối soát đơn hàng

## 1. Input / Output

Đầu vào của cả ba hàm là hai `list[str]`: `ours` chứa mã đơn của Shopee và
`carrier` chứa mã đơn của đơn vị vận chuyển. Mã được chuẩn hóa bằng cách bỏ
khoảng trắng ở hai đầu và chuyển thành chữ hoa. Các list chỉ chứa chuỗi hợp lệ;
các hàm không thay đổi list đầu vào.

| Hàm | Trả về khi hai danh sách khớp | Trả về khi không khớp |
|---|---|---|
| `same_orders_v1(ours, carrier)` | `True` khi số lượng và số lần xuất hiện của từng mã chuẩn hóa bằng nhau, không kể thứ tự. Hai list rỗng cũng trả về `True`. | `False` nếu số lượng khác nhau hoặc có mã/số lần xuất hiện không khớp. |
| `same_orders_v2(ours, carrier)` | Cùng kết quả với v1. | Cùng kết quả với v1. |
| `reconcile_message(ours, carrier)` | `"Khớp n đơn."`; riêng hai list rỗng trả về `"Chưa có đơn để đối soát."` | Nếu số lượng khác nhau, thông báo số đơn hai bên; nếu bằng nhau nhưng mã khác, trả về `"Lệch: có mã đơn không khớp."` |

Khác thứ tự và khác cách viết (chữ hoa/thường, khoảng trắng) vẫn khớp sau khi
chuẩn hóa. Mã trùng được tính theo đúng số lần xuất hiện; chẳng hạn hai list có
cùng các mã nhưng số lần lặp khác nhau thì không khớp. `reconcile_message`
kiểm tra số lượng trước khi so mã, nên hai list rỗng có thông báo riêng và hai
list khác số lượng được báo ngay.

## 2. Giải pháp 1: dò và loại mã đã ghép

**Ý tưởng:** Tạo một bản sao danh sách mã của đơn vị vận chuyển sau khi chuẩn
hóa. Với từng mã của Shopee, tìm một mã bằng nó trong bản sao rồi loại đúng một
lần xuất hiện; nếu không tìm thấy thì hai danh sách không khớp.

**Minh họa:** Với Shopee `[DH9001, DH9002, DH9003]` và vận chuyển
`[DH9003, dh9001, DH9002]`, lần lượt ghép và loại `DH9001`, `DH9002`, rồi
`DH9003`; danh sách chờ trở thành rỗng nên hai bên khớp.

**Mã giả:**

```text
nếu độ dài hai list khác nhau: trả về False
chuẩn hóa các mã của carrier thành danh sách còn_chờ
với mỗi mã trong ours:
    chuẩn hóa mã
    tìm vị trí mã trong còn_chờ
    nếu không tìm thấy: trả về False
    xóa đúng một mã tại vị trí đó khỏi còn_chờ
trả về True
```

Mỗi thao tác tìm/xóa có thể đi qua O(n) phần tử và lặp tối đa n lần, nên thời
gian O(n²); danh sách bản sao dùng O(n) bộ nhớ phụ. Cách loại từng lần xuất hiện
đảm bảo kiểm tra đúng số lượng mã trùng.

## 3. Giải pháp 2: sắp xếp rồi so sánh

**Ý tưởng:** Chuẩn hóa mã trong cả hai list vào hai danh sách mới, sắp xếp mỗi
danh sách rồi so sánh từng phần tử. Nếu hai list chuẩn hóa có cùng số lần xuất
hiện của mọi mã thì thứ tự đã sắp xếp của chúng giống nhau.

**Minh họa:** Hai list ví dụ sau chuẩn hóa và sắp xếp đều thành
`[DH9001, DH9002, DH9003]`, vì vậy chúng khớp dù thứ tự và kiểu viết ban đầu
khác nhau.

**Mã giả:**

```text
nếu độ dài hai list khác nhau: trả về False
chuẩn hóa và sắp xếp bản sao của ours
chuẩn hóa và sắp xếp bản sao của carrier
trả về kết quả so sánh hai danh sách đã sắp xếp
```

Sắp xếp tốn O(n log n), so sánh tốn tối đa O(n), tổng thời gian O(n log n);
hai danh sách chuẩn hóa dùng O(n) bộ nhớ phụ. So sánh toàn bộ danh sách đã sắp
xếp cũng phân biệt chính xác số lần xuất hiện của mỗi mã.

## 4. Đo thời gian bằng `timeit`

Mỗi kích thước có n mã ở mỗi bên. Hai list khớp, mã duy nhất, nhưng list
`carrier` được đảo ngược so với `ours` để tạo thứ tự khác; đo bằng
`timeit.repeat(number=1, repeat=3)` và lấy trung vị ba lần.

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---:|---:|---:|
| 1.000 | 0.004029 | 0.000178 |
| 2.000 | 0.016246 | 0.000313 |
| 4.000 | 0.066446 | 0.000709 |

Phiên bản Python: **3.14.2 (64-bit)**. Máy đo: **Windows 11**, Intel Core
i5-12450HX, model hệ thống 83GS. Kết quả phụ thuộc môi trường; cả hai cách đều
đạt yêu cầu chức năng, nhưng thời gian v1 tăng gần bốn lần khi n tăng gấp đôi,
phù hợp với độ phức tạp bậc hai. V2 nhanh hơn rõ rệt trong cả ba lần đo.

## 5. So sánh

| Tiêu chí | Giải pháp 1: dò và loại | Giải pháp 2: sắp xếp |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | 0.004029 / 0.016246 / 0.066446 giây | 0.000178 / 0.000313 / 0.000709 giây |
| Dễ đọc, dễ bảo trì | Cách ghép từng mã trực quan, nhưng cần hiểu việc loại đúng một bản sao để không sai với mã trùng. | Luồng xử lý chuẩn hóa, sắp xếp, so sánh ngắn gọn; tính đúng với mã trùng thể hiện trực tiếp qua so sánh list. |
| Phù hợp với bối cảnh | Không phù hợp để đối soát 50.000 mã vì tăng bậc hai. | Phù hợp hơn: chạy trong O(n log n), dùng bản sao nên giữ nguyên dữ liệu lưu trữ. |

**Lựa chọn:** `reconcile_message` dùng giải pháp 2. Đây là lựa chọn phù hợp
với yêu cầu tới 50.000 đơn trong 3 giây: kết quả đo nhanh hơn ở mọi kích thước
đã thử và tăng chậm hơn theo n. Giải pháp này cũng không sửa list gốc, đồng
thời xử lý đúng các mã trùng mà không cần `set`, `dict` hay `collections`.

## 6. Chạy tay với bẫy 2

Hai list đầu vào:

```text
ours   = [DH9001, DH9001, DH9002]
carrier = [DH9001, DH9002, DH9002]
```

| Bước | Giải pháp 1: dò và loại | Giải pháp 2: sắp xếp |
|---:|---|---|
| 1 | Chuẩn hóa `carrier`: `[DH9001, DH9002, DH9002]`. | Chuẩn hóa và sắp xếp `ours`: `[DH9001, DH9001, DH9002]`. |
| 2 | Mã `DH9001` đầu tiên tìm thấy ở vị trí 0; loại nó. Còn `[DH9002, DH9002]`. | Chuẩn hóa và sắp xếp `carrier`: `[DH9001, DH9002, DH9002]`. |
| 3 | Mã `DH9001` thứ hai không có trong danh sách còn lại; trả về `False`. | So sánh phần tử đầu: bằng `DH9001`. So sánh phần tử thứ hai: `DH9001` khác `DH9002`; trả về `False`. |
