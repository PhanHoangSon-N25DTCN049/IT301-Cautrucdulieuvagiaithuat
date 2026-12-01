"""Compare sort-based duplicate detection with collections.Counter."""

from collections import Counter
import platform
import statistics
import timeit


def duplicate_codes_sorted(orders):
    """Sort a copy of the codes and emit each duplicate group once."""
    sorted_codes = sorted(order["code"] for order in orders)
    duplicates = []
    index = 0

    while index < len(sorted_codes):
        end = index + 1
        while end < len(sorted_codes) and sorted_codes[end] == sorted_codes[index]:
            end += 1
        if end - index >= 2:
            duplicates.append(sorted_codes[index])
        index = end

    return duplicates


def duplicate_codes_counter(orders):
    """Count codes with Counter, then sort the duplicated keys."""
    counts = Counter(order["code"] for order in orders)
    return sorted(code for code, count in counts.items() if count >= 2)


def main():
    orders = [
        {"code": f"DH{index % 150000:06d}"}
        for index in range(200000)
    ]

    sorted_result = duplicate_codes_sorted(orders)
    counter_result = duplicate_codes_counter(orders)
    assert sorted_result == counter_result
    assert len(counter_result) == 50000

    sorted_times = timeit.repeat(
        lambda: duplicate_codes_sorted(orders), repeat=5, number=1
    )
    counter_times = timeit.repeat(
        lambda: duplicate_codes_counter(orders), repeat=5, number=1
    )

    print(f"Python: {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Processor: {platform.processor() or platform.machine()}")
    print("Orders: 200000; unique codes: 150000; duplicated codes: 50000")
    print(f"Sort median (seconds): {statistics.median(sorted_times):.6f}")
    print(f"Counter median (seconds): {statistics.median(counter_times):.6f}")
    print(f"Results match and are sorted: {counter_result == sorted_result}")
    print(f"Duplicate count: {len(counter_result)}")


if __name__ == "__main__":
    main()
