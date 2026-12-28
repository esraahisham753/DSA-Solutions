# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

from collections import deque
from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[False] * n for _ in range(m)]
        islands = 0

        def inBoundaries(row, col):
            return row >= 0 and row < m and col >= 0 and col < n

        def valid(row, col):
            return inBoundaries(row, col) and not visited[row][col] and grid[row][col] == "1" 

        for row in range(m):
            for col in range(n):
                if grid[row][col] == "0" or visited[row][col]:
                    continue
                
                queue = deque()
                queue.append([row, col])
                visited[row][col] = True

                while queue:
                    r, c = queue.popleft()

                    if valid(r - 1, c):
                        queue.append([r - 1, c])
                        visited[r - 1][c] = True
                    
                    if valid(r + 1, c):
                        queue.append([r + 1, c])
                        visited[r + 1][c] = True
                    
                    if valid(r, c - 1):
                        queue.append([r, c - 1])
                        visited[r][c - 1] = True
                    
                    if valid(r, c + 1):
                        queue.append([r, c + 1])
                        visited[r][c + 1] = True
                
                islands += 1

        return islands    