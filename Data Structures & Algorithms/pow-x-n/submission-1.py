class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        if x == 0:
            return 0
        if n > 0:
            r = self.myPow(x, n // 2) 
            if n % 2 == 1:
                return r * r * x
            return r * r
        if n < 0:
            r = self.myPow(x, abs(n) // 2)
            if abs(n) % 2 == 1:
                return 1 / (r * r * x)
            return 1 / (r * r)