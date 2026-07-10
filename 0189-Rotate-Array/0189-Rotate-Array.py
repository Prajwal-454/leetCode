class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n=len(nums)
        arr=[0]*n
        for i in range(n):
            arr[(i+k)%n]=nums[i]
        for i in range(n):
            nums[i]=arr[i]
        

        