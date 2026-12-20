class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort(key=lambda interval: interval[1])
        removals = 0
        prev_end = intervals[0][1]

        for i in range(1, len(intervals)):
            
            start, end = intervals[i]

            if start < prev_end:
                removals += 1

            else:
                prev_end = end

        return removals

if __name__ == "__main__":
    sol = Solution()
    print(sol.eraseOverlapIntervals( [[1,2],[2,3],[3,4],[1,3]])) 
