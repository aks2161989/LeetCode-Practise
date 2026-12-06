from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        parent = list(range(n))

        size = [1] * n

        components = n

        def find(x):

            if parent[x] != x:

                parent[x] = find(parent[x])

            return parent[x]

        def union(u, v):

            root_u = find(u)
            root_v = find(v)


            if root_u == root_v:
                return False

            if size[root_u] < size[root_v]:

                parent[root_u] = root_v

                size[root_v] += size[root_u]

            else:
                parent[root_v] = root_u

                size[root_u] += size[root_v]

            return True

        for u,v in edges:

            if union(u,v):
                components -= 1

        return components

if __name__ == "__main__":
    sol = Solution()
    print(sol.countComponents(n = 5, edges = [[0,1],[1,2],[3,4]]))