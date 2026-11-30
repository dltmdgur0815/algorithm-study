def lcs(first, second, ignore_case=False):
    if ignore_case:
        first = first.lower()
        second = second.lower()

    rows = len(first)
    cols = len(second)
    dp = [[0] * (cols + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for col in range(1, cols + 1):
            if first[row - 1] == second[col - 1]:
                dp[row][col] = dp[row - 1][col - 1] + 1
            else:
                dp[row][col] = max(dp[row - 1][col], dp[row][col - 1])

    result = []
    row = rows
    col = cols
    while row > 0 and col > 0:
        if first[row - 1] == second[col - 1]:
            result.append(first[row - 1])
            row -= 1
            col -= 1
        elif dp[row - 1][col] >= dp[row][col - 1]:
            row -= 1
        else:
            col -= 1
    result.reverse()
    return ''.join(result), dp
