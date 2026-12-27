class Solution:
    def isValid(self, s: str) -> bool:
        close_open_bracket = {")":"(", "}":"{", "]":"["}
        stack = []

        for brak in s:
            if stack and brak in close_open_bracket:
                last_open = stack.pop()
                if not close_open_bracket[brak] == last_open:
                    return False

            else:
                stack.append(brak)
        
        return False if stack else True