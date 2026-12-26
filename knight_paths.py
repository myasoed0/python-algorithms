"""Solution for the CodeRun task 'Ход конём'."""


def count_knight_paths(n: int, m: int) -> int:
    """Count monotone knight paths from the top-left to bottom-right cell.

    The knight may move two rows down and one column right, or one row down
    and two columns right. Board dimensions must be positive integers.
    """
    if n <= 0 or m <= 0:
        raise ValueError("Board dimensions must be positive integers")

    dp = [[0] * m for _ in range(n)]
    dp[0][0] = 1

    for i in range(n):
        for j in range(m):
            if i + 2 < n and j + 1 < m:
                dp[i + 2][j + 1] += dp[i][j]

            if i + 1 < n and j + 2 < m:
                dp[i + 1][j + 2] += dp[i][j]

    return dp[n - 1][m - 1]


def main() -> None:
    """Read board dimensions from stdin and print the number of paths."""
    n, m = map(int, input().split())
    print(count_knight_paths(n, m))


if __name__ == "__main__":
    main()
