"""Nghiệp vụ danh sách đơn đặt thuốc online của Pharmacity."""

SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu."""
    return [order[:] for order in SAMPLE]


def money(amount):
    """Có sẵn. Định dạng số tiền theo kiểu Việt Nam."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm một đơn mới sau khi kiểm tra mã đơn và số tiền."""
    normalized_code = str(code).strip().upper()

    if (
        len(normalized_code) != 6
        or not normalized_code.startswith("PC")
        or not all(char in "0123456789" for char in normalized_code[2:])
    ):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount = int(str(amount_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số tiền phải là số nguyên dương") from None

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    order = [normalized_code, "MOI", amount]
    orders.append(order)
    return order


def cancel_order(orders, code):
    """Hủy tất cả đơn đang chờ có mã tương ứng."""
    normalized_code = str(code).strip().upper()
    cancelled = 0

    for order in orders:
        if order[0] == normalized_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled += 1

    if cancelled == 0:
        raise ValueError(f"Không có đơn {normalized_code} đang chờ")

    return cancelled


def compact(orders):
    """Dồn đơn MOI lên đầu ổn định, đưa đơn HUY về cuối; trả về (số MOI, số lần gán)."""
    write_index = 0
    assignments = 0

    # Mỗi đơn MOI được đưa về ngay sau nhóm MOI đã xử lý.
    # Các đơn HUY bị đẩy dần về phía cuối danh sách.
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            current_order = orders[read_index]
            move_index = read_index

            # Dịch đoạn đơn HUY sang phải để không làm đổi thứ tự đơn MOI.
            while move_index > write_index:
                orders[move_index] = orders[move_index - 1]
                assignments += 1
                move_index -= 1

            if move_index != read_index:
                orders[write_index] = current_order
                assignments += 1

            write_index += 1

    return write_index, assignments


def drop_cancelled(orders):
    """Dồn đơn MOI tại chỗ trong một lượt rồi cắt phần đuôi một lần."""
    write_index = 0
    original_length = len(orders)

    for read_index in range(original_length):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed = original_length - write_index
    del orders[write_index:]
    return removed


def merge_duplicates(orders):
    """Gộp các đơn cùng mã đứng liền nhau, giữ đơn đầu của mỗi nhóm."""
    if not orders:
        return 0

    write_index = 1

    for read_index in range(1, len(orders)):
        if orders[read_index][0] != orders[write_index - 1][0]:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    removed = len(orders) - write_index
    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    """Đảo danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa."""
    left_index = 0
    right_index = len(orders) - 1

    while left_index < right_index:
        orders[left_index], orders[right_index] = orders[right_index], orders[left_index]
        left_index += 1
        right_index -= 1
