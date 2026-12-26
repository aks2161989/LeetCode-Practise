class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:

        intervals.sort(key = lambda interval: interval[0])
        merged = [intervals[0]]

        for i in range(1, len(intervals)):

            current_start, current_end = intervals[i]
            last_end = merged[-1][1]

            if current_start <= last_end:
                merged[-1][1] = max(current_end, last_end)

            else:
                merged.append(intervals[i])

        return merged

if __name__ == "__main__":
    sol = Solution()
    print(sol.merge(intervals = [[1,3],[2,6],[8,10],[15,18]]))
