"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    """Tìm tuần tự; O(n) thời gian xấu nhất, O(1) bộ nhớ phụ."""
    for checked, order in enumerate(orders, start=1):
        if order["code"] == code:
            return checked, checked
    return None, len(orders)


def count_status(orders, status):
    """Đếm bằng một lượt duyệt; O(n) thời gian, O(1) bộ nhớ phụ."""
    wanted_status = status.casefold()
    count = 0
    for order in orders:
        if order["status"].casefold() == wanted_status:
            count += 1
    return count


def orders_of(orders, buyer):
    """Lọc theo thứ tự đầu vào; O(n) thời gian, O(k) cho k mã trả về."""
    wanted_buyer = buyer.casefold()
    return [
        order["code"]
        for order in orders
        if order["buyer"].casefold() == wanted_buyer
    ]


def duplicate_codes(orders):
    """Sắp xếp bản sao rồi gom nhóm; O(n log n) thời gian, O(n) bộ nhớ phụ."""
    sorted_codes = sorted(order["code"] for order in orders)
    duplicates = []
    index = 0

    while index < len(sorted_codes):
        end = index + 1
        while end < len(sorted_codes) and sorted_codes[end] == sorted_codes[index]:
            end += 1
        if end - index >= 2:
            duplicates.append(sorted_codes[index])
        index = end

    return duplicates


def handle(orders, line):
    """Phân tích lệnh rồi gọi hàm tra cứu tương ứng; không sửa orders."""
    parts = line.split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()
    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        position, checked = find_order(orders, code)
        if position is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status = orders[position - 1]["status"]
        return f"Đơn {code}: {status} (vị trí {position}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status = " ".join(parts[1:]).casefold()
        count = count_status(orders, status)
        return f'Có {count} đơn "{status}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].casefold()
        codes = orders_of(orders, buyer)
        if not codes:
            return f"Khách {buyer} chưa có đơn."
        return f"Khách {buyer} có {len(codes)} đơn: {', '.join(codes)}."

    if command == "TRUNG":
        codes = duplicate_codes(orders)
        if not codes:
            return "Không có mã đơn trùng."
        return f"Có {len(codes)} mã đơn trùng: {', '.join(codes)}."

    return f"Lệnh không hợp lệ: {command}"


if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
