"""One sneaker, one snow boot; the boot looked more employable (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line
(137 of 140 characters, self-checked before submit).
"""
import os

LINE = 'My toddler hid one shoe in the toilet, one in the fridge. I came at 9:17 in one sneaker and a snow boot; the boot looked more employable.'
CAP = 140


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
