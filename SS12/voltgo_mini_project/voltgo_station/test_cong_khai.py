"""Bộ test công khai. Chạy trong thư mục voltgo_station: python -m pytest -q test_cong_khai.py
Đạt hết bộ này CHƯA CHẮC được đủ điểm: giảng viên chấm thêm bằng bộ kiểm tra ẩn với nhiều trường hợp biên hơn.
Không sửa file này.
"""
import os
import subprocess
import sys

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


# ---------- Phần 1 ----------
def test_queue_vao_truoc_ra_truoc():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.size() == 3
    assert [q.dequeue(), q.dequeue()] == ["A", "B"]
    assert q.size() == 1


def test_queue_roi_hang_xe_giua():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C"]


def test_stack_vao_sau_ra_truoc():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.peek() == 3
    assert [s.pop(), s.pop()] == [3, 2]
    assert s.size() == 1


def test_lich_dat_huy_hoan_tac():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.hoan_tac()
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]


# ---------- Phần 2 ----------
def test_tram_xep_hang_va_goi_xe():
    tram = TramSac()
    assert tram.xe_den("51k-111.11", "15") == ("uu_tien", "51K-111.11")
    assert tram.xe_den("30A-222.22", "80") == ("thuong", "30A-222.22")
    assert tram.goi_xe() == "51K-111.11"
    assert tram.goi_xe() == "30A-222.22"
    assert tram.goi_xe() is None


def test_tien_sac_vi_du():
    assert tien_sac(35) == 137500


def test_bo_phien_xong_vi_du():
    ds = [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
          {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"}]
    assert [p["bien_so"] for p in bo_phien_xong(ds)] == ["51K-222.22"]


KEYS = ["1", "51K-123.45", "15", "1", "30A-111.22", "80", "4", "2", "5", "51K-123.45", "7", "8",
        "9", "35", "11", "0"]


def test_chuong_trinh_menu():
    thu_muc = os.path.dirname(os.path.abspath(__file__))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "main.py"], input="\n".join(KEYS) + "\n", capture_output=True,
                       text=True, encoding="utf-8", timeout=20, cwd=thu_muc, env=env)
    assert "Traceback" not in r.stderr, r.stderr
    can_co = ["Đã xếp 51K-123.45 vào hàng ưu tiên.", "Đã xếp 30A-111.22 vào hàng thường.",
              "Ưu tiên (1): 51K-123.45", "Thường (1): 30A-111.22", "Mời xe 51K-123.45 vào trụ sạc.",
              "Đã đặt lịch cho 51K-123.45.", "Đã hoàn tác thao tác của 51K-123.45.", "Lịch sạc: trống",
              "Đã làm lại thao tác của 51K-123.45.", "Tiền sạc 35 kWh: 137.500đ",
              "Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.", "Tạm biệt!"]
    vi_tri = 0
    for dong in can_co:
        k = r.stdout.find(dong, vi_tri)
        assert k >= 0, f'không thấy "{dong}" (hoặc sai thứ tự)'
        vi_tri = k + len(dong)
