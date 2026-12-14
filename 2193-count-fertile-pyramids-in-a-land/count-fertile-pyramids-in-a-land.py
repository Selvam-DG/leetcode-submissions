class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0

        dp = [row[:] for row in grid]

        # Count normal pyramids
        for r in range(m - 2, -1, -1):
            for c in range(1, n - 1):
                if grid[r][c] == 1:
                    dp[r][c] = 1 + min(
                        dp[r + 1][c - 1],
                        dp[r + 1][c],
                        dp[r + 1][c + 1]
                    )

                    ans += dp[r][c] - 1

        # Reset DP
        dp = [row[:] for row in grid]

        # Count inverse pyramids
        for r in range(1, m):
            for c in range(1, n - 1):
                if grid[r][c] == 1:
                    dp[r][c] = 1 + min(
                        dp[r - 1][c - 1],
                        dp[r - 1][c],
                        dp[r - 1][c + 1]
                    )

                    ans += dp[r][c] - 1

        return ans