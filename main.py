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
    solution_id = "2"
    count_fn = choose(solution_id)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print(f"Giá sản phẩm (nghìn đồng): {prices}")
                print(f"Có {len(prices)} sản phẩm")

            case "2":
                print("1. Thử mọi cặp vị trí i < j")
                print("2. Duyệt một lượt bằng từ điển (dict)")
                sub = input("Chọn giải pháp (1-2): ").strip()
                try:
                    count_fn = choose(sub)
                    solution_id = sub
                    print(f"Đang dùng giải pháp {solution_id}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                voucher_text = input("Nhập giá trị mã giảm giá: ")
                try:
                    voucher = check_voucher(voucher_text)
                    ways = count_fn(prices, voucher)
                    print(f"Mã {voucher}: có {ways} cách ghép (giải pháp {solution_id})")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                multi_text = input("Nhập các mã (cách nhau dấu ;): ")
                try:
                    results = count_many(count_fn, prices, multi_text)
                    for voucher, ways in results:
                        print(f"Mã {voucher}: {ways} cách ghép")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                rows = benchmark()
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, ms1, ms2 in rows:
                    print(f"{n} | {ms1:.2f} | {ms2:.2f}")

            case "6":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()