class Solution:
    def threeConsecutiveOdds(self, arr: List[int]) -> bool:
        if len(arr)<3:
            return False
        arr[0]= arr[0]%2
        arr[1] = arr[1]%2
        for i in range(2, len(arr)):
            arr[i] = arr[i]%2
            if arr[i] and arr[i-1] and arr[i-2]:
               return True
        return False