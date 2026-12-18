"""Đối soát cuối ngày giữa nhật ký chuyến đi và nhật ký thanh toán của Xanh SM."""


def normalize(code):
    """Có sẵn. Mã chuyến chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def reconcile(trips, payments):
    """Trả dict ba danh sách: "chua_thanh_toan", "khong_co_chuyen", "thanh_toan_trung"."""
    # Tập hợp tra cứu O(1) các mã chuyến và danh sách giữ thứ tự xuất hiện đầu tiên
    trip_set = set()
    trip_order = []
    for raw_code in trips:
        code = normalize(raw_code)
        if code not in trip_set:
            trip_set.add(code)
            trip_order.append(code)

    # Dict đếm số lần thanh toán theo thứ tự xuất hiện lần đầu trong payments, tra cứu O(1)
    payment_counts = {}
    for raw_code, _ in payments:
        code = normalize(raw_code)
        payment_counts[code] = payment_counts.get(code, 0) + 1

    chua_thanh_toan = [code for code in trip_order if code not in payment_counts]
    khong_co_chuyen = [code for code in payment_counts if code not in trip_set]
    thanh_toan_trung = [code for code, count in payment_counts.items() if count >= 2]

    return {
        "chua_thanh_toan": chua_thanh_toan,
        "khong_co_chuyen": khong_co_chuyen,
        "thanh_toan_trung": thanh_toan_trung,
    }


def report(result):
    """Các dòng báo cáo đối soát (list chuỗi)."""
    sections = [
        ("Chưa thanh toán", result["chua_thanh_toan"]),
        ("Thanh toán không có chuyến", result["khong_co_chuyen"]),
        ("Thanh toán trùng", result["thanh_toan_trung"]),
    ]
    lines = []
    for title, items in sections:
        body = ", ".join(items) if items else "không có"
        lines.append(f"{title} ({len(items)}): {body}")
    return lines


if __name__ == "__main__":
    trips = ["CX0001", "CX0002", "cx0003 ", "CX0004", "CX0002", "CX0005"]
    payments = [("CX0001", 125000), ("CX0003", 48000), ("CX0009", 61000), ("cx0001", 125000),
                ("CX0005", 230000), ("CX0001", 125000), ("CX0009", 61000)]
    for line in report(reconcile(trips, payments)):
        print(line)
    big_trips = ["CX%06d" % i for i in range(200000)]
    big_payments = [("CX%06d" % i, 50000) for i in range(1000, 201000)]
    big = reconcile(big_trips, big_payments)
    print("Ngày lớn:", len(big["chua_thanh_toan"]), len(big["khong_co_chuyen"]), len(big["thanh_toan_trung"]))
