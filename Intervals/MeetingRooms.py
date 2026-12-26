
from typing import List


class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        intervals.sort(key=lambda interval: interval.start)

        for i in range(1, len(intervals)):

            prev = intervals[i-1]
            curr = intervals[i]

            if curr.start < prev.end:
                return False

        return True

if __name__ == "__main__":
    sol = Solution()
    e1 = Interval(0, 30)
    e2 = Interval(5, 10)
    e3 = Interval(15,20)
    L1 = [e1, e2, e3]
    print(sol.canAttendMeetings(L1))
