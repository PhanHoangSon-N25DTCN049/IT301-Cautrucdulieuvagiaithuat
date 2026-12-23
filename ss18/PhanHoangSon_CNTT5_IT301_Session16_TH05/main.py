"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            if choice == "1":
                print("1. Selection sort")
                print("2. Bubble sort")
                print("3. Insertion sort")
                sub = input("Chọn thuật toán (1-3): ").strip()
                if sub not in ("1", "2", "3"):
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                    continue
                alg = ALGORITHMS[int(sub) - 1]
                sorted_list, comparisons = sort_products(products, alg)
                for code, name, price in sorted_list:
                    print(f"{code} | {name} | {price} nghìn")
                print(f"Số phép so sánh: {comparisons}")
            elif choice == "2":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
                added = add_product(products, code, name, price_text)
                print(f"Đã thêm {added}")
            elif choice == "3":
                print("n | selection (ms) | bubble (ms) | insertion (ms)")
                for n, ms_sel, ms_bub, ms_ins in bench((500, 1000, 2000)):
                    print(f"{n} | {ms_sel} | {ms_bub} | {ms_ins}")
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
