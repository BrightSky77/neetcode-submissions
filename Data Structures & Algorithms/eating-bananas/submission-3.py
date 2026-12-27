class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        ans = -1
        while l<=r:
            mid = (l+r) // 2
            cnt = 0
            for pile in piles:
                if pile % mid == 0:
                    cnt += pile//mid
                else:
                    cnt += pile//mid + 1
            if cnt <= h:
                ans = mid
                r = mid-1
            else:
                l = mid + 1
        return ans
                
                

        