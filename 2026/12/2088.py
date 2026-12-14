from functools import cache

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        # for memoization 
        @cache
        def dfs(r, c, direction):

            # base case- out of bounds or barren cell
            if r < 0 or r >= m or c < 0 or c >= n:
                return 0

            if grid[r][c] == 0:
                return 0

            # explore three neighboring cells (down for upright; up for inverse)
            left = dfs(r + direction, c - 1, direction)
            middle = dfs(r + direction, c, direction)
            right = dfs(r + direction, c + 1, direction)

            return 1 + min(left, middle, right)

        count = 0

        # intuition: at each valid cell you are asking what is the largest pyramid you can build with this as my tip (expanding downwards)
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:

                    # regular pyramid
                    count += dfs(i, j, 1) - 1

                    # inverse pyramid
                    count += dfs(i, j, -1) - 1

        return count
