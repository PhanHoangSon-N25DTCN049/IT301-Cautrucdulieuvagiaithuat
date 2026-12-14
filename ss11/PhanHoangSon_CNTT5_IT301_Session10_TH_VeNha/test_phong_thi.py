"""Test có sẵn cho Phần A, B. Chạy: python -m pytest -q test_phong_thi.py"""
import hashlib

from phong_thi import ANSWERS, ExamRoom, admit, arrive, finish, recent_log, rejoin


def norm(text):
    return text.replace(" ", "").replace("^2", "²").lower()


# Mã băm của đáp án đúng: không đọc ra được đáp án, chỉ so được câu trả lời của em.
EXPECTED = {
    "appendleft_deque": "24cd204ba9fa",
    "insert_dau_list": "973c72150ea3",
    "lay_het_bang_pop0": "325abd7a110b",
}


def room_with(codes, capacity=2, log_size=5):
    room = ExamRoom(capacity, log_size)
    for code in codes:
        arrive(room, code)
    return room


def test_arrive_order_and_log():
    room = room_with(["HV2001", "HV2002"])
    assert list(room.waiting) == ["HV2001", "HV2002"]
    assert list(room.log) == ["DEN HV2001", "DEN HV2002"]


def test_admit_up_to_capacity():
    room = room_with(["HV2001", "HV2002", "HV2003"])
    assert admit(room) == ["HV2001", "HV2002"]
    assert room.in_room == ["HV2001", "HV2002"]
    assert list(room.waiting) == ["HV2003"]


def test_rejoin_goes_to_front():
    room = room_with(["HV2001", "HV2002", "HV2003"])
    admit(room)
    assert rejoin(room, "HV2002") is True
    assert room.in_room == ["HV2001"]
    assert list(room.waiting) == ["HV2002", "HV2003"]
    assert admit(room) == ["HV2002"]


def test_finish_and_missing():
    room = room_with(["HV2001"])
    admit(room)
    assert finish(room, "HV2001") is True
    assert room.in_room == []
    assert finish(room, "HV9999") is False


def test_recent_log_newest_first():
    room = room_with(["HV2001", "HV2002"])
    admit(room)
    assert recent_log(room, 2) == ["VAO HV2002", "VAO HV2001"]


def test_log_keeps_last_lines():
    room = room_with(["HV2001", "HV2002", "HV2003"], capacity=2, log_size=4)
    admit(room)
    assert list(room.log) == ["DEN HV2002", "DEN HV2003", "VAO HV2001", "VAO HV2002"]


def test_example_day():
    room = room_with(["HV2001", "HV2002", "HV2003"], capacity=2, log_size=4)
    admit(room)
    rejoin(room, "HV2002")
    admit(room)
    finish(room, "HV2001")
    assert rejoin(room, "HV2003") is False
    assert admit(room) == ["HV2003"]
    assert room.in_room == ["HV2002", "HV2003"]
    assert recent_log(room, 10) == ["VAO HV2003", "NOP HV2001", "VAO HV2002", "LAI HV2002"]


def test_answers():
    for key, digest in EXPECTED.items():
        got = hashlib.sha256((key + ":" + norm(ANSWERS[key])).encode()).hexdigest()[:12]
        assert got == digest, f"ANSWERS[{key!r}] chưa đúng"
