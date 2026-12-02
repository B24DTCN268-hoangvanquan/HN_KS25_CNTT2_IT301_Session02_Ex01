"""Chương trình menu dòng lệnh cho bưu cục GHTK. Chạy: python main.py"""
from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: in danh sách có số thứ tự và dòng tổng; danh sách rỗng in "Danh sách đơn đang trống."."""
    if len(orders) == 0:
        print("Danh sách đơn đang trống.")
        return

    for i, don in enumerate(orders, start=1):
        print(f"{i}. {format_order(don)}")

    so_don, tong_tien = total_cod(orders)
    print(f"Tổng: {so_don} đơn, thu hộ {money(tong_tien)}")


def add_menu(orders):
    """Chức năng 2: hỏi mã, người nhận, quận, tiền thu hộ; in kết quả hoặc "Lỗi: <thông báo>"."""
    ma = input("Nhập mã đơn: ")
    nguoi_nhan = input("Nhập người nhận: ")
    quan = input("Nhập quận: ")
    tien = input("Nhập tiền thu hộ: ")

    try:
        don_moi = add_order(orders, ma, nguoi_nhan, quan, tien)
        print(f"Đã thêm đơn {don_moi[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def find_menu(orders):
    """Chức năng 3: hỏi mã đơn, in đơn tìm thấy hoặc thông báo không tìm thấy, kèm số mã đã so sánh."""
    ma = input("Nhập mã đơn: ")
    don, so_lan = find_order(orders, ma)
    ma_chuan = ma.strip().upper()

    if don is not None:
        print(f"Tìm thấy: {format_order(don)} (đã so sánh {so_lan} mã).")
    else:
        print(f"Không tìm thấy đơn {ma_chuan} (đã so sánh {so_lan} mã).")


def district_menu(orders):
    """Chức năng 4: hỏi tên quận, in số đơn; tên trống in "Lỗi: Quận không được để trống"."""
    quan = input("Nhập tên quận: ")
    if quan.strip() == "":
        print("Lỗi: Quận không được để trống")
        return

    so_luong = count_by_district(orders, quan)
    print(f"Quận {quan.strip()} có {so_luong} đơn.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()

    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()

        if chon == "1":
            show_orders(orders)
        elif chon == "2":
            add_menu(orders)
        elif chon == "3":
            find_menu(orders)
        elif chon == "4":
            district_menu(orders)
        elif chon == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()