class Solution:
    def canJump(self, nums: list[int]) -> bool:

        n = len(nums)
        max_reach = 0

        for i in range(n):

            if i > max_reach:
                return False

            max_reach = max(max_reach, i + nums[i])
        
        return True

if __name__ == "__main__":
    sol = Solution()
    print(sol.canJump([2,3,1,1,4]))