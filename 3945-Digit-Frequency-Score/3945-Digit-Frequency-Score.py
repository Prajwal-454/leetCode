class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        total = 0
        for dig in str(n):
            total += int(dig)
        return total