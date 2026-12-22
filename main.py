"""Even Squares, Exact -- sum of squares of the even integers.

Reads the single input file in /input (one line of space
separated integers, each up to 1,000 digits) and writes the
exact sum of the squares of the even ones to the matching
/output/<id>.out file.

Odd tokens are skipped by their last digit before any integer
conversion: an ASCII digit's byte value has the same parity
as the digit itself ('0' is 48), so token[-1] % 2 == 0 is the
evenness test. That keeps thousand-digit odd integers out of
the big-int machinery entirely. Even tokens go through
Python's exact integers, so squares of any size stay exact.
Revised after local checks with negative evens, zero, all-odd
input and a 1,000-digit even token; re-verified 2026-12-22
against an exact big-integer reference.
"""

import os


def main() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        tokens = f.read().split()
    total = sum(int(t) ** 2 for t in tokens
                if t.lstrip(b"+-").isdigit() and t[-1] % 2 == 0)
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-2] + "out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
