class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        kitna=len(set(s))
        required=kitna-k
        dic={}
        for num in s:
            dic[num]=dic.get(num,0)+1
        ans=dict(sorted(dic.items(),key=lambda x:x[1]))
        count=0
        for num in ans:
            if required>0:
                count+=ans[num]
                required-=1
            else:
                break
        return count