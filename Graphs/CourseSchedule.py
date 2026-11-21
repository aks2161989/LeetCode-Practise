class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        preMap = {i:[] for i in range(numCourses)}

        for course, prereq in prerequisites:
            preMap[course].append(prereq)

        visiting = set()

        def dfs(course):

            if course in visiting:
                return False

            if preMap[course] == []:
                return True

            visiting.add(course)

            for prereq in preMap[course]:
                if not dfs(prereq):
                    return False

            visiting.remove(course)

            preMap[course] = []

            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return False

        return True

if __name__ == "__main__":
    sol = Solution()
    print(sol.canFinish(numCourses = 2, prerequisites = [[1,0]]))