class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        path = []
        result = []

        def dfs(start):
            if len(path) == k:
                result.append(path.copy())
                return

            if k - len(path) > n - start + 1:
                return
            
            # choose
            path.append(start)

            # explore
            dfs(start + 1)

            # unchoose
            path.pop()

            # explore not adding this num
            dfs(start + 1)
        
        dfs(1)

        return result