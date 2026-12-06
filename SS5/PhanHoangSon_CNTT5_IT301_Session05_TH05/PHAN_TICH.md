# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Không có | `Số dư: <tiền> (tính bằng <đệ quy/vòng lặp>, <n> giao dịch)`; nếu lịch sử <= 500 giao dịch in thêm `Khoản chi lớn nhất: <mã> <tiền>` | Không có khoản chi (khi <= 500 giao dịch): `Chưa có khoản chi nào.`; lịch sử dài > 500 giao dịch: tự chuyển sang `vòng lặp`, không gặp `RecursionError`. |
| 2. Nạp hoặc chi | Loại giao dịch (`str`: `NAP` hoặc `CHI`, không phân biệt hoa thường), số tiền (`str` -> `int` nguyên dương) | `Đã ghi <mã>. Số dư: <tiền>` (chi đúng bằng số dư vẫn hợp lệ, số dư về 0đ) | Sai loại: `Lỗi: Loại phải là NAP hoặc CHI`; sai số tiền (0, âm, thập phân, rỗng, chữ): `Lỗi: Số tiền phải là số nguyên dương`; chi vượt số dư: `Lỗi: Số dư không đủ: còn <tiền>`. Lịch sử giữ nguyên khi lỗi. |
| 3. Nạp lịch sử dài (giả lập) | Không có | `Đã nạp lịch sử 20006 giao dịch.` (6 giao dịch mẫu + 20.000 giao dịch giả lập) | Không có bẫy nhập liệu; lịch sử sau khi nạp vượt ngưỡng 500 nên chức năng 1 sẽ dùng vòng lặp. |
| 4. Đo đệ quy và vòng lặp | Không có | Bảng `n \| đệ quy (ms) \| vòng lặp (ms)` cho `n = 200, 400, 800` và dòng `Đệ quy với 5000 giao dịch: gặp RecursionError` | Hàm `recursion_fails(5000)` bắt `RecursionError` và trả về `True`, không làm dừng chương trình. |
| 5. Thoát / Menu sai | Lựa chọn menu (`str`) | `Đã đăng xuất ví. Tạm biệt!` rồi kết thúc | Không thuộc `1`..`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
Khởi tạo txs = make_txs()
Lặp vô hạn:
    In menu chính (1-5)
    Đọc choice
    Nếu choice == "1":
        Gọi (current_balance, method) = balance(txs)
        In số dư, cách tính và số lượng giao dịch
        Nếu method == "đệ quy":
            Gọi largest_spend(txs) và in khoản chi lớn nhất (hoặc báo chưa có khoản chi)
    Ngược lại nếu choice == "2":
        Đọc loại giao dịch và số tiền
        Thử gọi add_tx(txs, kind_text, amount_text), tính lại balance và in xác nhận
        Nếu ValueError: in "Lỗi: " + thông báo
    Ngược lại nếu choice == "3":
        Gán txs = make_txs() + make_big_txs(20000)
        In số lượng giao dịch đã nạp
    Ngược lại nếu choice == "4":
        Gọi benchmark((200, 400, 800)) và in bảng thời gian
        Gọi recursion_fails(5000) và in kết quả
    Ngược lại nếu choice == "5":
        In lời tạm biệt và thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Call stack của `net_rec`

Hình call stack với 3 giao dịch (ví dụ `ZP001 NAP 500000`, `ZP002 CHI 45000`, `ZP003 CHI 120000`):

```text
Đỉnh stack (đang chạy)
+---------------------------------------------------+
| net_rec(txs, i=3)  -> i >= 3, trả về 0            |
+---------------------------------------------------+
| net_rec(txs, i=2)  -> chờ: -120000 + net_rec(...,3)|
+---------------------------------------------------+
| net_rec(txs, i=1)  -> chờ: -45000  + net_rec(...,2)|
+---------------------------------------------------+
| net_rec(txs, i=0)  -> chờ: +500000 + net_rec(...,1)|
+---------------------------------------------------+
Đáy stack (lời gọi ban đầu)
```

Khi thu về lần lượt: `0 -> -120000 -> -165000 -> 335000`.

- **Số khung cùng lúc với $n$ giao dịch, bộ nhớ phụ:** Khi đi tới trường hợp cơ sở `i == n`, có đồng thời $n + 1$ khung lời gọi của `net_rec` nằm trên call stack. Vì mỗi khung chiếm $O(1)$ bộ nhớ và hàm không cắt list, bộ nhớ phụ của `net_rec` là $O(n)$.
- **`sys.getrecursionlimit()` trên máy của bạn:** `1000`.
- **Vì sao 5.000 giao dịch gây `RecursionError`:** Để tính cho 5.000 giao dịch, `net_rec` cần đẩy 5.001 khung lên call stack, vượt xa giới hạn mặc định 1.000 khung của Python nên trình thông dịch ném ngoại lệ `RecursionError: maximum recursion depth exceeded`.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: **Python 3.14.2 (64-bit)**, **Windows 11**, CPU **12th Gen Intel Core i5-12450HX**.

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---:|---:|---:|
| 200 | 0.044 | 0.011 |
| 400 | 0.074 | 0.014 |
| 800 | 0.152 | 0.037 |

| Tiêu chí | Đệ quy (`net_rec`) | Vòng lặp (`net_loop`) |
|---|---|---|
| Thời gian | $O(n)$, chậm hơn khoảng 4 lần trong thực đo do chi phí tạo và hủy khung lời gọi hàm ở mỗi phần tử | $O(n)$, nhanh hơn rõ rệt nhờ chỉ cập nhật biến tích lũy trong một khung hàm duy nhất |
| Bộ nhớ phụ | $O(n)$ cho call stack (lưu $n + 1$ khung đồng thời) | $O(1)$, chỉ dùng một biến tổng `total` |
| An toàn với lịch sử dài | Không an toàn: vượt quá ~1.000 giao dịch (như 5.000 hay 20.000) sẽ gây `RecursionError` | An toàn: xử lý mượt 20.000 đến 100.000+ giao dịch trong vài mili giây, không bị giới hạn call stack |

**Vì sao không tăng giới hạn đệ quy:**

1. `sys.setrecursionlimit()` chỉ nâng ngưỡng kiểm tra của Python chứ không mở rộng kích thước stack thật của hệ điều hành (C stack). Nếu tăng quá cao, chương trình không còn báo `RecursionError` một cách an toàn mà sẽ gây tràn bộ nhớ stack ở mức C (Segmentation Fault / crash tiến trình đột ngột).
2. Độ dài lịch sử giao dịch thực tế tăng không giới hạn theo thời gian (vài chục nghìn đến hàng triệu giao dịch), nên không có mức giới hạn cố định nào đủ cho mọi tài khoản.
3. Mỗi khung đệ quy tốn nhiều bộ nhớ và thời gian hơn nhiều so với một bước lặp. Chuyển sang vòng lặp (`O(1)` bộ nhớ phụ) giải quyết triệt để cả hiệu năng lẫn độ ổn định.
