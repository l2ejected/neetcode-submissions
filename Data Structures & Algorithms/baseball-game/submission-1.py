class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for s in operations:
            if s == "+":
                second = stack.pop()
                first = stack[-1]
                third = first + second
                stack.append(second)
                stack.append(third)
            elif s == "C":
                stack.pop()
            elif s == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(s))
        res = 0
        for s in stack:
            res += s
        return res