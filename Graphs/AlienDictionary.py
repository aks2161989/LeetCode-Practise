from collections import deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        adj = {c:set() for word in words for c in word}

        indegree = {c:0 for c in adj}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]

            if len(w1) > len(w2) and w1.startswith(w2):
                return ""

            for c1, c2 in zip(w1, w2):

                if c1 != c2:

                    if c2 not in adj[c1]:
                        adj[c1].add(c2)
                        indegree[c2] += 1

                    break

        queue = deque(
            c for c in indegree if indegree[c] == 0 
        )

        result = []

        while queue:
            char = queue.popleft()

            result.append(char)

            for neighbor in adj[char]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)


        if len(result) != len(adj):
            return ""

        return "".join(result)

if __name__ == "__main__":
    sol = Solution()
    print (sol.foreignDictionary(["z","o"]))
