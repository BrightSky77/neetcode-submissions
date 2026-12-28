class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        output = []
        cur = []
        n = len(candidates)

        def dfs(start,target):
            if target == 0:
                output.append(cur.copy())
                return
            if start >= n:
                return
            for i in range(start,n):
                if target-candidates[i] >= 0:
                    if i > start and candidates[i-1] == candidates[i]:
                        continue
                    cur.append(candidates[i])
                    dfs(i+1,target-candidates[i])
                    cur.pop()
                else:
                    return
        dfs(0,target)
        return output
                






