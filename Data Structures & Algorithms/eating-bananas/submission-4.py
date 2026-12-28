class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        ans = -1
        while l<=r:
            mid = (l+r) // 2
            cnt = 0
            for pile in piles:
                if pile % mid != 0:
                    cnt += pile // mid + 1
                else:
                    cnt += pile //mid
            
            if cnt <= h:
                r = mid - 1
                ans = mid
            else:
                l = mid + 1
        return ans

                

        