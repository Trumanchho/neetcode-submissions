class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for b in s:
            if stack:
                if b == "]" and stack[-1] == "[":
                    stack.pop()
                elif b == ")" and stack[-1] == "(":
                    stack.pop()
                elif b == "}" and stack[-1] == "{":
                    stack.pop()
                else:
                    stack.append(b)
            else:
                stack.append(b)
        print(stack)
        return len(stack) == 0

"""

[(]
"""