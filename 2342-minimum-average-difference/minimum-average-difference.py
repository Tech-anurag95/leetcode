class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total=sum(nums)
        curr=0
        n=len(nums)
        ans=float("inf")
        idx=0
        for i in range(n):
            curr+=nums[i]
            avg=abs((curr//(i+1))-((total-curr)//(n-i-1) if n-i-1>0 else 0))
            if avg<ans:
                ans=avg
                idx=i
        return idx