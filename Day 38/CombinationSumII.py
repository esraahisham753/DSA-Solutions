class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        path = []
        result = []
        candidates.sort()

        def dfs(start, remainingTarget):
            if remainingTarget == 0:
                result.append(path.copy())
                return
            
            if remainingTarget < 0 or start == len(candidates):
                return

            # choose
            path.append(candidates[start])

            # explore
            dfs(start + 1, remainingTarget - candidates[start])

            # unchoose
            path.pop()

            # skip
            start += 1

            while start < len(candidates) and candidates[start] == candidates[start - 1]:
                start += 1
            
            dfs(start, remainingTarget)
        
        dfs(0, target)

        return result