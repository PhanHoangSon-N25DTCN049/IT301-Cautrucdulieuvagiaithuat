"""Nghiep vu kiem tra ma voucher phat trung trong mot dot khuyen mai Lazada."""

import timeit


SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Co san. Tra ve ban sao lo voucher mau."""
    return [voucher[:] for voucher in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Co san. Tao lo gia lap n voucher, khoang 1% ma bi phat trung."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Them voucher hop le vao cuoi lo; du lieu sai bao ValueError va khong doi lo."""
    code = str(code_text).strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isascii() or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        value = int(str(value_text).strip())
    except ValueError:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)") from None
    if value not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tinh tong gia tri lo voucher (nghin dong)."""
    return sum(voucher[1] for voucher in vouchers)


def find_duplicates_v1(vouchers):
    """Dem tung ma bang list ket qua; O(n^2) thoi gian, O(d) bo nho phu."""
    counts = []
    for voucher in vouchers:
        code = voucher[0]
        for item in counts:
            if item[0] == code:
                item[1] += 1
                break
        else:
            counts.append([code, 1])

    return sorted(
        (code, count)
        for code, count in counts
        if count >= 2
    )


def find_duplicates_v2(vouchers):
    """Sap xep ban sao va gom nhom; O(n log n) thoi gian, O(n) bo nho phu."""
    codes = sorted(voucher[0] for voucher in vouchers)
    duplicates = []
    index = 0

    while index < len(codes):
        end = index + 1
        while end < len(codes) and codes[end] == codes[index]:
            end += 1
        if end - index >= 2:
            duplicates.append((codes[index], end - index))
        index = end

    return duplicates


def benchmark(sizes, number=1):
    """Do trung binh moi lan chay cua hai giai phap, tra ve thoi gian mili giay."""
    rows = []
    for size in sizes:
        vouchers = make_big_vouchers(size)
        solution_1 = timeit.timeit(
            lambda: find_duplicates_v1(vouchers),
            number=number,
        ) / number * 1000
        solution_2 = timeit.timeit(
            lambda: find_duplicates_v2(vouchers),
            number=number,
        ) / number * 1000
        rows.append((size, solution_1, solution_2))
    return rows
