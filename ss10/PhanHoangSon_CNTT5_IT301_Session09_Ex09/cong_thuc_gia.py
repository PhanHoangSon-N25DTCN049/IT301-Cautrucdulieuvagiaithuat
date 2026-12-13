"""Tính giá khuyến mãi theo công thức hậu tố của bộ phận marketing Tiki."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 225000 thành "225.000"."""
    sign = "-" if amount < 0 else ""
    return sign + f"{abs(amount):,}".replace(",", ".")


OPS = "+-*/"


def _is_integer(token):
    """Kiểm tra token có phải số nguyên hợp lệ (có thể có dấu '-' đứng liền trước)."""
    if token.startswith("-"):
        return len(token) > 1 and token[1:].isascii() and token[1:].isdigit()
    return len(token) > 0 and token.isascii() and token.isdigit()


def evaluate(formula):
    """Giá trị số nguyên của công thức hậu tố; công thức sai báo ValueError với thông báo đúng đặc tả."""
    tokens = formula.split()
    if not tokens:
        raise ValueError("Công thức rỗng")

    stack = []
    # Duyệt từng token một lần -> O(n) thời gian, stack lưu tối đa O(n) phần tử
    for token in tokens:
        if len(token) == 1 and token in OPS:
            if len(stack) < 2:
                raise ValueError(f"Thiếu số cho phép tính {token}")
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                if right == 0:
                    raise ValueError("Chia cho 0")
                stack.append(left // right)
        elif _is_integer(token):
            stack.append(int(token))
        else:
            raise ValueError(f"Ký hiệu không hợp lệ: {token}")

    if len(stack) != 1:
        raise ValueError("Thừa số, công thức chưa hoàn chỉnh")
    return stack[0]


def price_message(formula):
    """Dòng hiển thị cho người duyệt khuyến mãi."""
    try:
        value = evaluate(formula)
    except ValueError as exc:
        return f"Lỗi công thức: {exc}"
    return f"Giá: {money(value)}đ"


if __name__ == "__main__":
    for formula in ("120000 2 * 15000 -", "500000 500000 10 * 100 / -", "  99000   ",
                    "120000 * 2", "120000 2 3 *", "100000 0 /", "120000 2 x", "", "5000 8000 -"):
        print(f"{formula!r:32} -> {price_message(formula)}")
