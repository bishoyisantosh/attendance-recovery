"""Attended classes, total classes, target percent.

Run python app.py --demo or python app.py < input.txt
Example input:
14 20 75
"""
import sys


EXAMPLE = "14 20 75"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    present, total, target = map(int, words)
    require(0 <= present <= total and total > 0 and 0 <= target <= 100)
    gap = total*target - 100*present
    if gap > 0 and target == 100:
        print("Exact 100% is unreachable with past absences.")
    else:
        print("Required:", 0 if gap <= 0 else (gap+99-target)//(100-target))


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
