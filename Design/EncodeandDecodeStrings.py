from typing import List


class Solution:

    def encode(self, strs: List[str]) -> str:
        
        encoded = []

        for s in strs:
            length = len(s)
            encoded.append(str(length) + '#' + s)

        return "".join(encoded)

    def decode(self, s: str) -> List[str]:

        result = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != '#':
                j += 1

            length = int(s[i:j])
            start = j + 1
            end = start + length
            result.append(s[start:end])
            i = end

        return result

if __name__ == "__main__":
    sol = Solution()
    encoded = sol.encode(strs = ["Hello","World"])
    print(encoded)
    print(sol.decode(encoded))
