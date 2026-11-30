class Solution:
    def checkValidString(self, s: str) -> bool:
        leftMin, leftMax = 0, 0
        for c in s:
            if c == '(':
                leftMin += 1
                leftMax += 1
            if c == ')':
                if leftMax < 0:
                    return False
                if leftMin < 0:
                    leftMin = 0
                leftMax -= 1
                leftMin -= 1
            if c == '*':
                leftMin -= 1
                leftMax += 1
        if leftMin <= 0 <= leftMax:
            return True
        return False