# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Phan Hoàng Sơn
- **Lớp:** CNTT5
- **Link repository:**
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 151 Stepping 2, Windows 11, Python 3.14.2

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`) | `enqueue` $O(1)$, `dequeue` $O(1)$ | Đảm bảo vào trước ra trước (FIFO) và thêm/lấy ở hai đầu đều đạt $O(1)$ thực sự | `list` Python vì `pop(0)` tốn $O(n)$ do phải dịch phần tử |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` $O(1)$ | Tách rõ hai mức ưu tiên và kiểm soát tối đa 3 xe ưu tiên liên tiếp trong $O(1)$ | Một hàng đợi duy nhất hoặc `list` sắp xếp lại vì tốn $O(n)$ hoặc $O(n \log n)$ |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt node tuần tự | `roi_hang` $O(n)$ | Cho phép xoá node ở bất kỳ vị trí nào (đầu, giữa, cuối) mà vẫn giữ nguyên thứ tự các xe còn lại | `deque` nếu muốn giữ cấu trúc tự cài theo yêu cầu ràng buộc C-02 |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`, `hoan_tac` (thao tác đặt) $O(1)$; `huy_lich` $O(n)$ | Hai ngăn xếp tự cài quản lý lịch sử LIFO chuẩn xác, dễ đảo ngược thao tác đặt/huỷ | Chỉ lưu bản sao toàn bộ `ds_lich` mỗi bước vì tốn $O(n)$ bộ nhớ cho mỗi thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$ | Tự động giữ tối đa 5 xe gần nhất, cũ nhất ở đầu, mới nhất ở cuối mà không cần cắt mảng | `list` với `pop(0)` khi quá 5 phần tử |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá `list` | `tien_sac` $O(b)$ với $b$ là số bậc giá | Giải quyết tự nhiên bài toán bậc thang nối tiếp nhau, đúng với mọi bảng giá | Vòng lặp `for`/`while` (bị cấm theo yêu cầu FR-08) |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | $O(1)$ | Chỉ tạo node mới và cập nhật con trỏ `tail` không qua vòng lặp. |
| `LinkedQueue.dequeue` | $O(1)$ | Chỉ lấy giá trị ở `head` và dịch `head` sang `head.next`. |
| `LinkedQueue.roi_hang` | $O(n)$ | Phải duyệt tuần tự từ `head` đến khi tìm thấy node có giá trị cần bỏ hoặc hết hàng. |
| `LichSac.huy_lich` | $O(n)$ | Tìm vị trí biển số trong `ds_lich` và `pop(vi_tri)` đều tốn tối đa $O(n)$. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Khi hoàn tác thao tác huỷ phải gọi `ds_lich.insert(vi_tri, bien_so)` làm dịch các phần tử phía sau. |
| `TramSac.xe_den` | $O(n)$ | Phải duyệt `hang_uu_tien` và `hang_thuong` để kiểm tra trùng biển số trước khi `enqueue`. |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra rỗng, so sánh `_lien_tiep`, gọi `dequeue()` và thêm vào `gan_day`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 400.3 | 2.2 | 0.7
40000 | 1603.9 | 4.5 | 1.3
80000 | 6424.7 | 9.7 | 2.6
```

Nhận xét: Khi `n` gấp đôi, thời gian của `list.pop(0)` tăng khoảng 4 lần (400.3 ms -> 1603.9 ms -> 6424.7 ms) vì độ phức tạp là $O(n^2)$ do mỗi lần `pop(0)` phải dịch toàn bộ phần tử còn lại. Trong khi đó, `LinkedQueue` và `deque` chỉ tăng khoảng 2 lần khi `n` gấp đôi vì mỗi lần lấy đầu đều đạt $O(1)$ nên tổng thời gian lấy hết là $O(n)$. Với VoltGo, cần dùng `LinkedQueue` (hoặc `deque`) cho hàng đợi thay vì `list.pop(0)` để tránh nghẽn hệ thống khi số lượng xe tăng cao.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | $O(n)$ | Duyệt một lượt qua `ds_phien` và cộng dồn `phien["kwh"]`, xử lý đúng kể cả danh sách rỗng. |
| `ai_bo_phien_xong` | Sai | $O(n^2)$ | Vừa duyệt `for phien in ds_phien` vừa gọi `ds_phien.remove(phien)` làm bỏ sót phần tử liền sau khi xoá và làm thay đổi trực tiếp `ds_phien` đầu vào. |
| `ai_dem_luot` | Đúng chức năng nhưng kém hiệu năng | $O(n^2)$ | Mỗi phần tử lại tạo list `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` mất $O(n)$ bên trong vòng lặp. |
