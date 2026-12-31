"""Khung giờ đông chuyến của ứng dụng gọi xe Be: cửa sổ trượt k giờ, mỗi bước thêm một giờ và bỏ một giờ."""


def make_trips():
    """Có sẵn. Số chuyến xe mỗi giờ trong một ngày (phần tử đầu là giờ 0, phần tử cuối là giờ 23)."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260, 340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, hours):
    """Có sẵn. Số giờ của khung là số nguyên từ 1 đến hours; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= hours:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến %d" % hours)
    return int(t)


def window_sums(trips, k):
    """Tổng số chuyến của mọi khung k giờ liên tiếp (phần tử s là khung bắt đầu ở giờ s), tính bằng cửa sổ trượt. k không hợp lệ trả list rỗng."""
    if k <= 0 or k > len(trips):
        return []
    total = sum(trips[:k])
    sums = [total]
    for i in range(k, len(trips)):
        # Cộng giờ mới trips[i] và trừ giờ cũ trips[i - k]
        total = total + trips[i] - trips[i - k]
        sums.append(total)
    return sums


def busiest(trips, k):
    """Khung k giờ đông nhất: trả (giờ bắt đầu, tổng số chuyến); nhiều khung bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if not sums:
        return None
    best_start = 0
    best_total = sums[0]
    for s in range(1, len(sums)):
        # Dùng > (không dùng >=) để giữ khung giờ sớm nhất khi bằng nhau
        if sums[s] > best_total:
            best_start = s
            best_total = sums[s]
    return (best_start, best_total)


def quietest(trips, k):
    """Khung k giờ vắng nhất: trả (giờ bắt đầu, tổng số chuyến); bằng nhau thì chọn khung SỚM nhất. Không có khung nào trả None."""
    sums = window_sums(trips, k)
    if not sums:
        return None
    best_start = 0
    best_total = sums[0]
    for s in range(1, len(sums)):
        # Dùng < (không dùng <=) để giữ khung giờ sớm nhất khi bằng nhau
        if sums[s] < best_total:
            best_start = s
            best_total = sums[s]
    return (best_start, best_total)


def moving_average(trips, k):
    """Trung bình trượt k giờ: list số thực làm tròn 1 chữ số thập phân, mỗi phần tử ứng với một khung."""
    sums = window_sums(trips, k)
    return [round(total / k, 1) for total in sums]
