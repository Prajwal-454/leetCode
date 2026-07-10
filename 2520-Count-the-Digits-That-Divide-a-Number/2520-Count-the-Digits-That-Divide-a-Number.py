class Solution:
    def countDigits(self, num: int) -> int:
        cout = 0
        numStr = str(num)
        for val in set(numStr):
            if num%int(val) == 0:
                cout += numStr.count(val)
        return cout