"""So sanh cach do report_fast bang perf_counter va timeit.repeat."""

import statistics
import time
import timeit

from bao_cao_ca import make_big_orders, report_fast


ORDERS = make_big_orders(50000)
SAMPLES = 20
REPEATS = 5
NUMBER = 10


def measure_with_perf_counter():
    """Do 20 lan rieng le bang dong ho perf_counter, tra danh sach mili giay."""
    durations = []
    for _ in range(SAMPLES):
        start = time.perf_counter()
        report_fast(ORDERS, 3)
        durations.append((time.perf_counter() - start) * 1000)
    return durations


def measure_with_timeit():
    """Do lap lai nhieu lan, chuyen tong moi lan thanh thoi gian trung binh."""
    totals = timeit.repeat(
        lambda: report_fast(ORDERS, 3),
        repeat=REPEATS,
        number=NUMBER,
    )
    return [elapsed / NUMBER * 1000 for elapsed in totals]


def print_summary(label, samples):
    """In thoi gian nho nhat, lon nhat va trung vi (mili giay)."""
    print(
        f"{label}: nhỏ nhất {min(samples):.3f} ms, "
        f"lớn nhất {max(samples):.3f} ms, "
        f"trung vị {statistics.median(samples):.3f} ms"
    )


if __name__ == "__main__":
    perf_samples = measure_with_perf_counter()
    timeit_samples = measure_with_timeit()
    print_summary("perf_counter (20 lần)", perf_samples)
    print_summary("timeit.repeat (5 lượt, 10 lần/lượt)", timeit_samples)
