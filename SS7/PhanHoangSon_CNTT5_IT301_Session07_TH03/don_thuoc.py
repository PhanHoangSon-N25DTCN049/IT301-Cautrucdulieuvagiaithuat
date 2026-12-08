"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    cleaned_code = code.strip().upper()
    if len(cleaned_code) != 6 or not cleaned_code.startswith("PC") or not (cleaned_code[2:].isascii() and cleaned_code[2:].isdigit()):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")
    try:
        amount = int(str(amount_text).strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    new_order = [cleaned_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    cleaned_code = str(code).strip().upper()
    cancelled_count = 0
    for order in orders:
        if order[0] == cleaned_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {cleaned_code} đang chờ")
    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    # Hai chỉ số đọc/ghi: duyệt một lượt O(n), đổi chỗ khi gặp đơn MOI sau đơn HUY
    write_idx = 0
    assign_count = 0
    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            if read_idx != write_idx:
                orders[write_idx], orders[read_idx] = orders[read_idx], orders[write_idx]
                assign_count += 2
            write_idx += 1
    return (write_idx, assign_count)


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    kept_count, _ = compact(orders)
    removed_count = len(orders) - kept_count
    # Cắt phần đuôi một lần duy nhất sau khi đã dồn xong
    del orders[kept_count:]
    return removed_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    if not orders:
        return 0
    # Duyệt một lượt O(n): chỉ ghi lại đơn có mã khác với đơn vừa giữ ở cuối vùng hợp lệ
    write_idx = 1
    for read_idx in range(1, len(orders)):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            if read_idx != write_idx:
                orders[write_idx] = orders[read_idx]
            write_idx += 1
    removed_count = len(orders) - write_idx
    del orders[write_idx:]
    return removed_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left_idx = 0
    right_idx = len(orders) - 1
    while left_idx < right_idx:
        orders[left_idx], orders[right_idx] = orders[right_idx], orders[left_idx]
        left_idx += 1
        right_idx -= 1
