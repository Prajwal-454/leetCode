import math
class Solution:
    def gcdSum(self,nums:list[int])->int:
        p,m,a=[],0,0
        for x in nums:
            m=x if x>m else m
            p.append(math.gcd(x,m))
        p.sort()
        i,j=0,len(p)-1
        while i<j:
            a+=math.gcd(p[i],p[j])
            i+=1;j-=1
        return a