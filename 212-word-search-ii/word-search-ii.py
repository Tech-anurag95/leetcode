from collections import defaultdict,Counter

class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        ans=[]
        m=len(board)
        n=len(board[0])
        dic=defaultdict(list)
        freq=Counter()

        for i in range(m):
            for j in range(n):
                dic[board[i][j]].append((i,j))
                freq[board[i][j]]+=1

        def check(x,y,word,num,visited):
            if x<0 or x>=m or y<0 or y>=n:
                return False
            if (x,y) in visited:
                return False
            if board[x][y]!=word[num]:
                return False
            if num==len(word)-1:
                return True

            visited.add((x,y))

            if (check(x+1,y,word,num+1,visited) or
                check(x-1,y,word,num+1,visited) or
                check(x,y+1,word,num+1,visited) or
                check(x,y-1,word,num+1,visited)):
                visited.remove((x,y))
                return True

            visited.remove((x,y))
            return False

        seen=set()

        for word in words:
            if word in seen:
                continue
            seen.add(word)

            if len(word)>m*n:
                continue

            wordfreq=Counter(word)
            if any(wordfreq[ch]>freq[ch] for ch in wordfreq):
                continue

            if word[0] not in dic:
                continue

            if freq[word[0]]>freq[word[-1]]:
                word=word[::-1]

            for x,y in dic[word[0]]:
                visited=set()
                if check(x,y,word,0,visited):
                    ans.append(word if word in words else word[::-1])
                    break

        return ans