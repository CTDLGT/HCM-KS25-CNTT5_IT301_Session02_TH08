"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    code = code_text.strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    value_error = "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"
    try:
        value = int(value_text)
    except ValueError:
        raise ValueError(value_error) from None
    if value not in VALUES:
        raise ValueError(value_error)

    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    return sum(value for _, value in vouchers)


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    codes = [code for code, _ in vouchers]
    seen = []
    duplicates = []
    for code in codes:
        if code in seen:
            continue
        seen.append(code)
        count = codes.count(code)
        if count > 1:
            duplicates.append((code, count))
    return sorted(duplicates)


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    codes = sorted(code for code, _ in vouchers)
    duplicates = []
    previous = None
    count = 0
    for code in codes:
        if code == previous:
            count += 1
        else:
            if count > 1:
                duplicates.append((previous, count))
            previous = code
            count = 1
    if count > 1:
        duplicates.append((previous, count))
    return duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for size in sizes:
        vouchers = make_big_vouchers(size)
        slow = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        fast = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        rows.append((size, slow * 1000 / number, fast * 1000 / number))
    return rows
