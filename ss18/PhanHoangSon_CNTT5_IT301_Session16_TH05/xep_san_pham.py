"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    norm_code = code.strip().upper()
    if not (len(norm_code) == 6 and norm_code[:3] == "DMX" and norm_code[3:].isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for item in products:
        if item[0] == norm_code:
            raise ValueError(f"Mã đã có: {norm_code}")

    norm_name = name.strip()
    if not norm_name:
        raise ValueError("Tên sản phẩm không được để trống")

    try:
        price = int(price_text.strip())
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if not (10 <= price <= 100000):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([norm_code, norm_name, price])
    return norm_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = [item[:] for item in products]
    n = len(result)
    comparisons = 0

    def key_of(item):
        return (item[2], item[0])

    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if key_of(result[j]) < key_of(result[min_idx]):
                    min_idx = j
            if min_idx != i:
                result[i], result[min_idx] = result[min_idx], result[i]
    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                if key_of(result[j]) > key_of(result[j + 1]):
                    result[j], result[j + 1] = result[j + 1], result[j]
                    swapped = True
            if not swapped:
                break
    else:
        for i in range(1, n):
            key_item = result[i]
            key_val = key_of(key_item)
            j = i - 1
            while j >= 0:
                comparisons += 1
                if key_of(result[j]) > key_val:
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break
            result[j + 1] = key_item

    return (result, comparisons)


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    rows = []
    for n in sizes:
        data = [[f"DMX{i % 1000:03d}", f"SP{i}", rng.randint(10, 100000)] for i in range(n)]
        ms_values = []
        for alg in ALGORITHMS:
            ms = timeit.timeit(lambda a=alg: sort_products(data, a), number=1) * 1000
            ms_values.append(round(ms, 1))
        rows.append((n, ms_values[0], ms_values[1], ms_values[2]))
    return rows
