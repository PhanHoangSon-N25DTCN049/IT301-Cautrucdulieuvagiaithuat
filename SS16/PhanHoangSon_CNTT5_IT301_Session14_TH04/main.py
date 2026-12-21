"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                code_text = input("Mã vé: ")
                seat = scan(tickets, scanned, code_text)
                print(f"Mời vào, ghế {seat}.")
            elif choice == "2":
                code_text = input("Mã vé: ")
                seat = refund(tickets, scanned, code_text)
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            elif choice == "3":
                sub = input("1. Số khách đã vào  2. Vé chưa vào: ").strip()
                if sub == "1":
                    print(arrived_line(tickets, scanned))
                elif sub == "2":
                    waiting = not_arrived(tickets, scanned)
                    body = ", ".join(waiting) if waiting else "không có"
                    print(f"Chưa vào: {body}")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "4":
                print(f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
