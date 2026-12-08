"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            raw_k = input("Số giao dịch: ").strip()
            try:
                k = int(raw_k)
                if k < 1:
                    raise ValueError
            except ValueError:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                continue
            for tx in latest_first(txs, k):
                print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
        elif choice == "2":
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")
            try:
                tx = add_tx(txs, content, amount_text)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            raw_n = input("Số phần tử (1-100): ").strip()
            try:
                n = int(raw_n)
                if not (1 <= n <= 100):
                    raise ValueError
            except ValueError:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                continue
            print("số phần tử | getsizeof (byte)")
            for count, size_bytes in capacity_steps(n):
                print(f"{count} | {size_bytes}")
        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for n, slow_ms, fast_ms in benchmark(SIZES):
                print(f"{n} | {slow_ms:.1f} | {fast_ms:.2f}")
        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
