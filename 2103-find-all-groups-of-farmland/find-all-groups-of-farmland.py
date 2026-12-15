class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def search(x,y):
            if x<0 or y<0 or x>=len(land) or y>=len(land[0]):
                return
            if (x,y) in visited or land[x][y]==0:
                return
            visited.add((x,y))
            curr.append([x,y])
            search(x+1,y)
            search(x-1,y)
            search(x,y+1)
            search(x,y-1)
        ans=[]
        visited=set()
        for i in range(len(land)):
            for j in range(len(land[0])):
                curr=[]
                if (i,j) not in visited and land[i][j]==1:
                    search(i,j)
                    r1,c1=float("inf"),float("inf")
                    r2,c2=float("-inf"),float("-inf")
                    for x in curr:
                        r1=min(r1,x[0])
                        c1=min(c1,x[1])
                        r2=max(r2,x[0])
                        c2=max(c2,x[1])
                    ans.append([r1,c1,r2,c2])
        return ans