"""Chuong trinh menu dong lenh kiem tra voucher Lazada. Chay: python main.py"""

from voucher import (
    benchmark,
    find_duplicates_v1,
    find_duplicates_v2,
    issue,
    make_vouchers,
    total_value,
)


SIZES = (1000, 2000, 4000)


def show_menu():
    """In menu chinh."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """In toan bo lo hoac k voucher moi phat nhat."""
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for index, (code, value) in enumerate(vouchers, start=1):
            print(f"{index}. {code} | {value}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
        return

    if choice == "2":
        try:
            count = int(input("Số voucher cần xem: ").strip())
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if count <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        recent = reversed(vouchers[-count:])
        for index, (code, value) in enumerate(recent, start=1):
            print(f"{index}. {code} | {value}k")
        return

    print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chon mot trong hai giai phap va in cac ma voucher bi phat trung."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not duplicates:
        print("Không có mã trùng.")
        return
    result = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
    print(f"Mã trùng: {result}")


def benchmark_menu():
    """Do va in bang so sanh thoi gian hai giai phap."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous = None
    for size, solution_1, solution_2 in benchmark(SIZES):
        ratio_1 = ""
        ratio_2 = ""
        if previous is not None:
            ratio_1 = f" (x{solution_1 / previous[0]:.1f})"
            ratio_2 = f" (x{solution_2 / previous[1]:.1f})"
        print(
            f"{size} | {solution_1:.1f}{ratio_1} | "
            f"{solution_2:.1f}{ratio_2}"
        )
        previous = (solution_1, solution_2)


def main():
    """Lap menu cho den khi nguoi dung chon thoat."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code_text, value_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(
                    f"Đã phát {voucher[0]} trị giá {voucher[1]}k. "
                    f"Lô có {len(vouchers)} voucher."
                )
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
