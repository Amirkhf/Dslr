import sys


def error(message: str) -> None:
    print(message, file=sys.stderr)
    sys.exit(1)