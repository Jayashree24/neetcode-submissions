class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in ['(', '{', '[']:
                stack.append(i)
            else:
                if not stack:
                    return False
                pop = stack.pop()
                if pop == "(":
                    if i != ')':
                        return False
                elif pop == "{":
                    if i != '}':
                        return False
                elif pop == '[':
                    if i != ']':
                        return False
        return not stack
        