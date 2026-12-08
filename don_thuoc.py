
"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền].
Các thao tác dọn danh sách làm TẠI CHỖ.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000]
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> 120.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới vào cuối danh sách."""

    # Chuẩn hóa mã đơn
    code = code.strip().upper()

    # Kiểm tra mã đơn
    if len(code) != 6 or not code.startswith("PC") or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    # Kiểm tra số tiền
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [code, "MOI", amount]
    orders.append(order)

    return order


def cancel_order(orders, code):
    """Hủy tất cả đơn đang chờ có mã tương ứng."""

    code = code.strip().upper()
    count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            count += 1

    if count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return count


def compact(orders):
    """Dồn đơn MOI lên đầu, đơn HUY về cuối."""

    write = 0
    assigns = 0

    # Duyệt danh sách một lượt
    for read in range(len(orders)):
        if orders[read][1] == "MOI":

            # Đổi chỗ đơn MOI với đơn HUY ở phía trước
            if read != write:
                orders[write], orders[read] = orders[read], orders[write]
                assigns += 2

            write += 1

    return write, assigns


def drop_cancelled(orders):
    """Bỏ đơn HUY bằng cách dồn đơn MOI và cắt phần đuôi."""

    write = 0

    # Dồn các đơn MOI lên đầu
    for read in range(len(orders)):
        if orders[read][1] == "MOI":
            orders[write] = orders[read]
            write += 1

    # Cắt phần đuôi một lần
    removed = len(orders) - write
    del orders[write:]

    return removed


def merge_duplicates(orders):
    """Gộp các đơn trùng mã liền nhau, giữ đơn đầu tiên."""

    if len(orders) == 0:
        return 0

    write = 1

    # Duyệt từ phần tử thứ hai
    for read in range(1, len(orders)):
        if orders[read][0] != orders[write - 1][0]:
            orders[write] = orders[read]
            write += 1

    removed = len(orders) - write
    del orders[write:]

    return removed


def reverse_in_place(orders):
    """Đảo danh sách bằng hai chỉ số."""

    left = 0
    right = len(orders) - 1

    while left < right:
        orders[left], orders[right] = orders[right], orders[left]

        left += 1
        right -= 1
