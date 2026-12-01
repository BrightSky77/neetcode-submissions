from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        charSet = set(s)
        max_cnt = 0
        for char in charSet:
            l = 0
            cnt = 0
            for r in range(len(s)):
                if s[r] == char:
                    cnt += 1
                while (r-l+1) - cnt > k:
                    if s[l] == char:
                        cnt -= 1
                    l += 1
                max_cnt = max(max_cnt,r-l+1)
        return max_cnt
                




        

                 


        