class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}
        def dp(i, op):
            if (i, op) in memo:
                return memo[(i, op)]
            if i >= len(s):
                if op == 0:
                    return True
                return False
            memo[(i, op)] = False
            c = s[i]
            if c == '(':
                memo[(i, op)] = dp(i + 1, op + 1)
            elif c == ')': 
                if op > 0:
                    memo[(i, op)] = dp(i + 1, op - 1)
            else:
                memo[(i, op)] = dp(i + 1, op) or dp(i + 1, op + 1)
                if op > 0:
                    memo[(i, op)] = memo[(i, op)] or dp(i + 1, op - 1)
            return memo[(i, op)]
        return dp(0, 0)
