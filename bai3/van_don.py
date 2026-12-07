
def clean(text):
    if text == "":
        return ""

    char = text[0].upper()

    if char.isalnum():
        return char + clean(text[1:])

    return clean(text[1:])


def luhn_sum(digits, double=False):
    if digits == "":
        return 0

    number = int(digits[-1])

    if double:
        number *= 2
        if number > 9:
            number -= 9

    return number + luhn_sum(digits[:-1], not double)


def is_valid(code):
    code = clean(code)

    if len(code) != 12 or not code.startswith("JT"):
        return False

    digits = code[2:]

    if not digits.isdigit():
        return False

    return luhn_sum(digits) % 10 == 0


def check_code(code):
    code = clean(code)

    if len(code) != 12 or not code.startswith("JT"):
        return False

    digits = code[2:]

    if not digits.isdigit():
        return False

    return luhn_sum(digits) % 10 == 0


def check_digit(first_nine):
    if len(first_nine) != 9 or not first_nine.isdigit():
        return None

    total = luhn_sum(first_nine + "0")

    return str((10 - total % 10) % 10)


def invalid_codes(codes):
    if codes == []:
        return []

    first = codes[0].strip()

    if not is_valid(first):
        return [first] + invalid_codes(codes[1:])

    return invalid_codes(codes[1:])


def make_parcels():
    return [
        {
            "code": "JT8402193752",
            "receiver": "Nguyen Van A"
        },
        {
            "code": "JT2604559019",
            "receiver": "Tran Van B"
        },
        {
            "code": "JT1234567897",
            "receiver": "Le Van C"
        }
    ]


def receive(parcels, code, receiver):
    code = clean(code)

    if len(code) != 12 or not code.startswith("JT") or not code[2:].isdigit():
        return False, "Lỗi: Mã vận đơn phải gồm JT và 10 chữ số"

    if not is_valid(code):
        return False, "Mã vận đơn sai chữ số kiểm tra"

    if receiver.strip() == "":
        return False, "Lỗi: Người nhận không được để trống"

    for parcel in parcels:
        if parcel["code"] == code:
            return False, "Lỗi: Mã vận đơn đã được nhận"

    parcels.append({
        "code": code,
        "receiver": receiver.strip()
    })

    return True, "Nhận đơn thành công"
