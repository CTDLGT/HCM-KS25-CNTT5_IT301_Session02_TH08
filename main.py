"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    print("1. Toàn bộ")
    print("2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        items = vouchers
    elif choice == "2":
        try:
            count = int(input("Số voucher: "))
        except ValueError:
            count = 0
        if count <= 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        items = reversed(vouchers[-count:])
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not vouchers:
        print("Lô voucher đang trống.")
        return
    for index, (code, value) in enumerate(items, start=1):
        print(f"{index}. {code} | {value}k")
    if choice == "1":
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1")
    print("2. Giải pháp 2")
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
    details = ", ".join(f"{code} ({count} lần)" for code, count in duplicates)
    print(f"Mã trùng: {details}")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_slow = previous_fast = None
    for size, slow, fast in benchmark(SIZES):
        slow_ratio = f" (x{slow / previous_slow:.1f})" if previous_slow else ""
        fast_ratio = f" (x{fast / previous_fast:.1f})" if previous_fast else ""
        print(f"{size} | {slow:.3f}{slow_ratio} | {fast:.3f}{fast_ratio}")
        previous_slow, previous_fast = slow, fast


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code = input("Mã voucher: ")
            value = input("Giá trị (nghìn đồng): ")
            try:
                issued_code, issued_value = issue(vouchers, code, value)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã phát {issued_code} trị giá {issued_value}k. Lô có {len(vouchers)} voucher.")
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
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        pass
