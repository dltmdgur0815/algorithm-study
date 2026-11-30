def min_cost_path(grid):
    if not grid or not grid[0]:
        raise ValueError('grid must not be empty')
    rows = len(grid)
    cols = len(grid[0])
    for row in grid:
        if len(row) != cols:
            raise ValueError('rows must have the same length')

    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = grid[0][0]
    for row in range(1, rows):
        dp[row][0] = dp[row - 1][0] + grid[row][0]
    for col in range(1, cols):
        dp[0][col] = dp[0][col - 1] + grid[0][col]
    for row in range(1, rows):
        for col in range(1, cols):
            dp[row][col] = min(dp[row - 1][col], dp[row][col - 1]) + grid[row][col]

    path = []
    row = rows - 1
    col = cols - 1
    while True:
        path.append((row, col))
        if row == 0 and col == 0:
            break
        if row == 0:
            col -= 1
        elif col == 0:
            row -= 1
        elif dp[row - 1][col] <= dp[row][col - 1]:
            row -= 1
        else:
            col -= 1
    path.reverse()
    return dp[-1][-1], path, dp
