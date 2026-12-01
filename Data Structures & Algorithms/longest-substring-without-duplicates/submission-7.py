class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        n = len(s)
        l = 0
        max_length = 0
        for r in range(n):
            if s[r] in charSet:
                while s[r] in charSet:
                    charSet.remove(s[l])
                    l += 1

            charSet.add(s[r])
            max_length= max(max_length, r-l+1)
        return max_length 

        

            
                      


