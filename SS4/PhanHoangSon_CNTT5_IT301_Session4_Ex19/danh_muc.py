"""Bao cao chi tieu theo cay danh muc cho vi MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


def normalize(name):
    """Có sẵn. Chuẩn hóa tên danh mục để so sánh: bỏ khoảng trắng thừa, đổi sang chữ thường."""
    return " ".join(name.split()).lower()


def category_total(category):
    """Cong cac giao dich va tong danh muc con; O(N) thoi gian, O(D) stack."""
    total = 0
    for item in category[1]:
        if isinstance(item, tuple):
            total += category_total(item)
        else:
            total += item
    return total


def report_lines(category, level=0):
    """Tao bao cao tien thu tu truoc-sau; O(N*D) xau nhat do tinh lai tong con."""
    name, items = category
    lines = [f"{'  ' * level}{name}: {money(category_total(category))}đ"]
    for item in items:
        if isinstance(item, tuple):
            lines.extend(report_lines(item, level + 1))
    return lines


def find_path(category, name):
    """Tim ten dau tien theo thu tu bao cao; O(N) thoi gian, O(D) bo nho va stack."""
    wanted_name = normalize(name)
    path = []

    def search(current):
        path.append(current[0])
        if normalize(current[0]) == wanted_name:
            return " > ".join(path)

        for item in current[1]:
            if isinstance(item, tuple):
                found = search(item)
                if found is not None:
                    return found

        path.pop()
        return None

    return search(category)


def category_report(category):
    """Noi cac dong bao cao bang ky tu xuong dong."""
    return "\n".join(report_lines(category))


if __name__ == "__main__":
    june = ("Tháng 6", [
        ("Ăn uống", [120000, ("Cà phê", [45000, 30000, -30000]), 85000]),
        ("Di chuyển", [("Xe ôm", [25000, 40000]), ("Xăng", [100000])]),
        ("Hóa đơn", [350000, 220000]),
        ("Giải trí", []),
    ])
    print(category_report(june))
    print(find_path(june, " xe  ÔM "))
    print(find_path(june, "Cà phê"))
    print(find_path(june, "Du lịch"))
