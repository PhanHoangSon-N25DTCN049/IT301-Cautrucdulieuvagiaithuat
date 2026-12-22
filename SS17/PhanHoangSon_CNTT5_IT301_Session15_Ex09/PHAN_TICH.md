# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | `code` (`str`), `rating` (`int` hoặc `float` trong `[0, 5]`) | `"Đã thêm <MÃ>: <điểm> sao"` | Bẫy 1 (mã sai): `"Mã không hợp lệ: <MÃ>"`; Bẫy 3 (điểm < 0 hoặc > 5): `"Điểm không hợp lệ: <điểm>"`; mã trùng (kể cả khác kiểu chữ/khoảng trắng): `"Shop đã có: <MÃ>"` |
| `update` | `code` (`str`), `rating` (`int` hoặc `float` trong `[0, 5]`) | `"Đã cập nhật <MÃ>: <điểm cũ> -> <điểm mới> sao"` | Bẫy 3 (điểm ngoài `[0, 5]`): `"Điểm không hợp lệ: <điểm>"` (kiểm tra điểm trước); không có shop: `"Không có shop <MÃ>"`; Bẫy 4 (đổi hạng): chỉ xuất hiện 1 lần ở vị trí mới |
| `top` | `k` (`int`) | `list[str]` tối đa `k` dòng dạng `"1. SL102 4.9 sao"` | `k <= 0` hoặc bảng rỗng -> `[]`; `k > n` -> trả toàn bộ `n` shop |
| `rank_of` | `code` (`str`) | `"<MÃ> đứng thứ <hạng>/<n>"` | Mã viết thường/có khoảng trắng -> chuẩn hóa trước khi tra; không có shop -> `"Không có shop <MÃ>"` |

## 2. Thiết kế dữ liệu và hàm so sánh

- **Cấu trúc lưu trữ**:
  - `self._board` (`list[tuple[str, float]]`): lưu danh sách các cặp `(mã_shop, điểm)` luôn ở trạng thái đã sắp xếp đúng thứ tự xếp hạng.
  - `self._ratings` (`dict[str, float]`): ánh xạ `mã_shop -> điểm` để kiểm tra `"shop đã có chưa"` và lấy điểm cũ trong $O(1)$ trung bình.
- **Hàm so sánh `a` đứng trước `b`**:
  - Bằng lời: Cặp `a` đứng trước cặp `b` nếu điểm của `a` **lớn hơn** điểm của `b`, hoặc nếu điểm hai shop **bằng nhau** thì mã của `a` **nhỏ hơn** mã của `b` (so sánh chuỗi theo thứ tự từ điển).
  - Mã giả:
    ```text
    HAM comes_before(a, b):
        TRA VE (a.rating > b.rating) HOAC (a.rating == b.rating VA a.code < b.code)
    ```

## 3. Giải thuật update từng bước và lưu đồ

- **Các bước của `update(code, rating)`**:
  - **B1**: Kiểm tra `rating` có phải số thực/nguyên trong `[0, 5]` không. Nếu sai, trả về `"Điểm không hợp lệ: <rating>"`.
  - **B2**: Chuẩn hóa `norm_code = normalize(code)`. Kiểm tra `norm_code` có trong `_ratings` không. Nếu không, trả về `"Không có shop <norm_code>"`.
  - **B3**: Lưu `old_rating = _ratings[norm_code]`. Tìm và xóa cặp của `norm_code` khỏi `_board`.
  - **B4**: Cập nhật `_ratings[norm_code] = rating`.
  - **B5**: Chèn `(norm_code, rating)` vào đúng vị trí trong `_board` bằng một lượt dịch chuyển (Insertion sort: thêm vào cuối rồi dịch các phần tử đứng trước sang phải chừng nào cặp mới đứng trước phần tử kề trái).
  - **B6**: Trả về `"Đã cập nhật <norm_code>: <old_rating> -> <rating> sao"`.
- **Vì sao phải bỏ shop khỏi bảng trước khi chèn lại**: Vì điểm của shop tăng hoặc giảm làm vị trí mới có thể ở phía trước hoặc phía sau vị trí cũ; nếu không xóa bản ghi cũ trước khi chèn lại, cùng một shop sẽ xuất hiện **hai lần** trên bảng (sai số lượng và sai thứ hạng các shop khác).
- **Lưu đồ**:
  ```mermaid
  flowchart TD
      A["Bắt đầu update(code, rating)"] --> B{"rating hợp lệ trong 0..5?"}
      B -- "Không" --> C["Trả về: Điểm không hợp lệ"]
      B -- "Có" --> D["Chuẩn hóa mã -> norm_code"]
      D --> E{"norm_code có trong _ratings?"}
      E -- "Không" --> F["Trả về: Không có shop"]
      E -- "Có" --> G["Lấy old_rating, xóa cặp cũ khỏi _board"]
      G --> H["Cập nhật _ratings và chèn cặp mới vào đúng vị trí trong _board"]
      H --> I["Trả về: Đã cập nhật ..."]
  ```

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| `add("SL101", 4.6)` | `Đã thêm SL101: 4.6 sao` | `[("SL101", 4.6)]` |
| `add("SL102", 4.9)` | `Đã thêm SL102: 4.9 sao` | `[("SL102", 4.9), ("SL101", 4.6)]` |
| `add(" sl103 ", 4.6)` | `Đã thêm SL103: 4.6 sao` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| `add("SL1A4", 4.0)` | `Mã không hợp lệ: SL1A4` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| `add("SL104", 5.3)` | `Điểm không hợp lệ: 5.3` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| `add("SL101", 3.0)` | `Shop đã có: SL101` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6)]` |
| `add("SL105", 3.8)` | `Đã thêm SL105: 3.8 sao` | `[("SL102", 4.9), ("SL101", 4.6), ("SL103", 4.6), ("SL105", 3.8)]` |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `add(" sl101 ", 4.6)` sau đó `add("SL101", 3.0)` (Bẫy 1) | `"Đã thêm SL101: 4.6 sao"`, rồi `"Shop đã có: SL101"` | Khớp hoàn toàn |
| `add("SL109", 4.6)`, `add("SL101", 4.6)`, `add("SL105", 4.6)` (Bẫy 2) | `top(3)` ra `SL101`, `SL105`, `SL109` | Khớp hoàn toàn |
| `add("SL104", 5.3)`, `add("SL105", -1)`, `update("SL101", 7)` (Bẫy 3) | Từ chối với `"Điểm không hợp lệ: ..."`, bảng không đổi | Khớp hoàn toàn |
| `update("SL103", 5.0)` từ cuối lên đầu, `update("SL102", 1.0)` xuống cuối (Bẫy 4) | Hạng thay đổi đúng, không trùng shop, tổng số shop vẫn là 3 | Khớp hoàn toàn |
| `top(0)`, `top(-3)`, `rank_of("SL777")` | `[]`, `[]`, `"Không có shop SL777"` | Khớp hoàn toàn |
| 1.000 shop và 2.000 lần `update` (Bẫy 5) | Hoàn thành < 3 giây, `top(5)` khớp kết quả sắp xếp chuẩn | Đạt (~0.24 giây cho cả 6 test) |

## 6. Độ phức tạp

Gọi $n$ là số shop hiện có trong bảng.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `add` | $O(n)$ (kiểm tra trùng qua `_ratings` mất $O(1)$, chèn vào đúng vị trí trong `_board` dịch tối đa $n$ phần tử) | $O(1)$ |
| `update` | $O(n)$ (tìm và xóa phần tử cũ trong `_board` mất $O(n)$, chèn lại vào vị trí mới mất $O(n)$) | $O(1)$ |
| `top(k)` | $O(\min(k, n))$ (lấy và định dạng tối đa $k$ phần tử đầu bảng) | $O(\min(k, n))$ |
| `rank_of` | $O(n)$ (kiểm tra tồn tại $O(1)$ trong `_ratings`, duyệt `_board` tìm vị trí hạng mất $O(n)$) | $O(1)$ |

- **So với cách xếp lại cả bảng bằng Insertion sort sau mỗi lần cập nhật**:
  - Cách xếp lại cả bảng từ đầu tốn $O(n^2)$ nếu bảng bị xáo trộn hoặc kiểm tra lại toàn bộ $n$ phần tử.
  - Cách giữ bảng luôn đã xếp và chỉ rút ra/chèn lại 1 phần tử chỉ tốn đúng **1 lượt** $O(n)$, nhanh hơn đáng kể khi $n$ lớn (1.000 shop và 2.000 lần cập nhật chạy xong trong khoảng 0,2 giây).
