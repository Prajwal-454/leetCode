class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        n=len(nums)
        single=nums[0]
        for i in range(n-1):
            single=single^nums[i+1]
        return single