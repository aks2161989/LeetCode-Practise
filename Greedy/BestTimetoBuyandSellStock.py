class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        min_price = float("inf")
        max_profit = 0

        for price in prices:

            if price < min_price:
                min_price = price

            else:
                profit = price - min_price
                max_profit = max(profit, max_profit)
        
        return max_profit

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit([7,1,5,3,6,4]))