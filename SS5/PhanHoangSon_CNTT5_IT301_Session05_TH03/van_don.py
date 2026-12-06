"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace().

    Ý tưởng: xét ký tự đầu tiên, bỏ nếu là dấu cách hoặc gạch ngang, ngược lại in hoa rồi ghép với kết quả đệ quy của phần còn lại.
    Độ phức tạp: thời gian O(n^2) do cắt chuỗi text[1:] mỗi tầng, bộ nhớ phụ O(n^2) (hoặc O(n) khung stack).
    """
    if text == "":
        return ""
    first_char = text[0]
    rest = clean(text[1:])
    if first_char in (" ", "-"):
        return rest
    return first_char.upper() + rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp.

    Ý tưởng: lấy chữ số cuối, nếu double là True thì gấp đôi (trừ 9 nếu > 9), rồi cộng với luhn_sum của phần đầu với cờ not double.
    Độ phức tạp: thời gian O(n^2) do cắt digits[:-1], bộ nhớ phụ O(n) khung stack.
    """
    if digits == "":
        return 0
    last_digit = int(digits[-1])
    value = last_digit * 2 if double else last_digit
    if value > 9:
        value -= 9
    return value + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn.

    Ý tưởng: khi thêm chữ số kiểm tra ở cuối (không gấp đôi), chữ số cuối của body ở vị trí thứ 2 nên cần gấp đôi (double=True).
    Độ phức tạp: thời gian O(1) vì body cố định 9 chữ số.
    """
    total = luhn_sum(body, True)
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch.

    Độ phức tạp: thời gian O(n^2) theo hàm clean(text).
    """
    cleaned = clean(text)
    if len(cleaned) != 12 or not cleaned.startswith("JT") or not (cleaned[2:].isascii() and cleaned[2:].isdigit()):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không.

    Độ phức tạp: thời gian O(1) vì phần số cố định 10 chữ số.
    """
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp.

    Ý tưởng: kiểm tra phần tử đầu tiên, nếu sai dạng hoặc sai Luhn thì giữ lại rồi ghép với kết quả đệ quy của codes[1:].
    Độ phức tạp: thời gian O(m^2) với m là số mã trong lô do cắt list codes[1:], bộ nhớ phụ O(m) khung stack.
    """
    if not codes:
        return []
    raw_code = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        normalized = normalize(raw_code)
    except ValueError:
        return [raw_code] + rest_invalid
    if not is_valid(normalized):
        return [raw_code] + rest_invalid
    return rest_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống".

    Độ phức tạp: thời gian O(k) với k là số đơn đã nhận (duyệt kiểm tra trùng mã), bộ nhớ phụ O(1).
    """
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    for parcel in parcels:
        if parcel[0] == code:
            raise ValueError(f"Mã {code} đã được nhận")
    recipient = name.strip()
    if not recipient:
        raise ValueError("Người nhận không được để trống")
    new_parcel = [code, recipient]
    parcels.append(new_parcel)
    return new_parcel
