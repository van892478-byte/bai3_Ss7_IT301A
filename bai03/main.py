"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for chi_so, don in enumerate(orders, start=1):
        print(f"{chi_so}. {don[0]} | {don[1]} | {money(don[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    thao_tac = input("Chọn thao tác: ").strip()

    if thao_tac == "1":
        so_bo = drop_cancelled(orders)
        print(f"Đã bỏ {so_bo} đơn hủy. Còn {len(orders)} đơn.")
    elif thao_tac == "2":
        so_gop = merge_duplicates(orders)
        print(f"Đã gộp {so_gop} đơn trùng. Còn {len(orders)} đơn.")
    elif thao_tac == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            show_orders(orders)
        elif chon == "2":
            ma_don = input("Mã đơn: ")
            so_tien = input("Số tiền: ")
            try:
                don_moi = add_order(orders, ma_don, so_tien)
                print(f"Đã thêm đơn {don_moi[0]} - {money(don_moi[2])}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "3":
            ma_don = input("Mã đơn: ")
            try:
                so_huy = cancel_order(orders, ma_don)
                print(f"Đã hủy {so_huy} đơn.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif chon == "4":
            clean_menu(orders)
        elif chon == "5":
            print("Đã chốt danh sách đơn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
