"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [("07:45", "LC1002"), ("09:30", "LC1004"), ("10:00", "LC1005"), ("13:20", "LC1007")]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    norm = code.strip().upper()
    if not (len(norm) == 6 and norm[:2] == "LC" and norm[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")
    return norm


def add_order(store, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.

    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    norm_code = check_code(code)
    norm_time = check_time(time_text)

    for _, existing_code in store:
        if existing_code == norm_code:
            raise ValueError(f"Mã đơn đã có: {norm_code}")
    for _, existing_code in other:
        if existing_code == norm_code:
            raise ValueError(f"Mã đơn đã có: {norm_code}")

    if store and norm_time < store[-1][0]:
        raise ValueError(f"Giờ giao không được sớm hơn đơn cuối của kho ({store[-1][0]})")

    store.append((norm_time, norm_code))
    return norm_code


def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    result = []
    i = 0
    j = 0
    comparisons = 0
    len_a = len(store_a)
    len_b = len(store_b)

    while i < len_a and j < len_b:
        comparisons += 1
        if store_a[i][0] <= store_b[j][0]:
            result.append(store_a[i])
            i += 1
        else:
            result.append(store_b[j])
            j += 1

    result.extend(store_a[i:])
    result.extend(store_b[j:])
    return (result, comparisons)


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    total = len(store_a) + len(store_b)
    try:
        k = int(k_text.strip())
    except ValueError:
        raise ValueError(f"Số đơn phải từ 1 đến {total}")
    if not (1 <= k <= total):
        raise ValueError(f"Số đơn phải từ 1 đến {total}")
    merged, _ = merge_orders(store_a, store_b)
    return merged[:k]
