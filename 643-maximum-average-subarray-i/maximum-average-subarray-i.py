class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
       win_sum=sum(nums[:k])
       n=len(nums)
       total=win_sum
       for i in range(k,n):
    
        win_sum=win_sum-nums[i-k]+nums[i]
        total=max(total,win_sum)
       return total/k