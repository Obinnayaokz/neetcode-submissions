class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for paren in s:
            if paren in "([{":
                stack.append(paren)
            elif paren == ")":
                if not stack or stack.pop() != "(":
                    return False
            elif paren == "]":
                if not stack or stack.pop() != "[":
                    return False
            elif paren == "}":
                if not stack or stack.pop() != "{":
                    return False
        return not stack