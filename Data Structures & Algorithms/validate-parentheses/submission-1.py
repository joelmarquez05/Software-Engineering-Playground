class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        required_brackets = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        
        for bracket in s:
            if bracket == "(" or bracket == "[" or bracket =="{":
                stack.append(bracket)
            else:
                if not stack or stack[-1] != required_brackets[bracket]:
                    return False
                stack.pop()
        return not stack
        