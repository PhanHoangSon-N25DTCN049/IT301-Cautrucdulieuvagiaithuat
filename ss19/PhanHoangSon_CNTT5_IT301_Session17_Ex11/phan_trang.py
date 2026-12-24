"""Phân trang kết quả tìm chuyến của FUTA."""

KEYS = {"giá tăng": lambda t: t[2], "giờ sớm": lambda t: t[1], "nhiều ghế trống": lambda t: -t[3]}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def page_count(total, size):
    """Số trang cần để hiện total chuyến, mỗi trang size chuyến (total = 0 thì 0 trang)."""
    # Chia làm tròn lên bằng số nguyên: total = 0 -> (size - 1) // size = 0
    return (total + size - 1) // size


def get_page(trips, criterion, page, size):
    """List dòng "k. FT101 05:30 250 nghìn, 12 ghế" của trang page (đếm từ 1), hoặc list một dòng thông báo."""
    if not (1 <= size <= 50):
        return ["Kích thước trang phải từ 1 đến 50"]

    norm_criterion = normalize(criterion)
    if norm_criterion not in KEYS:
        return [f"Tiêu chí không hợp lệ: {norm_criterion}"]

    if not trips:
        return ["Không có chuyến"]

    total_pages = page_count(len(trips), size)
    if not (1 <= page <= total_pages):
        return [f"Trang {page} không tồn tại (có {total_pages} trang)"]

    sorted_trips = sorted(trips, key=KEYS[norm_criterion])
    # Chỉ số đầu trang (0-based) và cuối trang (exclusive)
    start = (page - 1) * size
    end = start + size
    return [
        f"{start + i + 1}. {code} {time_str} {price} nghìn, {seats} ghế"
        for i, (code, time_str, price, seats) in enumerate(sorted_trips[start:end])
    ]


if __name__ == "__main__":
    trips = [("FT105", "13:00", 290, 5), ("FT101", "05:30", 250, 12), ("FT108", "06:30", 290, 12),
             ("FT103", "09:15", 250, 0), ("FT102", "07:00", 310, 20), ("FT110", "10:00", 275, 12),
             ("FT112", "22:00", 250, 8)]
    for page in (1, 2, 3):
        print("Trang", page, "|", " | ".join(get_page(trips, "Giá tăng", page, 3)))
    print(" | ".join(get_page(trips, "nhiều ghế trống", 1, 4)))
    print(get_page(trips, "giá tăng", 4, 3), get_page(trips, "giá tăng", 1, 0))
    print(get_page([], "giờ sớm", 1, 5), get_page(trips, "rẻ nhất", 1, 5))
