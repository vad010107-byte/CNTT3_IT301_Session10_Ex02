
"""Kiểm tra dấu ngoặc trong mẫu tin nhắn gửi khách hàng Tiki."""


def matches(open_ch, close_ch):
    pairs = {
        "(": ")",
        "[": "]",
        "{": "}",
    }
    return pairs.get(open_ch) == close_ch


def is_balanced(template):
    stack = []

    for ch in template:
        if ch in "([{":
            stack.append(ch)

        elif ch in ")]}":
            if not stack:
                return False

            top = stack.pop()

            if not matches(top, ch):
                return False

    return len(stack) == 0


if __name__ == "__main__":
    templates = [
        "Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay}).",
        "Mã {ma_giam] giảm 10%",
        "Đơn (dự kiến {ngay}",
        "Hoàn tiền) cho đơn {ma_don}",
        "Không có ngoặc",
    ]

    for t in templates:
        print("Hợp lệ" if is_balanced(t) else "Sai ngoặc", "|", t)
