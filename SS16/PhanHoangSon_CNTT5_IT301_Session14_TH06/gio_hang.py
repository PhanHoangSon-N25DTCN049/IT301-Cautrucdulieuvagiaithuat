"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    raw = text.strip()
    parts = raw.split()
    if len(parts) != 2:
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")

    sku = parts[0].upper()
    qty_part = parts[1]
    if not (4 <= len(sku) <= 10 and sku.isalnum() and sku.isascii()):
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")
    if len(qty_part) < 2 or qty_part[0].lower() != "x" or not qty_part[1:].isdigit():
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")

    qty = int(qty_part[1:])
    if not (1 <= qty <= 50):
        raise ValueError(f"Dòng sản phẩm sai dạng: {raw}")
    return (sku, qty)


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    new_qty = cart.get(sku, 0) + qty
    if new_qty > 50:
        raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
    cart[sku] = new_qty
    return (sku, new_qty)


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError(f"Giỏ không có {sku}")
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    parsed = [parse_line(part) for part in pasted.split(";")]
    pending = {}
    for sku, qty in parsed:
        new_total = cart.get(sku, 0) + pending.get(sku, 0) + qty
        if new_total > 50:
            raise ValueError(f"Mỗi sản phẩm tối đa 50 cái: {sku}")
        pending[sku] = pending.get(sku, 0) + qty

    for sku, qty in parsed:
        cart[sku] = cart.get(sku, 0) + qty
    return len(parsed)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        skus = [f"HS{i:06d}" for i in range(n)]
        rows.append((n, sys.getsizeof(skus), sys.getsizeof(set(skus)), sys.getsizeof({sku: 1 for sku in skus})))
    return rows
