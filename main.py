"""Late-work excuse entry for make.fun (Python standard library only).

Writes exactly one line to /output/entry.txt, falling back to
./entry.txt, and prints that same line. The line is 137 of the
140 allowed characters and is self-checked before writing.
"""

import os

LINE = (
    "My toddler hid one shoe in the toilet, one in the fridge. "
    "I came at 9:17 in one sneaker and a snow boot; "
    "the boot looked more employable."
)
CAP = 140
EXPECTED_LEN = 137


def main() -> None:
    assert len(LINE) == EXPECTED_LEN, f"line is {len(LINE)}, expected {EXPECTED_LEN}"
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
