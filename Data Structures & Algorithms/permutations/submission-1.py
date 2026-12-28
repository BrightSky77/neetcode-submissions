class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        picked = [False for _ in range(len(nums))]
        n = len(nums)
        res = []
        cur = []
        def backtrack(nums):
            if len(cur) == n:
                res.append(cur.copy())

            for i in range(len(nums)):
                if picked[i] == False:
                    cur.append(nums[i])
                    picked[i] = True
                    backtrack(nums)
                    picked[i] = False
                    cur.pop()
        backtrack(nums)
        return res
                


            

                