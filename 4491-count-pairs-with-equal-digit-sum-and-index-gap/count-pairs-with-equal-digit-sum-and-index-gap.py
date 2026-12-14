class Solution:
    def countPairs(self, nums: List[int], d: int) -> int:
        def sumo(num):
            num=list(str(num))
            return sum(int(i) for i in num)
        dic={}
        ans=0
        for i in range(len(nums)):
            if i-d>=0:
                old=sumo(nums[i-d])
                dic[old]=dic.get(old,0)+1
            curr=sumo(nums[i])
            ans+=dic.get(curr,0)
        return ans