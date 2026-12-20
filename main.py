"""First-to-Pass Even-Square Sum (make.fun).

Reads the single <id>.in file in the input directory (MAKEFUN_INPUT_DIR,
default /input): one line of space-separated decimal integers. Writes the
sum of the squares of the even integers, plus a line feed, to
<id>.out in the output directory (MAKEFUN_OUTPUT_DIR, default /output).

Parity is read from each token's last byte: ASCII '0' is 48 (even), so an
even integer's last digit byte is even and an odd one's is odd. Odd tokens
-- including 1000-digit ones -- are therefore never converted with int().
Even tokens are converted exactly with Python's big integers and squared.
"""

import os
import sys


def solve(data: bytes) -> int:
    total = 0
    for tok in data.split():
        if tok[-1] & 1 == 0:
            n = int(tok)
            total += n * n
    return total


def main() -> None:
    # Inputs are at most 1000 digits and the answer at most ~2006 digits,
    # both under the default 4300-digit conversion limit; raise it anyway
    # so conversion can never be the failure mode.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(100000)

    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        names = sorted(os.listdir(in_dir))
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()

    answer = str(solve(data)).encode("ascii") + b"\n"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "wb") as fh:
        fh.write(answer)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
