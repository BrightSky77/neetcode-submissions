class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        part = []
        
        def dfs(depth):
            if depth == n:
                res.append(part.copy())
                return
            part.append(nums[depth])
            dfs(depth+1)
            part.pop()
            dfs(depth+1)
        dfs(0)
        return res





        
    
        