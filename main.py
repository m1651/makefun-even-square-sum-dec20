"""Sum of squares of the even integers in a line of integers.

The grader places the test line in /input/<id>.in (the only file in
/input) and reads the answer from /output/<id>.out. Standard input is
closed and standard output is not read.

Approach: read the whole input as bytes and split on whitespace.
Parity is decided from the last digit byte alone -- the ASCII codes
for '0'..'9' are 48..57, so an even digit is an even byte -- and odd
tokens are skipped without ever converting them to integers, which
matters when a token has up to 1,000 digits. Only even tokens go
through int(), are squared with Python's exact big integers, and are
added to the total, which is written as a plain decimal integer
followed by a line feed.

Two summation paths, chosen by sampling the first tokens: when the
sample shows the even values repeat heavily (a test may draw hundreds
of thousands of integers from a handful of distinct values), squares
are cached by token so each distinct value is converted and squared
once. Otherwise caching would only add a dictionary lookup and insert
per token, so the sum runs as a generator through map(int, ...),
letting the C implementations of map and sum drive the loop.
"""

import os
import sys

# Tokens are at most 1,000 digits and the answer at most ~2,006, both
# under Python's default 4,300-digit conversion limit; raise it anyway
# so conversion can never be the thing that fails.
sys.set_int_max_str_digits(100000)

SAMPLE_TOKENS = 4096


def pick_input_name():
    """The single .in file in /input, chosen deterministically.

    The grader guarantees exactly one file, but sorting keeps the
    choice identical across runs if anything else is ever present,
    and a missing or empty /input ends quietly instead of crashing.
    """
    try:
        names = sorted(os.listdir("/input"))
    except OSError:
        return None
    files = [n for n in names if os.path.isfile(os.path.join("/input", n))]
    if not files:
        return None
    return next((n for n in files if n.endswith(".in")), files[0])


def even_square_sum(tokens):
    sample_evens = [t for t in tokens[:SAMPLE_TOKENS] if not t[-1] & 1]
    if len(sample_evens) >= 64 and len(set(sample_evens)) * 2 < len(sample_evens):
        # Repeat-heavy: cache each distinct even token's square.
        total = 0
        cache = {}
        get = cache.get
        for token in tokens:
            if token[-1] & 1:
                continue  # odd: last digit is 1, 3, 5, 7 or 9
            square = get(token)
            if square is None:  # note: the square of 0 is 0, not None
                value = int(token)
                square = value * value
                cache[token] = square
            total += square
        return total
    # Mostly distinct: no cache, just convert and sum the evens.
    return sum(v * v for v in map(int, (t for t in tokens if not t[-1] & 1)))


def main():
    name = pick_input_name()
    if name is None:
        return
    test_id = name[:-3] if name.endswith(".in") else name

    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()

    total = even_square_sum(data.split())

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", test_id + ".out"), "wb") as f:
        f.write(str(total).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
