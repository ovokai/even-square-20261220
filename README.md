# First-to-Pass Even-Square Sum

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ovokai/even-square-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/ovokai/even-square-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Python 3.13 program (standard library only, zero dependencies) that reads the
single `<id>.in` file from `MAKEFUN_INPUT_DIR` (default `/input`) — one line
of space-separated decimal integers — and writes the sum of the squares of
the even integers plus a line feed to `<id>.out` in `MAKEFUN_OUTPUT_DIR`
(default `/output`).

## Approach

Parity is read from each token's last byte before any conversion: ASCII
`0` is 48 (even), so an even integer's last digit byte is even and an odd
one's is odd. Odd tokens — including 1000-digit ones — are never passed to
`int()` at all. Even tokens are converted exactly with Python's big
integers, squared, and summed, so negatives, zero, and integers far beyond
64 bits are all exact. Splitting on arbitrary whitespace also tolerates a
missing final line feed.

## Benchmark (two approaches compared locally, best of 3)

Synthetic worst-case-shaped inputs, Python 3.12 on the build machine:

| Case | Naive `int()` on every token | Last-digit parity pre-filter (shipped) |
|---|---|---|
| 500,000 ints in [-999999, 999999] (3.69 MB) | 0.075 s | 0.064 s |
| 4,000 ints of 100–1000 digits + 100,000 small (3.24 MB) | 0.041 s | 0.032 s |
| 250,000 all-odd incl. 1,000 huge odds (2.38 MB) | 0.042 s | 0.041 s |

Both approaches were verified against brute force on small cases
(negatives, zero, no evens, 1000-digit evens) and against each other on the
large synthetic inputs; the parity pre-filter was equal or faster in every
case, so it is the shipped implementation. All cases run far inside the
5 s / 2 s per-test limits.
