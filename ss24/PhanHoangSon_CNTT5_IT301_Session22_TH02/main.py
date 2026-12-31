"""Chương trình menu dòng lệnh báo cáo số vé Galaxy Cinema. Chạy: python main.py"""
from doanh_thu_rap import make_sales, check_day, build_prefix, tickets_between, average_between, add_day


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_day(input("Từ ngày: "), days)
    return first, check_day(input("Đến ngày: "), days)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần khi bắt đầu."""
    sales = make_sales()
    prefix = build_prefix(sales)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for day, count in enumerate(sales, 1):
                    print(f"Ngày {day}: {count} vé")
                print(f"Có {len(sales)} ngày")
            elif choice == "2":
                first, last = ask_range(len(sales))
                total = tickets_between(prefix, first, last)
                print(f"Ngày {first} đến {last}: {total} vé")
            elif choice == "3":
                first, last = ask_range(len(sales))
                avg = average_between(prefix, first, last)
                print(f"Trung bình ngày {first} đến {last}: {avg} vé/ngày")
            elif choice == "4":
                text = input("Số vé ngày mới: ")
                day = add_day(sales, prefix, text)
                print(f"Đã thêm ngày {day}: {sales[-1]} vé")
            elif choice == "5":
                print(f"Tổng {prefix[-1]} vé trong {len(sales)} ngày. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
