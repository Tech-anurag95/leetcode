class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        curr=[]
        for num in edges:
            for nums in num:
                curr.append(nums)
        dic={}
        for num in curr:
            dic[num]=dic.get(num,0)+1
        for key,value in dic.items():
            if value==len(edges):
                return key
                