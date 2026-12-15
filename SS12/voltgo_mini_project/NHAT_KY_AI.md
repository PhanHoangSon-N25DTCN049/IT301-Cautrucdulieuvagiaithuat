# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity | (Phiên làm việc cục bộ) | Phần 2 (FR-05 đến FR-11): `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | giữ | `[{"kwh": 10}, {"kwh": 20}]` -> `30`; `[]` -> `0` | Cộng dồn chính xác, chạy $O(n)$, không làm thay đổi dữ liệu đầu vào. |
| `ai_bo_phien_xong` | loại bỏ | `[{"bien_so": "51K-111.11", "trang_thai": "xong"}, {"bien_so": "51K-222.22", "trang_thai": "xong"}]` -> còn sót `51K-222.22` và làm hỏng list gốc | Sửa trực tiếp `ds_phien` khi đang duyệt khiến bộ lặp nhảy cóc phần tử kế tiếp và vi phạm yêu cầu không sửa đầu vào; đã viết lại `bo_phien_xong` tạo list mới trong $O(n)$. |
| `ai_dem_luot` | sửa | `["51K-111.11", "30A-222.22", "51K-111.11"]` -> `[("51K-111.11", 2), ("30A-222.22", 1)]` | Kết quả đúng thứ tự xuất hiện đầu tiên nhưng `count()` trong vòng lặp tốn $O(n^2)$; nếu dùng cho dữ liệu lớn cần tối ưu lại. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Khi kiểm tra các trường hợp biên cho chức năng 3 và chức năng 6 trong `main.py` (giao diện menu), cần lưu ý chuỗi biển số người dùng nhập có thể viết thường hoặc có khoảng trắng dư ở hai đầu (ví dụ `" 51k-123.45 "`). Nếu truyền thẳng vào `roi_hang` hoặc `huy_lich` mà không chuẩn hoá trước khi in thông báo `"Xe <biển số> đã rời hàng chờ."` / `"Đã huỷ lịch của <biển số>."`, màn hình sẽ in ra chuỗi chưa chuẩn hoá. Cách kiểm chứng: chạy thử với đầu vào `" 51k-123.45 "` ở chức năng 3 và 6, gọi `chuan_hoa_bien_so(...)` trước khi in thông báo để đảm bảo luôn hiển thị đúng dạng `"51K-123.45"`.
