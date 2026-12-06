"""Dem so cach ghep the qua tang de thanh toan tren vi MoMo."""

import sys
import timeit
from functools import lru_cache


def clean_values(values):
    """Loc, loai trung va sap xep menh gia; O(m log m) thoi gian, O(m) bo nho."""
    cleaned = []
    for value in values:
        if isinstance(value, int) and not isinstance(value, bool) and value > 0 and value not in cleaned:
            cleaned.append(value)
    cleaned.sort()
    return cleaned


def _count_pay_ways_v1_with_stats(amount, values):
    """De quy co nho cho moi trang thai; tra ca ket qua va thong ke cache."""
    coins = clean_values(values)
    if amount < 0:
        return 0, None
    if amount == 0:
        return 1, None
    if not coins:
        return 0, None

    @lru_cache(maxsize=None)
    def count_from(coin_index, remaining):
        if remaining == 0:
            return 1
        if remaining < 0 or coin_index == len(coins):
            return 0
        return (
            count_from(coin_index, remaining - coins[coin_index])
            + count_from(coin_index + 1, remaining)
        )

    previous_limit = sys.getrecursionlimit()
    required_limit = 2 * (amount // coins[0] + len(coins) + 20)
    try:
        if required_limit > previous_limit:
            sys.setrecursionlimit(required_limit)
        result = count_from(0, amount)
        return result, count_from.cache_info()
    finally:
        if required_limit > previous_limit:
            sys.setrecursionlimit(previous_limit)


def count_pay_ways_v1(amount, values):
    """De quy theo dung them hoac bo menh gia, co nho; O(m*A) thoi gian va bo nho."""
    if amount < 0:
        return 0
    if amount == 0:
        return 1
    return _count_pay_ways_v1_with_stats(amount, values)[0]


def count_pay_ways_v2(amount, values):
    """Quy hoach dong tu duoi len; O(m*A) thoi gian, O(A) bo nho phu."""
    if amount < 0:
        return 0
    if amount == 0:
        return 1

    coins = clean_values(values)
    ways = [0] * (amount + 1)
    ways[0] = 1
    for coin in coins:
        for subtotal in range(coin, amount + 1):
            ways[subtotal] += ways[subtotal - coin]
    return ways[amount]


def pay_ways_message(amount, values):
    """Tao thong bao tu so cach tinh bang quy hoach dong."""
    if amount <= 0:
        return "Số tiền không hợp lệ."

    coins = clean_values(values)
    ways = count_pay_ways_v2(amount, coins)
    if ways == 0:
        return f"Không ghép được {amount} nghìn đồng từ các thẻ hiện có."
    coin_text = ", ".join(str(coin) for coin in coins)
    return f"Có {ways} cách ghép {amount} nghìn đồng từ các thẻ {coin_text}."
   

def benchmark(amounts, values=(1, 2, 5, 10, 20, 50), number=1):
    """Do hai giai phap bang timeit; tra (amount, giay_v1, giay_v2, cache_v1)."""
    rows = []
    for amount in amounts:
        result, cache_info = _count_pay_ways_v1_with_stats(amount, values)
        assert result == count_pay_ways_v2(amount, values)
        calls = 0 if cache_info is None else cache_info.hits + cache_info.misses
        recursive_time = timeit.timeit(
            lambda: count_pay_ways_v1(amount, values),
            number=number,
        ) / number
        iterative_time = timeit.timeit(
            lambda: count_pay_ways_v2(amount, values),
            number=number,
        ) / number
        rows.append((amount, recursive_time, iterative_time, calls))
    return rows


if __name__ == "__main__":
    print(pay_ways_message(100, [10, 20, 50]))
    print(pay_ways_message(100, [50, 20, 10, 20]))
    print(pay_ways_message(35, [10, 20]))
    print(pay_ways_message(60, [0, -10, 20, 30]))
    print(pay_ways_message(0, [10, 20]))
    print(pay_ways_message(1000, [1, 2, 5, 10, 20, 50]))
