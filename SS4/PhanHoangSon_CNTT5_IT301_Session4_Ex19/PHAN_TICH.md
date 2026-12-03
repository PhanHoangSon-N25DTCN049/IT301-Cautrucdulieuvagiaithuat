# Phân tích và thiết kế: báo cáo chi tiêu theo cây danh mục

## 1. Input / Output

Một danh mục là tuple `(tên, items)`. `items` là list số tiền (số âm là hoàn
tiền) hoặc các tuple danh mục con cùng dạng. Các hàm chỉ đọc cây, không sửa
dữ liệu đầu vào.

| Hàm | Input | Trả về khi chạy bình thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `category_total(category)` | Một danh mục `(str, list)` | Số nguyên tổng các giao dịch trực tiếp và mọi danh mục con | Danh mục rỗng trả `0`; số âm được cộng như khoản hoàn tiền. |
| `report_lines(category, level=0)` | Danh mục và cấp thụt lề | List dòng, cha trước con, mỗi cấp thụt hai dấu cách | Danh mục rỗng vẫn có dòng tổng `0đ`; không sửa cây. |
| `find_path(category, name)` | Cây và tên cần tìm | Đường dẫn `Gốc > ... > Danh mục` tới kết quả đầu tiên theo thứ tự báo cáo | Chuẩn hóa khoảng trắng và chữ thường; tên không có trả `None`; tên trùng lấy nhánh đầu tiên. |
| `category_report(category)` | Một danh mục | Chuỗi nhiều dòng nối bằng `\n` từ `report_lines` | Cây rỗng vẫn có dòng tên danh mục với `0đ`. |

Ví dụ bẫy:

```text
category_total(("Cà phê", [45000, 30000, -30000])) -> 45000
find_path(june, " xe  ÔM ") -> "Tháng 6 > Di chuyển > Xe ôm"
find_path(june, "Du lịch") -> None
```

## 2. Ba câu hỏi kiểm tra đệ quy và độ sâu

| Hàm | Điều kiện cơ sở | Cách ghép kết quả | Cách tiến về cơ sở |
|---|---|---|---|
| `category_total` | Danh mục không có phần tử: tổng khởi đầu là 0 | Cộng từng số tiền hoặc tổng đệ quy của danh mục con | Mỗi lời gọi con xử lý một cây con nhỏ hơn, nên không thể sâu hơn cây đầu vào |
| `report_lines` | Danh mục không có danh mục con: chỉ tạo dòng hiện tại | Tạo dòng cha trước, sau đó nối lần lượt các dòng của từng con | Mỗi lần gọi giảm còn một danh mục con |
| `find_path` | Tên danh mục hiện tại khớp thì trả đường dẫn; hết cây con thì trả `None` | Trả ngay đường dẫn tìm được; chỉ tiếp tục nhánh tiếp theo nếu con trả `None` | Mỗi lời gọi đi xuống một danh mục con; cây hữu hạn nên tới lá hoặc tìm thấy tên |

Cả ba hàm dùng đệ quy theo cây; độ sâu stack tối đa là D lời gọi cho cây
D cấp (mức gốc được tính là cấp 1). Ứng dụng giới hạn 300 cấp, thấp hơn
giới hạn đệ quy mặc định của Python; các kiểm tra xác nhận cả ba thao tác
chạy được trên cây sâu 300 cấp. `category_report` gọi `report_lines` và
ghép kết quả, không tự đệ quy.

## 3. Cây danh mục tháng 6 và thứ tự gọi `report_lines`

```text
Tháng 6
├── Ăn uống
│   └── Cà phê
├── Di chuyển
│   ├── Xe ôm
│   └── Xăng
├── Hóa đơn
└── Giải trí
```

Thứ tự lời gọi đệ quy, cũng là thứ tự dòng được trả về:

| STT | Lời gọi | Dòng tương ứng |
|---:|---|---|
| 1 | `report_lines(Tháng 6, 0)` | `Tháng 6: 985.000đ` |
| 2 | `report_lines(Ăn uống, 1)` | `  Ăn uống: 250.000đ` |
| 3 | `report_lines(Cà phê, 2)` | `    Cà phê: 45.000đ` |
| 4 | `report_lines(Di chuyển, 1)` | `  Di chuyển: 165.000đ` |
| 5 | `report_lines(Xe ôm, 2)` | `    Xe ôm: 65.000đ` |
| 6 | `report_lines(Xăng, 2)` | `    Xăng: 100.000đ` |
| 7 | `report_lines(Hóa đơn, 1)` | `  Hóa đơn: 570.000đ` |
| 8 | `report_lines(Giải trí, 1)` | `  Giải trí: 0đ` |

Mỗi lần gọi thêm dòng danh mục hiện tại trước khi duyệt các con theo thứ tự
trong list. Vì mỗi lời gọi con hoàn thành và trả list dòng của nó trước khi
xét phần tử tiếp theo, kết quả là thứ tự duyệt trước-sâu (pre-order), đúng thứ
tự yêu cầu của báo cáo.

## 4. Giá trị trả về của `find_path`

Hàm phụ `search` thêm tên danh mục hiện tại vào đường dẫn đang xét. Nếu tên
đã chuẩn hóa khớp thì nối đường dẫn và trả kết quả ngay. Nếu một danh mục con
trả chuỗi đường dẫn, lời gọi cha lập tức truyền nguyên chuỗi đó lên; do đó
không duyệt các nhánh sau và tên trùng đầu tiên được chọn.

Nếu một nhánh không có tên cần tìm, `search` bỏ tên hiện tại khỏi đường dẫn
và trả `None`. Lời gọi cha nhận `None` thì mới tiếp tục danh mục con kế tiếp.
Nếu tất cả con đều trả `None`, `None` được truyền tiếp lên tới gốc. List
đường dẫn là biến nội bộ, không làm thay đổi cây đầu vào.

## 5. Độ phức tạp

Gọi N là tổng số phần tử (danh mục và giao dịch), D là số cấp, C là số danh
mục. Bảng dưới ghi thời gian xấu nhất; chi phí tạo chuỗi đường dẫn/báo cáo
được tính theo độ dài đầu ra.

| Hàm | Thời gian | Bộ nhớ phụ, kể cả stack |
|---|---:|---:|
| `category_total` | O(N) | O(D) stack |
| `report_lines` | O(N*D) worst case do tính lại tổng mỗi danh mục | O(C + D), gồm dòng kết quả và stack |
| `find_path` | O(N + D) | O(D), gồm đường dẫn và stack |
| `category_report` | O(N*D + L), L là số ký tự đầu ra | O(C + D + L) |

Trong `report_lines`, mỗi danh mục gọi `category_total` trên toàn bộ cây con
của nó. Với cây sâu D cấp và mỗi cấp có một giao dịch trực tiếp, số phép cộng
qua tất cả các lần tính tổng là `D + (D-1) + ... + 1 = D(D+1)/2`, tức O(D²).
Nếu chỉ danh mục lá có giao dịch thì số phép cộng nhỏ hơn, khoảng O(D), nhưng
trường hợp tổng quát vẫn có thể là bậc hai.

Có thể giảm độ phức tạp bằng một helper hậu thứ tự trả về đồng thời tổng của
danh mục và các dòng báo cáo của cây con; cha cộng các tổng con đã tính và
thêm dòng của mình. Như vậy mỗi giao dịch và danh mục chỉ được xử lý một lần,
thời gian O(N), ngoài chi phí tạo chuỗi đầu ra.

## Nghiên cứu mở rộng: JSON

JSON biểu diễn cấu trúc lồng nhau bằng object (cặp khóa/giá trị trong `{}`),
array (danh sách trong `[]`), chuỗi, số, boolean và `null`. JSON không có kiểu
tuple của Python: khi `json.dumps` tuần tự hóa tuple, tuple được biểu diễn
thành JSON array; sau `json.loads`, array trở thành Python list. JSON object
được giải mã thành Python `dict`. Vì vậy nghiên cứu dùng object có `"name"`
và `"items"`, rồi chuyển từng object danh mục thành tuple `(name, items)` và
đệ quy chuyển các object con; các giá trị số được giữ nguyên.

`nghien_cuu.py` đọc dữ liệu cây tháng 7 bằng `json.loads`, chuyển đổi rồi gọi
`category_report`. Kết quả:

```text
Tháng 7: 284.000đ
  Ăn uống: 260.000đ
    Cà phê: 80.000đ
  Di chuyển: 24.000đ
    Xe buýt: 24.000đ
  Mua sắm: 0đ
```

### Nguồn

1. Python Software Foundation, [JSON encoder and decoder](https://docs.python.org/3/library/json.html): bảng chuyển đổi Python/JSON, `json.loads` và `json.dumps`.
2. Ecma International, [ECMA-404: The JSON data interchange syntax](https://www.ecma-international.org/publications-and-standards/standards/ecma-404/).
