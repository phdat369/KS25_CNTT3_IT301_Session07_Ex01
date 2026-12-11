"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for i in range(shelf.size()):
        drug = shelf.get(i)
        print(
            f"{i + 1}. {drug[0]} | {drug[1]} | {drug[2]} hộp"
        )
    print(
        f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, "
        f"đã chép {shelf.copies} lần"
    )


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ").strip()
        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            code = input("Nhập mã thuốc: ")
            name = input("Nhập tên thuốc: ")
            qty_text = input("Nhập số hộp: ")
            try:
                result, drug = receive(shelf, code, name, qty_text)
                if result == "cộng":
                    print(f"Đã cộng thêm thuốc {drug[0]}.")
                else:
                    print(f"Đã thêm thuốc {drug[0]}.")
                print(f"Số hộp hiện tại: {drug[2]}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            code = input("Nhập mã thuốc cần tìm: ").strip()
            index = shelf.find(code)
            if index is None:
                print(f"Không có thuốc {code.strip().upper()}")
            else:
                drug = shelf.get(index)
                print(
                    f"{drug[0]} | {drug[1]} | {drug[2]} hộp"
                )
        elif choice == "4":
            code = input("Nhập mã thuốc cần bán: ")
            qty_text = input("Nhập số hộp cần bán: ")
            try:
                drug = sell(shelf, code, qty_text)
                print(f"Đã bán thuốc {drug[0]}.")
                print(f"Số hộp còn lại: {drug[2]}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")


if __name__ == "__main__":
    main()
