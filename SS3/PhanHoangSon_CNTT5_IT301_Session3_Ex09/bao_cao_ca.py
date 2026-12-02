"""Nghiep vu so don trong ca va bao cao cuoi ca cua The Coffee House Ho Con Rua."""

import timeit


DRINKS = ["Cà phê sữa đá", "Trà đào cam sả", "Bạc xỉu", "Trà sữa oolong", "Cold brew"]
SAMPLE_ORDERS = [
    ["TCH0001", "Bạc xỉu", 2], ["TCH0002", "Trà đào cam sả", 1], ["TCH0003", "Cà phê sữa đá", 3],
    ["TCH0004", "Bạc xỉu", 1], ["TCH0005", "Trà đào cam sả", 3], ["TCH0006", "Cold brew", 1],
]


def make_orders():
    """Có sẵn. Trả về bản sao sổ đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def make_big_orders(n):
    """Có sẵn. Sổ giả lập n đơn với 30 món khác nhau."""
    return [[f"TCH{k + 1:04d}", f"Món {(k * 7) % 30}", 1 + k % 4] for k in range(n)]


def report_slow(orders, top):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Trả về bộ (tổng số ly, số món khác nhau, món bán nhiều ly nhất
    (bằng nhau lấy món xuất hiện trước trong sổ; sổ rỗng là None), số ly của món đó, list mã của top đơn gần nhất, mới nhất trước)."""
    drinks = []
    for order in orders:
        if order[1] not in drinks:
            drinks = drinks + [order[1]]
    best, best_cups = None, 0
    for drink in drinks:
        cups = 0
        for order in orders:
            if order[1] == drink:
                cups += order[2]
        if cups > best_cups:
            best, best_cups = drink, cups
    total = 0
    for order in orders:
        total += order[2]
    recent = []
    for order in orders:
        recent.insert(0, order[0])
    while len(recent) > top:
        recent.pop()
    return total, len(drinks), best, best_cups, recent


def report_fast(orders, top):
    """Tong hop mot luot, dem mon bang list; O(n*d) thoi gian, O(d+top) bo nho."""
    drinks = []
    drink_totals = []
    total = 0

    for order in orders:
        total += order[2]
        drink_index = 0
        while drink_index < len(drinks) and drinks[drink_index] != order[1]:
            drink_index += 1
        if drink_index == len(drinks):
            drinks.append(order[1])
            drink_totals.append(order[2])
        else:
            drink_totals[drink_index] += order[2]

    best = None
    best_cups = 0
    for drink_index in range(len(drinks)):
        if drink_totals[drink_index] > best_cups:
            best = drinks[drink_index]
            best_cups = drink_totals[drink_index]

    if top <= 0:
        recent = []
    else:
        recent = [order[0] for order in reversed(orders[-top:])]
    return total, len(drinks), best, best_cups, recent


def next_code(orders):
    """Sinh ma don tiep theo dua tren so don hien co."""
    return f"TCH{len(orders) + 1:04d}"


def add_order(orders, drink_text, cups_text):
    """Them don hop le vao cuoi so; gia tri sai bao ValueError va giu nguyen so."""
    try:
        drink_number = int(str(drink_text).strip())
    except ValueError:
        raise ValueError("Món phải là số từ 1 đến 5") from None
    if not 1 <= drink_number <= len(DRINKS):
        raise ValueError("Món phải là số từ 1 đến 5")

    try:
        cups = int(str(cups_text).strip())
    except ValueError:
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20") from None
    if not 1 <= cups <= 20:
        raise ValueError("Số ly phải là số nguyên từ 1 đến 20")

    order = [next_code(orders), DRINKS[drink_number - 1], cups]
    orders.append(order)
    return order


def find_order(orders, code):
    """Tra ma don khong phan biet hoa thuong; O(n) thoi gian, O(1) bo nho phu."""
    wanted_code = str(code).strip().casefold()
    for order in orders:
        if order[0].casefold() == wanted_code:
            return order
    return None


def benchmark(sizes, number=1):
    """Do trung binh moi lan chay report_slow va report_fast, tra thoi gian mili giay."""
    rows = []
    for size in sizes:
        orders = make_big_orders(size)
        old_time = timeit.timeit(
            lambda: report_slow(orders, 3),
            number=number,
        ) / number * 1000
        new_time = timeit.timeit(
            lambda: report_fast(orders, 3),
            number=number,
        ) / number * 1000
        rows.append((size, old_time, new_time))
    return rows
