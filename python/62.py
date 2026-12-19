class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        INF = float('inf')

        dp = [[0] * m for i in range(n)]

        dp[-1][-1] = 1
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                if i < n - 1:
                  dp[i][j] += dp[i + 1][j]
                if j < m - 1:
                    dp[i][j] += dp[i][j + 1]


        return dp[0][0]
