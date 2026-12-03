"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""


LIMIT = 100000


# Phần đã sửa: thay các NotImplementedError bằng xử lý theo yêu cầu.
def clean_chars(chars):
    """List ký tự dùng để sinh mã: bỏ khoảng trắng, đổi sang chữ in hoa, mỗi ký tự một lần, xếp tăng dần."""
    return sorted(set("".join(chars.upper().split())))


def _count_from_size(size, length):
    if length == 0:
        return 1
    if length < 0 or size == 0:
        return 0
    if length == 1:
        return size
    return (size - 1) * _count_from_size(size, length - 1)


def count_codes(chars, length):
    """Số mã dài length ký tự lấy từ chars (đã làm sạch), hai ký tự đứng cạnh nhau không trùng nhau."""
    return _count_from_size(len(clean_chars(chars)), length)


def _generate_from_chars(chars, length):
    if length == 0:
        return [""]
    if length < 0 or not chars:
        return []
    return [
        prefix + char
        for prefix in _generate_from_chars(chars, length - 1)
        for char in chars
        if not prefix or prefix[-1] != char
    ]


def generate_codes(chars, length):
    """List mọi mã dài length ký tự theo quy tắc của count_codes, xếp tăng dần theo thứ tự từ điển."""
    return _generate_from_chars(clean_chars(chars), length)


def codes_message(chars, length):
    """Thông báo cho bộ phận khuyến mãi."""
    if length <= 0 or not clean_chars(chars):
        return "Cấu hình mã không hợp lệ."

    total = count_codes(chars, length)
    if total > LIMIT:
        return f"Có {total} mã, vượt giới hạn {LIMIT} mã mỗi lần sinh."
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."

    examples = ", ".join(generate_codes(chars, length)[:3])
    return f"Đã sinh {total} mã, ví dụ: {examples}"


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))
