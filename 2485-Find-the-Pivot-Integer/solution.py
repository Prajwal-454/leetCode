class Solution:
    def pivotInteger(self, n: int) -> int:
        m=n*(n+1)/2
        x=int(math.sqrt(m))
        if x*x==int(m):
            return x
        else:
            return -1
