class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        currMax = nums[0]
        currMin = nums[0]

        result = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            tempMax = max(
                num,
                currMax * num,
                currMin * num
            )

            tempMin = min(
                num,
                currMax * num,
                currMin * num
            )

            currMax = tempMax
            currMin = tempMin

            result = max(result, currMax)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProduct([2,3,-2,4]))