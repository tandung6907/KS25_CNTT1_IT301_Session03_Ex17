"""So sánh sinh mã đệ quy với itertools.product rồi lọc."""

import itertools
import platform
import sys
import timeit

from sinh_ma import clean_chars, generate_codes


def product_codes(chars, length):
    chars = clean_chars(chars)
    candidates = itertools.product(chars, repeat=length)
    codes = [
        "".join(code)
        for code in candidates
        if all(left != right for left, right in zip(code, code[1:]))
    ]
    return codes


def benchmark():
    chars = "0123456789"
    clean = clean_chars(chars)
    print(f"Python: {platform.python_version()} ({sys.executable})")
    print(f"Máy đo: {platform.platform()} / {platform.machine()}")
    print("L | Số mã | Giống nhau? | Đệ quy (giây) | product + lọc (giây) | Bộ product xét")

    for length in (3, 4, 5):
        recursive = generate_codes(chars, length)
        product = product_codes(chars, length)
        assert recursive == product

        recursive_time = min(timeit.repeat(
            lambda: generate_codes(chars, length), number=1, repeat=3
        ))
        product_time = min(timeit.repeat(
            lambda: product_codes(chars, length), number=1, repeat=3
        ))
        print(
            f"{length} | {len(recursive)} | Có | {recursive_time:.6f} | "
            f"{product_time:.6f} | {len(clean) ** length}"
        )


if __name__ == "__main__":
    benchmark()
