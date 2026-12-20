# First-to-Pass Even-Square Sum

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/m1651/makefun-even-square-sum-dec20/rank.svg?utm_source=github&utm_medium=readme)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/m1651/makefun-even-square-sum-dec20/reward.svg?utm_source=github&utm_medium=readme)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 program (`main.py`) that reads one line of space-separated
integers from `/input/<id>.in` and writes the sum of the squares of the
even integers to `/output/<id>.out` as a single decimal integer.

## Approach

- Read the input file as bytes and split on whitespace, so any layout
  variation (extra spaces, missing final newline) is tolerated.
- Decide parity from each token's last digit byte, so odd integers —
  including ones with up to 1,000 digits — are skipped without a
  big-integer conversion.
- Convert only the even tokens with `int()` and accumulate their squares
  using Python's exact arbitrary-precision integers, so values far
  beyond 64 bits (and negative evens, whose squares are positive) are
  handled exactly. Zero contributes 0; a line with no even integer
  answers 0.
- Cache the squares of long tokens, since a test may repeat the same
  large value thousands of times.

This keeps the largest inputs (500,000 integers, up to 5 MB) comfortably
inside the time limit.
