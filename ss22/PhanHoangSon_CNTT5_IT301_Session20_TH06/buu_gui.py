"""Tra số hiệu bưu gửi EMS của Bưu điện Việt Nam (VNPost): list xếp sẵn + tìm kiếm nhị phân và set; đo thời gian, bộ nhớ."""
from bisect import bisect_left
import random
import sys
import timeit


def make_codes():
    """Có sẵn. Dữ liệu mẫu: các số hiệu đang lưu kho, đã xếp tăng dần."""
    return ["EE100200301VN", "EE100200315VN", "EE100200342VN", "EE100200388VN", "EE100200410VN",
            "EE100200457VN", "EE100200493VN", "EE100200520VN"]


def check_code(text):
    """Số hiệu dạng EE + 9 chữ số + VN (không phân biệt hoa thường); trả chuỗi viết hoa."""
    norm = text.strip().upper()
    if not (len(norm) == 13 and norm[:2] == "EE" and norm[2:11].isdigit() and norm[11:] == "VN"):
        raise ValueError("Số hiệu phải có dạng EE, 9 chữ số, VN")
    return norm


class Tracker:
    """Kho bưu gửi: codes là list luôn xếp tăng dần, code_set là set cùng nội dung (hai cấu trúc luôn khớp)."""

    def __init__(self, codes=()):
        self.codes = sorted(codes)
        self.code_set = set(self.codes)

    def has_list(self, code):
        """Có số hiệu trong list không: tìm vị trí bằng bisect rồi so một phần tử; không dùng in trên list."""
        pos = bisect_left(self.codes, code)
        return pos < len(self.codes) and self.codes[pos] == code

    def has_set(self, code):
        """Có số hiệu trong set không."""
        return code in self.code_set

    def add(self, text):
        """Nhận bưu gửi vào kho; trả (số hiệu, vị trí trong list)."""
        code = check_code(text)
        if code in self.code_set:
            raise ValueError(f"Số hiệu đã có: {code}")
        pos = bisect_left(self.codes, code)
        self.codes.insert(pos, code)
        self.code_set.add(code)
        return (code, pos)

    def deliver(self, text):
        """Phát xong: bỏ số hiệu khỏi cả list và set; trả số hiệu."""
        code = check_code(text)
        if code not in self.code_set:
            raise ValueError(f"Không có số hiệu: {code}")
        pos = bisect_left(self.codes, code)
        self.codes.pop(pos)
        self.code_set.remove(code)
        return code

    def batch(self, text):
        """Kiểm tra nhiều số hiệu (cách nhau bởi khoảng trắng hoặc dấu phẩy); trả (list có, list không có) theo thứ tự nhập."""
        tokens = text.replace(",", " ").split()
        if not tokens:
            raise ValueError("Chưa nhập số hiệu nào")
        checked = [check_code(tok) for tok in tokens]
        found = [c for c in checked if self.has_list(c)]
        missing = [c for c in checked if not self.has_list(c)]
        return (found, missing)


def benchmark(sizes=(100000, 200000, 400000), queries=20000):
    """Mỗi n một dòng (n, ms list nhị phân, ms set, KB list, KB set) cho cùng queries số hiệu ngẫu nhiên; hạt giống 20."""
    rng = random.Random(20)
    rows = []
    for n in sizes:
        tracker = Tracker(f"EE{i:09d}VN" for i in rng.sample(range(10 ** 9), n))
        qs = [f"EE{rng.randrange(10 ** 9):09d}VN" for _ in range(queries)]
        ms_list = round(timeit.timeit(lambda: [tracker.has_list(q) for q in qs], number=1) * 1000, 1)
        ms_set = round(timeit.timeit(lambda: [tracker.has_set(q) for q in qs], number=1) * 1000, 1)
        kb_list = round(sys.getsizeof(tracker.codes) / 1024)
        kb_set = round(sys.getsizeof(tracker.code_set) / 1024)
        rows.append((n, ms_list, ms_set, kb_list, kb_set))
    return rows
