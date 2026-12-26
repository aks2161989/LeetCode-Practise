class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        result = []
        start, end = newInterval

        for i, interval in enumerate(intervals):

            if interval[1] < start:
                result.append(interval)

            elif interval[0] > end:
                result.append([start, end])
                result.extend(intervals[i:])
                return result

            else:
                start = min(start, interval[0])
                end = max(end, interval[1])

        result.append([start, end])
        return result

if __name__ == "__main__":
    sol = Solution()
    print(sol.insert(intervals = [[1,3],[6,9]], newInterval = [2,5]))