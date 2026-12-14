class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_downward(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            dp = [[0] * n for _ in range(m)]
            total = 0

            for r in range(m - 1, -1, -1):
                for c in range(n):
                    if mat[r][c] == 0:
                        continue
                    if r == m - 1 or c == 0 or c == n - 1:
                        dp[r][c] = 1
                    else:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1],
                        )
                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        pyramids = count_downward(grid)
        inverse_pyramids = count_downward(grid[::-1])
        return pyramids + inverse_pyramids