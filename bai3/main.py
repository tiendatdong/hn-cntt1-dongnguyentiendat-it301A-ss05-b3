
from van_don import (
    make_parcels,
    clean,
    luhn_sum,
    validate_format,
    is_valid,
    check_digit,
    invalid_codes,
    receive,
    check_code
)


def show_menu():
    print("\n===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    while True:
        print("\n1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
        choice = input("Chọn: ").strip()

        if choice == "1":
            code = input("Mã vận đơn: ")
            print(check_code(code))
            return

        elif choice == "2":
            first_nine = input("9 chữ số đầu: ").strip()

            if len(first_nine) != 9 or not first_nine.isdigit():
                print("Lỗi: Phải nhập đúng 9 chữ số")
                return

            digit = check_digit(first_nine)

            if digit is None:
                print("Lỗi: Phải nhập đúng 9 chữ số")
                return

            print(f"Mã đầy đủ: JT{first_nine}{digit}")
            return

        else:
            print("Lựa chọn không hợp lệ.")


def handle_receive(parcels):
    code = input("Mã vận đơn: ")
    recipient = input("Tên người nhận: ")

    print(receive(parcels, code, recipient))


def handle_batch():
    raw_codes = input("Nhập các mã vận đơn, cách nhau bởi dấu phẩy: ")

    codes = raw_codes.split(",")

    invalid = invalid_codes(codes)

    total = 0 if raw_codes.strip() == "" else len(codes)
    valid = total - len(invalid)

    print(f"Hợp lệ {valid}/{total} mã.")

    if len(invalid) > 0:
        print("Mã sai: " + ", ".join(invalid))


def show_parcels_recursive(parcels, index=0):
    if index >= len(parcels):
        return

    parcel = parcels[index]

    print(
        f"{index + 1}. {parcel['code']} - "
        f"Người nhận: {parcel['recipient']}"
    )

    show_parcels_recursive(parcels, index + 1)


def show_parcels(parcels):
    if len(parcels) == 0:
        print("Chưa có đơn hàng nào.")
        return

    show_parcels_recursive(parcels)


def main():
    parcels = make_parcels()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()

        elif choice == "2":
            handle_receive(parcels)

        elif choice == "3":
            handle_batch()

        elif choice == "4":
            show_parcels(parcels)

        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
