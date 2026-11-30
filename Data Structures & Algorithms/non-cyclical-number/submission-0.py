class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        num = n
        while num not in seen:
            seen.add(num)
            tot = 0
            while num > 0:
                tot += (num % 10) ** 2
                num //= 10
            num = tot
            if num == 1:
                return True
        return False