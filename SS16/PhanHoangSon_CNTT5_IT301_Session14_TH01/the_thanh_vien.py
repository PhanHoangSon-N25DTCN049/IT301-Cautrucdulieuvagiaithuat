"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    if len(phone) != 10 or not phone.isdigit() or not phone.startswith("0"):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members[phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = check_phone(normalize_phone(text))
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    try:
        amount = int(amount_text.strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    if amount < 1000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    earned = amount // 1000
    members[phone] += earned
    return (earned, members[phone])


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    try:
        pts = int(points_text.strip())
    except ValueError:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if pts <= 0:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if pts > members[phone]:
        raise ValueError(f"Không đủ điểm (hiện có {members[phone]})")
    members[phone] -= pts
    return members[phone]


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone = check_phone(normalize_phone(text))
    if phone not in members:
        raise ValueError(f"Không có thành viên {phone}")
    return members.pop(phone)
