"""Nghiệp vụ lịch sử giao dịch ví ZaloPay của một người dùng.

Mỗi giao dịch là một list: [mã giao dịch, loại "NAP" hoặc "CHI", số tiền (đồng)]. Lịch sử xếp theo thời gian.
Số dư = tổng NAP - tổng CHI. Có hai cách cài: ĐỆ QUY (theo chỉ số, không cắt list) và VÒNG LẶP.
"""
import timeit

RECURSION_SAFE = 500           # lịch sử dài hơn mức này thì không dùng bản đệ quy
SAMPLE_TXS = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    """Số dư của txs[i:]. Đệ quy theo chỉ số i (không cắt list), không vòng lặp.

    Ý tưởng: cộng (nếu NAP) hoặc trừ (nếu CHI) số tiền của txs[i] với kết quả đệ quy tại i + 1.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ (call stack) O(n).
    """
    if i >= len(txs):
        return 0
    tx = txs[i]
    delta = tx[2] if tx[1] == "NAP" else -tx[2]
    return delta + net_rec(txs, i + 1)


def net_loop(txs):
    """Số dư, viết bằng vòng lặp.

    Ý tưởng: duyệt tuần tự từng giao dịch, cộng dồn nếu NAP và trừ đi nếu CHI.
    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    """
    total = 0
    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]
    return total


def balance(txs):
    """Trả về bộ (số dư, "đệ quy" hoặc "vòng lặp"): dùng net_rec khi len(txs) <= RECURSION_SAFE, ngược lại dùng net_loop.

    Độ phức tạp: thời gian O(n), bộ nhớ phụ O(n) khi n <= 500 và O(1) khi n > 500.
    """
    if len(txs) <= RECURSION_SAFE:
        return (net_rec(txs), "đệ quy")
    return (net_loop(txs), "vòng lặp")


def largest_spend(txs, i=0):
    """Khoản CHI lớn nhất trong txs[i:] (giao dịch, list) hoặc None; bằng nhau lấy khoản đứng trước.
    Đệ quy theo chỉ số, không vòng lặp, không max().

    Ý tưởng: tìm khoản CHI lớn nhất của phần sau (i + 1), rồi so sánh với txs[i] nếu txs[i] là CHI (ưu tiên phần tử đứng trước khi bằng nhau).
    Độ phức tạp: thời gian O(n), bộ nhớ phụ (call stack) O(n).
    """
    if i >= len(txs):
        return None
    rest_largest = largest_spend(txs, i + 1)
    current = txs[i]
    if current[1] != "CHI":
        return rest_largest
    if rest_largest is None or current[2] >= rest_largest[2]:
        return current
    return rest_largest


def add_tx(txs, kind_text, amount_text):
    """Ghi giao dịch vào cuối lịch sử, mã "ZP" + số thứ tự 3 chữ số; trả về giao dịch. Lỗi (lịch sử giữ nguyên):
    "Loại phải là NAP hoặc CHI", "Số tiền phải là số nguyên dương", "Số dư không đủ: còn <tiền>".

    Độ phức tạp: thời gian O(n) do cần kiểm tra số dư hiện tại khi chi, bộ nhớ phụ O(1).
    """
    kind = kind_text.strip().upper()
    if kind not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")
    raw_amount = amount_text.strip()
    if not (raw_amount.isascii() and raw_amount.isdigit()) or int(raw_amount) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    amount = int(raw_amount)
    if kind == "CHI":
        current_balance, _ = balance(txs)
        if amount > current_balance:
            raise ValueError(f"Số dư không đủ: còn {money(current_balance)}")
    tx_code = f"ZP{len(txs) + 1:03d}"
    new_tx = [tx_code, kind, amount]
    txs.append(new_tx)
    return new_tx


def benchmark(sizes, number=20):
    """Với từng n trong sizes, trên make_big_txs(n): đo bằng timeit một lần net_rec và net_loop (ms).
    Trả về list bộ (n, ms đệ quy, ms vòng lặp).
    """
    results = []
    for size in sizes:
        sample = make_big_txs(size)
        rec_ms = timeit.timeit(lambda: net_rec(sample), number=number) / number * 1000
        loop_ms = timeit.timeit(lambda: net_loop(sample), number=number) / number * 1000
        results.append((size, rec_ms, loop_ms))
    return results


def recursion_fails(n):
    """True nếu net_rec trên make_big_txs(n) gặp RecursionError, False nếu chạy được."""
    sample = make_big_txs(n)
    try:
        net_rec(sample)
        return False
    except RecursionError:
        return True
