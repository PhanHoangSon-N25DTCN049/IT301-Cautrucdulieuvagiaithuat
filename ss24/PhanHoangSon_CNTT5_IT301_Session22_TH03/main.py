"""Chương trình menu dòng lệnh xem khung giờ đông chuyến của Be. Chạy: python main.py"""
from chuyen_theo_gio import make_trips, check_window, busiest, quietest, moving_average


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def span(start, k):
    """Có sẵn. Khung bắt đầu ở giờ start, dài k giờ -> "17h-19h" (giờ đầu và giờ cuối của khung)."""
    return "%dh-%dh" % (start, start + k - 1)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    trips = make_trips()
    hours = len(trips)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                for h, count in enumerate(trips):
                    print(f"{h}h: {count} chuyến")
                print(f"Có {hours} giờ")
            elif choice == "2":
                k = check_window(input("Số giờ của khung: "), hours)
                start, total = busiest(trips, k)
                print(f"Đông nhất: {span(start, k)}, {total} chuyến")
            elif choice == "3":
                k = check_window(input("Số giờ của khung: "), hours)
                start, total = quietest(trips, k)
                print(f"Vắng nhất: {span(start, k)}, {total} chuyến")
            elif choice == "4":
                k = check_window(input("Số giờ của khung: "), hours)
                avgs = moving_average(trips, k)
                values_str = " ".join(str(x) for x in avgs)
                print(f"Trung bình trượt {k} giờ ({len(avgs)} khung): {values_str}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
