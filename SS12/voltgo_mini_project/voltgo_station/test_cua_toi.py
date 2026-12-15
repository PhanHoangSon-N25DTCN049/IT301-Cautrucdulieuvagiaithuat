"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (FR-04).

Chạy trong thư mục voltgo_station: python -m pytest -q test_cua_toi.py
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def _assert_raises(exc_type, message, func):
    try:
        func()
    except exc_type as err:
        assert str(err) == message
        return
    raise AssertionError(f"Mong đợi {exc_type.__name__}({message!r})")


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    _assert_raises(IndexError, "hàng đợi rỗng", q.dequeue)
    _assert_raises(IndexError, "hàng đợi rỗng", q.peek)

    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("B")
    q.enqueue("C")
    assert q.to_list() == ["B", "C"]
    assert q.size() == 2


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    # Một phần tử
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("X")
    assert q.to_list() == ["X"]

    # Đầu, cuối, giữa, trùng lặp, không tồn tại
    q2 = LinkedQueue()
    for item in ["A", "B", "C", "B", "D"]:
        q2.enqueue(item)
    assert q2.roi_hang("Z") is False
    assert q2.size() == 5

    assert q2.roi_hang("A") is True   # đầu
    assert q2.roi_hang("D") is True   # cuối
    assert q2.roi_hang("B") is True   # chỉ bỏ phần tử B đầu tiên
    assert q2.to_list() == ["C", "B"]
    assert q2.size() == 2

    # Thêm sau khi đã bỏ tail
    q2.enqueue("E")
    assert q2.to_list() == ["C", "B", "E"]
    assert q2.tail.value == "E"


def test_stack_rong_peek_clear_va_them_lai():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    _assert_raises(IndexError, "ngăn xếp rỗng", s.pop)
    _assert_raises(IndexError, "ngăn xếp rỗng", s.peek)

    s.push(10)
    s.push(20)
    assert s.peek() == 20
    assert s.size() == 2
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty() is True

    s.push(30)
    s.push(40)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    _assert_raises(IndexError, "ngăn xếp rỗng", s.pop)

    s.push(50)
    assert s.peek() == 50 and s.size() == 1


def test_lich_sac_rong_va_trung_bien_so():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    _assert_raises(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại không làm mất _lam_lai
    assert lich.huy_lich("51K-999.99") is False
    _assert_raises(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.lam_lai() == "51K-222.22"

    # Thao tác mới thành công xóa sạch _lam_lai
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]


def test_lich_sac_huy_nhieu_vi_tri_va_hoan_tac_lam_lai():
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33"]:
        lich.dat_lich(bs)

    # Huỷ giữa, huỷ cuối, huỷ đầu
    assert lich.huy_lich("51K-222.22") is True
    assert lich.huy_lich("51K-333.33") is True
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == []

    # Hoàn tác theo đúng thứ tự ngược lại
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại lại
    assert lich.lam_lai() == "51K-222.22"
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11"]
