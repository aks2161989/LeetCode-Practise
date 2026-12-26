class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        remaining = 0
        start_row, start_col = 0, 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] != -1:
                    remaining += 1

                if grid[r][c] == 1:
                    start_row, start_col = r, c

        def dfs(row, col, remaining):

            if (
                row < 0 or row >= rows or
                col < 0 or col >= cols or
                grid[row][col] == -1
            ):
                return 0

            if grid[row][col] == 2:
                return 1 if remaining == 1 else 0

            original = grid[row][col]
            grid[row][col] = -1

            paths = (
                dfs(row+1, col, remaining - 1) +
                dfs(row-1, col, remaining - 1) +
                dfs(row, col + 1, remaining - 1) +
                dfs(row, col - 1, remaining - 1)
            )

            grid[row][col] = original

            return paths
        
        return dfs(start_row, start_col, remaining)

if __name__ == "__main__":
    sol = Solution()
    print(sol.uniquePathsIII(grid = [[1,0,0,0],[0,0,0,0],[0,0,2,-1]]))
