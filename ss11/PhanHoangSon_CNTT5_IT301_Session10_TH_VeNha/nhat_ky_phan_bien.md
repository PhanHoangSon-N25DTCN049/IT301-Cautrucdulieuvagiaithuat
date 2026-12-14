# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Phan Hoàng Sơn  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi vượt quá `log_size` (3 dòng với `log_size=2`) và kiểm tra thứ tự cũ -> mới | `test_em_note_order_and_maxlen` | Sai thứ tự và đẩy nhầm dòng mới ra khi đầy (`['SU_CO 3', 'SU_CO 2']` / mất dòng mới) | **sửa** | Dòng `room.log.appendleft(text)` -> đổi thành `room.log.append(text)` | Đạt (`['SU_CO 2', 'SU_CO 3']`) |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_empty` | Phát sinh `IndexError: deque index out of range` | **sửa** | Thiếu kiểm tra rỗng trước `room.waiting[0]` -> thêm `if not room.waiting: return None` | Đạt (trả về `None`) |
| `move_all_to_backup` | Hàng chờ lớn `n = 25.000, 50.000, 100.000` và hàng rỗng | Đo thời gian + `test_em_move_all_to_backup_empty_and_order` | Đúng kết quả nhưng chậm $O(n^2)$: 100.000 phần tử mất `10209.42 ms` | **loại bỏ** | Bỏ `list(room.waiting)` + `queue.pop(0)`, viết lại vòng lặp `while room.waiting: moved.append(room.waiting.popleft())` đạt $O(n)$ | Đạt (`5.18 ms` với 100.000 phần tử) |
| `waiting_position` | Hàng rỗng và có mã trùng lặp | `test_em_waiting_position_empty_and_duplicate` | Trả về `None` khi rỗng, trả về `1` với phần tử đầu tiên khi trùng | **giữ** | Không có lỗi | Đạt |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 668.13 | - | 1.07 | - |
| 50 000 | 2537.13 | 3.80x | 3.39 | 3.17x |
| 100 000 | 10209.42 | 4.02x | 5.18 | 1.53x |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: 8 passed in 0.03s.

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Các test của AI chỉ kiểm tra trường hợp bình thường với dữ liệu nhỏ (chỉ kiểm tra `in` thay vì thứ tự nhật ký khi đầy, không thử hàng chờ rỗng cho `peek_next`, và không đo hiệu năng $O(n^2)$ với dữ liệu lớn cho `move_all_to_backup`). Do đó các lỗi về biên dữ liệu, quy ước cấu trúc và độ phức tạp thuật toán đều bị bỏ sót.
