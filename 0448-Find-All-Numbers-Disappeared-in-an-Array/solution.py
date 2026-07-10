class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        s2=set(nums)
        s1=set()
        for i in range(1,len(nums)+1):
            s1.add(i)
        return list(s1.difference(s2))
        
        