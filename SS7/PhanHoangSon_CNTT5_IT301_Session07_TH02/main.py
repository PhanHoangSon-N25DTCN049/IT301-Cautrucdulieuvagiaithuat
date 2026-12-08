"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            print(render(hall))
            free_seats, total_seats = free_count(hall)
            print(f"Còn trống {free_seats}/{total_seats} ghế")
        elif choice == "2":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = book(hall, seat_input)
                print(f"Đã đặt ghế {seat_name}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            seat_input = input("Ghế (ví dụ C5): ")
            try:
                seat_name = cancel(hall, seat_input)
                print(f"Đã hủy ghế {seat_name}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            raw_count = input("Số người: ").strip()
            try:
                group_size = int(raw_count)
                if not (1 <= group_size <= 10):
                    raise ValueError
            except ValueError:
                print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
                continue
            block = find_block(hall, group_size)
            if block is None:
                print("Không còn đủ ghế liền nhau.")
            else:
                print(f"Gợi ý: {block[0]} đến {block[1]}")
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
