class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for b in s:

            if stack and (
                (b == "]" and stack[-1] == "[") or
                (b == ")" and stack[-1] == "(") or
                (b == "}" and stack[-1] == "{")
            ):
                stack.pop()
            elif b in "])}":
                return False
            else:
                stack.append(b)
        print(stack)
        return len(stack) == 0

"""

[(]
"""