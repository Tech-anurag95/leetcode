class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        a=len(intervals)
        covered=set()
        for i in range(len(intervals)):
            for j in range(len(intervals)):
                if i!=j:
                    if intervals[j][0]<=intervals[i][0] and intervals[i][1]<=intervals[j][1]:
                        covered.add(i)
        return a-len(covered)