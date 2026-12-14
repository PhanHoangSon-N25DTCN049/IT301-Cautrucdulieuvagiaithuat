"""Phòng thi thử trực tuyến của Rikkei Learn (bài thực hành về nhà, Session 10).

Kiểm tra: python -m pytest -q test_phong_thi.py · Chạy thử: python phong_thi.py
"""
from collections import deque


class ExamRoom:
    """Một phòng thi: hàng chờ vào phòng, danh sách đang thi, nhật ký giới hạn số dòng."""

    def __init__(self, capacity, log_size=5):
        self.capacity = capacity                # số chỗ trong phòng
        self.waiting = deque()                  # hàng chờ: đầu hàng ở bên trái
        self.in_room = []                       # mã đang thi, theo thứ tự vào phòng
        self.log = deque(maxlen=log_size)       # nhật ký: dòng cũ ở trái, dòng mới ở phải


def arrive(room, code):
    """Thí sinh code đến: vào cuối hàng chờ, ghi nhật ký "DEN <code>". O(1)."""
    room.waiting.append(code)
    room.log.append(f"DEN {code}")


def rejoin(room, code):
    """Thí sinh code đang thi bị rớt mạng: rời phòng, vào ĐẦU hàng chờ, ghi "LAI <code>", trả True.

    code không có trong phòng thì không làm gì, trả False.
    """
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.waiting.appendleft(code)
    room.log.append(f"LAI {code}")
    return True


def admit(room):
    """Đưa thí sinh từ đầu hàng chờ vào phòng cho tới khi phòng đủ capacity người hoặc hàng chờ hết.

    Mỗi người vào ghi "VAO <code>". Trả về list mã vừa vào, theo thứ tự vào.
    """
    admitted = []
    while len(room.in_room) < room.capacity and room.waiting:
        code = room.waiting.popleft()
        room.in_room.append(code)
        room.log.append(f"VAO {code}")
        admitted.append(code)
    return admitted


def finish(room, code):
    """Thí sinh code nộp bài: rời phòng, ghi "NOP <code>", trả True. Không có trong phòng: trả False."""
    if code not in room.in_room:
        return False
    room.in_room.remove(code)
    room.log.append(f"NOP {code}")
    return True


def recent_log(room, k):
    """Trả về list tối đa k dòng nhật ký mới nhất, dòng mới nhất đứng trước. Không làm đổi nhật ký."""
    if k <= 0:
        return []
    return list(reversed(room.log))[:k]


# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thí sinh trong hàng chờ.
ANSWERS = {
    "appendleft_deque": "O(1)",             # đưa một thí sinh vào đầu hàng chờ bằng room.waiting.appendleft(code)
    "insert_dau_list": "O(n)",              # nếu hàng chờ là list Python: đưa vào đầu bằng insert(0, code)
    "lay_het_bang_pop0": "O(n^2)",            # nếu hàng chờ là list Python: lấy hết n thí sinh bằng pop(0)
}


if __name__ == "__main__":
    room = ExamRoom(capacity=2, log_size=4)
    for code in ["HV2001", "HV2002", "HV2003"]:
        arrive(room, code)
    print("vào phòng:", admit(room), "| chờ:", list(room.waiting))
    print("HV2002 rớt mạng:", rejoin(room, "HV2002"), "| chờ:", list(room.waiting), "| đang thi:", room.in_room)
    print("vào phòng:", admit(room), "| nộp HV2001:", finish(room, "HV2001"), "| nộp HV9999:", finish(room, "HV9999"))
    print("HV2003 rớt mạng:", rejoin(room, "HV2003"), "| vào phòng:", admit(room), "| đang thi:", room.in_room)
    print("nhật ký mới nhất:", recent_log(room, 2))
    print("cả nhật ký:", recent_log(room, 10))
