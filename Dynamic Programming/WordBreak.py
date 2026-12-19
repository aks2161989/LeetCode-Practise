class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:

        n = len(s)
        wordSet = set(wordDict)
        maxLen = max(len(word) for word in wordDict)
        dp = [False] * (n+1)
        dp[0] = True

        for i in range(1, n+1):
            for j in range(max(0, i-maxLen), i):

                if dp[j] and s[j:i] in wordSet:
                    
                    dp[i] = True
                    break
        return dp[n]

if __name__ == "__main__":
    sol = Solution()
    print(sol.wordBreak(s = "leetcode", wordDict = ["leet","code"]))
