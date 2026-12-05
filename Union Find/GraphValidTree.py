from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n-1:
            return False

        parent = [i for i in range(n)]

        size = [1] * n

        def find(node):
            if parent[node] != node:
                parent[node] = find(parent[node])

            return parent[node]

        def union(node1, node2):

            root1 = find(node1)
            root2 = find(node2)


            if root1 == root2:
                return False

            if size[root1] < size[root2]:

                parent[root1] = root2
                size[root2] += size[root1]

            else:
                parent[root2] = root1
                size[root1] += size[root2]

            return True

        for u,v in edges:

            if not union(u, v):
                return False

        return True

if __name__ == "__main__":
    sol = Solution()
    print(sol.validTree(n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]))