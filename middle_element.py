"""Solution for the CodeRun task 'Средний элемент'."""


def middle_element(a: int, b: int, c: int) -> int:
    """Return the middle value among three integers."""
    return sorted((a, b, c))[1]


def main() -> None:
    """Read three integers from stdin and print their middle value."""
    a, b, c = map(int, input().split())
    print(middle_element(a, b, c))


if __name__ == "__main__":
    main()
