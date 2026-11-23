class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {"+", "-", "*", "/"}
        stack = []
        for token in tokens:
            if token not in operands:
                stack.append(int(token))
            else:
                res = 0
                b = stack.pop()
                a = stack.pop()
                if token == "+":
                    # print(a, "+", b)
                    res = a + b
                elif token == "-":
                    # print(a, "-", b)
                    res = a - b
                elif token == "*":
                    # print(a, "*", b)
                    res = a * b
                else:
                    # print(a, "/", b)
                    res = int(a / b)
                stack.append(res)
            # if stack:
                # print(stack)
        return stack.pop()
        