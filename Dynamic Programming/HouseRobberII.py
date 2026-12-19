class Solution:
    def rob(self, nums: list[int]) -> int:

        n = len(nums)
        if n == 1:
            return nums[0]

        def rob_linear(start, end):

            prev1 = 0
            prev2 = 0

            for i in range(start, end):

                rob_current = nums[i] + prev2
                rob_prev = prev1
                curr = max(rob_current, rob_prev)
                prev2 = prev1
                prev1 = curr

            return prev1

        case1 = rob_linear(0, n-1)
        case2 = rob_linear(1, n)

        return max(case1, case2)

if __name__ == "__main__":
    
    sol = Solution()
    print(sol.rob([2,3,2]))
