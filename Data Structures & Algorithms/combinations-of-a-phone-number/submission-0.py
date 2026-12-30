from itertools import combinations
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        dialog = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }

        res = []
        cur = []

        def backtracking(digits,idx):
            if idx == len(digits):
                res.append(''.join(cur.copy()))
                return
            for alph in dialog[digits[idx]]:
                cur.append(alph)
                backtracking(digits,idx+1)
                cur.pop()
        backtracking(digits,0)
        return res
        

        # for digit in digits:
        #     letters.append(dialog[digit])

        # for comb in combinations(letters,len(digits)):
        #     res.append(comb)
        
        # return res

















        
