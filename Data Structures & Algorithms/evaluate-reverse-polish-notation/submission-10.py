class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                add_num = stack.pop()
                stack[-1] = int(stack[-1]) + int(add_num)
            elif t == "-":
                sub_num = stack.pop()
                stack[-1] = int(stack[-1]) - int(sub_num)
            elif t == "*":
                multiply_num = stack.pop()
                stack[-1] = int(stack[-1]) * int(multiply_num)
            elif t == "/":
                div_num = stack.pop()
                stack[-1] = int(int(stack[-1])/ int(div_num))
            else:
                stack.append(int(t))
        return stack[-1]
            