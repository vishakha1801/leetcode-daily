class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        # find rectangles once you cannot expand return co-ordinates
        # very similar to dfs islands question

        def dfs(i: int, j: int) -> tuple[int, int]:
            if i < 0 or i >= n or j < 0 or j >= m or land[i][j] == 0:
                return (-1, -1)

            # mark as visited
            land[i][j] = 0

            # explore downwards and rightwards
            down_i, _ = dfs(i + 1, j)
            _, right_j = dfs(i, j + 1)

            # find the bottom right coordinates
            return max(i, down_i), max(j, right_j)

        # rows and cols
        n = len(land)
        m = len(land[0])

        result = []

        for i in range(n):
            for j in range(m):
                # if landed on a farmland, dfs to explore neighbors
                if land[i][j] == 1:
                    new_i, new_j = dfs(i, j)
                    result.append([i, j, new_i, new_j])

        return result
