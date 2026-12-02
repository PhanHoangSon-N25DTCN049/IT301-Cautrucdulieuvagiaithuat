"""Chuong trinh menu dong lenh so don The Coffee House. Chay: python main.py"""

from bao_cao_ca import (
    DRINKS,
    add_order,
    benchmark,
    find_order,
    make_orders,
    report_fast,
)


SIZES = (5000, 10000, 20000)


def show_menu():
    """In menu chinh."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    """Hien thuc don, nhan mon va so ly, sau do ghi don hoac bao loi."""
    for index, drink in enumerate(DRINKS, start=1):
        print(f"{index}. {drink}")
    drink_text = input("Chọn món: ")
    cups_text = input("Số ly: ")
    try:
        order = add_order(orders, drink_text, cups_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {order[0]}: {order[2]} ly {order[1]}.")


def report_menu(orders):
    """In bao cao cuoi ca bang report_fast."""
    total, drink_count, best, best_cups, recent = report_fast(orders, 3)
    if not orders:
        print("Ca này chưa có đơn nào.")
        return
    print(f"Tổng: {total} ly, {drink_count} món.")
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")
    print(f"3 đơn gần nhất: {', '.join(recent)}")


def lookup_menu(orders):
    """Tra cuu don theo ma."""
    code = input("Mã đơn: ")
    order = find_order(orders, code)
    if order is None:
        print("Không tìm thấy đơn.")
        return
    print(f"{order[0]}: {order[2]} ly {order[1]}.")


def benchmark_menu():
    """In bang so sanh thoi gian hai phien ban bao cao."""
    print("n | bản cũ (ms) | bản mới (ms)")
    previous = None
    for size, old_time, new_time in benchmark(SIZES):
        old_ratio = ""
        new_ratio = ""
        if previous is not None:
            old_ratio = f" (x{old_time / previous[0]:.1f})"
            new_ratio = f" (x{new_time / previous[1]:.1f})"
        print(
            f"{size} | {old_time:.1f}{old_ratio} | "
            f"{new_time:.1f}{new_ratio}"
        )
        previous = (old_time, new_time)


def main():
    """Lap menu cho den khi nguoi dung chon thoat."""
    orders = make_orders()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            add_menu(orders)
        elif choice == "2":
            report_menu(orders)
        elif choice == "3":
            lookup_menu(orders)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã chốt ca. Hẹn gặp lại!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
