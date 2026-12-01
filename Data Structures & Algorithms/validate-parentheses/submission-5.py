class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {')':'(', '}':'{', ']':'['}

        for pt in s:
            if pt in closeToOpen:
                if stack and stack[-1] == closeToOpen[pt]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(pt)
        
        return stack == []

       