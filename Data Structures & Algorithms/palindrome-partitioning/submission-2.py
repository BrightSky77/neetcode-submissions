class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, part = [], []

        def dfs(s,i,j):
            if j == len(s):
                if i ==j:
                    res.append(part.copy())
                return
            if isPali(s,i,j):
                part.append(s[i:j+1])
                dfs(s,j+1,j+1)
                part.pop()
            dfs(s,i,j+1)

        def isPali(s,l,r):
            while l < r:
                if s[l] == s[r]:
                    l += 1
                    r -= 1
                else:
                    return False
            return True 
        dfs(s,0,0)
        return res
        