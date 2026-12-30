"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    count = count_pairs_v2

    show_menu()
    while True:
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print("Giá (nghìn đồng): " + ", ".join(str(price) for price in prices))
            print(f"Có {len(prices)} sản phẩm")
        elif choice == "2":
            try:
                count = choose(input("Chọn giải pháp (1 hoặc 2): "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            print("Đang dùng giải pháp " + ("1" if count is count_pairs_v1 else "2"))
        elif choice == "3":
            try:
                voucher = check_voucher(input("Mã giảm giá (nghìn đồng): "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            print(f"Mã {voucher}: {count(prices, voucher)} cách ghép")
        elif choice == "4":
            try:
                rows = count_many(count, prices, input("Các mã giảm giá (nghìn đồng): "))
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            for voucher, ways in rows:
                print(f"Mã {voucher}: {ways} cách ghép")
        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, time_v1, time_v2 in benchmark():
                print(f"n={size} | {time_v1:.3g} | {time_v2:.3g}")
        elif choice == "6":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        show_menu()


if __name__ == "__main__":
    main()
