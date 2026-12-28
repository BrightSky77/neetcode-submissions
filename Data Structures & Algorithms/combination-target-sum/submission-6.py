class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        cur = []

        def dfs(start,target):
            if target == 0:
                res.append(cur.copy())
            for k in range(start,len(nums)):
                if target - nums[k] >= 0:
                    cur.append(nums[k])
                    dfs(k,target-nums[k])
                    cur.pop()
                else:
                    return

        dfs(0, target)
        return res



        
        

        #Time complexity(O())
        


        