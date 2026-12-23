"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    s = text.strip()
    ok = (
        len(s) == 10
        and s[4] == "-"
        and s[7] == "-"
        and s[:4].isdigit()
        and s[5:7].isdigit()
        and s[8:].isdigit()
    )
    if ok:
        year, month, day = int(s[:4]), int(s[5:7]), int(s[8:])
        if 2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31:
            return s
    raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    norm_code = code.strip().upper()
    if not norm_code:
        raise ValueError("Mã lô không được để trống")
    norm_drug = drug.strip()
    if not norm_drug:
        raise ValueError("Tên thuốc không được để trống")
    norm_date = check_date(date_text)
    for lot in lots:
        if lot[0] == norm_code:
            raise ValueError(f"Mã lô đã có: {norm_code}")
    lots.append([norm_code, norm_drug, norm_date])
    return norm_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = [lot[:] for lot in lots]
    for i in range(1, len(result)):
        key_lot = result[i]
        key_pair = (key_lot[2], key_lot[0])
        j = i - 1
        while j >= 0 and (result[j][2], result[j][0]) > key_pair:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key_lot
    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    best_idx = 0
    best_pair = (lots[0][2], lots[0][0])
    for i in range(1, len(lots)):
        pair = (lots[i][2], lots[i][0])
        if pair < best_pair:
            best_pair = pair
            best_idx = i
    return lots.pop(best_idx)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    return [lot for lot in sort_by_expiry(lots) if lot[2] < today]
