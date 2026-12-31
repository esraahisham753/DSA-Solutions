# You are given an m x n binary matrix grid. An island is a group of 1's (representing land) connected 4-directionally (horizontal or vertical.) You may assume all four edges of the grid are surrounded by water.

# The area of an island is the number of cells with a value 1 in the island.

# Return the maximum area of an island in grid. If there is no island, return 0.

from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[False] * n for _ in range(m)]
        maxArea = 0

        def isInvalid(row, col):
            return row < 0 or row >= m or col < 0 or col >= n or visited[row][col] or grid[row][col] == 0

        for i in range(m):
            for j in range(n):
                # perform BFS
                if isInvalid(i, j):
                    continue
                
                queue = deque([[i, j]])
                visited[i][j] = True
                area = 1

                while queue:
                    row, col = queue.popleft()

                    if not isInvalid(row - 1, col):
                        queue.append([row - 1, col])
                        visited[row - 1][col] = True
                        area += 1
                    if not isInvalid(row + 1, col):
                        queue.append([row + 1, col])
                        visited[row + 1][col] = True
                        area += 1
                    if not isInvalid(row, col - 1):
                        queue.append([row, col - 1])
                        visited[row][col - 1] = True
                        area += 1
                    if not isInvalid(row, col + 1):
                        queue.append([row, col + 1])
                        visited[row][col + 1] = True
                        area += 1
                
                maxArea = max(maxArea, area)

        return maxArea