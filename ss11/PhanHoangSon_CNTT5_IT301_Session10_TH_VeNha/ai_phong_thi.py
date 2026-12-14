"""Bốn hàm tiện ích cho phòng thi do trợ lý AI viết (Phần C, AI-2).

Lời nhắn của AI: "Bốn hàm dùng chung lớp ExamRoom của phong_thi.py, test_ai_phong_thi.py đều xanh.
Hàm note dùng appendleft để dòng mới nhất luôn ở vị trí 0, đọc nhật ký cho tiện."
"""


def note(room, text):
    """Ghi một dòng text (ví dụ "SU_CO HV2001") vào nhật ký phòng thi."""
    room.log.append(text)


def peek_next(room):
    """Trả về mã thí sinh đứng đầu hàng chờ, không lấy ra. Hàng chờ rỗng: trả None."""
    if not room.waiting:
        return None
    return room.waiting[0]


def move_all_to_backup(room):
    """Phòng thi gặp sự cố: chuyển cả hàng chờ sang phòng dự bị.

    Trả về list mã theo thứ tự hàng chờ; hàng chờ của phòng trở thành rỗng.
    """
    moved = []
    while room.waiting:
        moved.append(room.waiting.popleft())
    return moved


def waiting_position(room, code):
    """Vị trí của code trong hàng chờ, đếm từ 1 ở đầu hàng. Không có: trả None."""
    position = 1
    for waiting_code in room.waiting:
        if waiting_code == code:
            return position
        position += 1
    return None
