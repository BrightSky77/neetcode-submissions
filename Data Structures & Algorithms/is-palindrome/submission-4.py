class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(c.lower() for c in s if c.isalnum())
        mid = len(s)//2

        def expand(l,r):
            while l>=0 and r<len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if l ==-1 and r == len(s):
                return True
            else:
                return False

        if expand(mid,mid) or expand(mid-1,mid):
            return True
        else:
            return False
        

        



