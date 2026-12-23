"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    s = text.strip()
    ok = len(s) == 5 and s[2] == ":" and s[:2].isdigit() and s[3:].isdigit()
    if ok:
        hour, minute = int(s[:2]), int(s[3:])
        if 8 <= hour <= 23 and 0 <= minute <= 59:
            return s
    raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    norm_code = code.strip().upper()
    for show in shows:
        if show[0] == norm_code:
            return show
    raise ValueError(f"Không có suất {norm_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    norm_code = code.strip().upper()
    if not norm_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {norm_code}")
    for show in shows:
        if show[0] == norm_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {norm_code}")

    norm_film = film.strip()
    if not norm_film:
        raise ValueError("Tên phim không được để trống")

    norm_time = check_time(time_text)
    try:
        seats = int(seats_text.strip())
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([norm_code, norm_film, norm_time, seats])
    return norm_code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = [show[:] for show in shows]
    n = len(result)
    if n <= 1:
        return (result, 0)

    def key_of(show):
        if mode == "gio":
            return (show[2], show[0])
        return (-show[3], show[0])

    passes = 0
    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            if key_of(result[j]) > key_of(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return (result, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    try:
        qty = int(qty_text.strip())
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
