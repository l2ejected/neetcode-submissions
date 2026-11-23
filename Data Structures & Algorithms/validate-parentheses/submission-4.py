class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for string in s:
            if string == ")":
                if not stack:
                    return False
                popped = stack.pop()
                if popped != "(":
                    return False
            elif string == "}":
                if not stack:
                    return False
                popped = stack.pop()
                if popped != "{":
                    return False
            elif string == "]":
                if not stack:
                    return False
                popped = stack.pop()
                if popped != "[":
                    return False
            else:
                stack.append(string)
        return not stack