class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        num = 0
        for i in range(1, len(digits) + 1):
            num += digits[-i] * 10 ** (i - 1)
        num += 1
        res = []
        while num > 0:
            res.append(num % 10)
            num //= 10
        return res[::-1]
        