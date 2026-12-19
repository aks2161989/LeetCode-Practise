class Solution:
    '''
    # 2D array solution
    def uniquePaths(self, m: int, n: int) -> int:

        dp = [[1] * n for _ in range(m)]

        for i in range(1, m):
            for j in range(1, n):

                dp[i][j] = dp[i-1][j] + dp[i][j-1]

        return dp[m-1][n-1]
        '''
    def uniquePaths(self, m: int, n: int) -> int:

        rows = max(m, n)
        cols = min(m, n)

        dp = [1] * cols

        for i in range(1, rows):
            for j in range(1, cols):
                dp[j] = dp[j] + dp[j-1]

        return dp[-1]
    
if __name__ == "__main__":
    sol = Solution()
    print(sol.uniquePaths(m = 3, n = 7))