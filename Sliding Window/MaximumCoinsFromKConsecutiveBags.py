from typing import List


class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:

        coins.sort()

        def sliding_window(segments):

            n = len(segments)
            j = 0
            total = 0
            max_coins = 0

            for i in range(n):

                window_start = segments[i][0]
                window_end = window_start + k - 1

                while j < n and segments[j][0] <= window_end:

                    l, r, c = segments[j]
                    total += (r - l + 1) * c
                    j += 1

                last_l, last_r, last_c = segments[j-1]
                excess = max(0, last_r - window_end) * last_c
                current_coins = total - excess
                max_coins = max(max_coins, current_coins)

                l, r, c = segments[i]
                total -= (r - l + 1) * c

            return max_coins

        forward_max = sliding_window(coins)
        reflected = [[-r, -l, c] for l, r, c in reversed(coins)]
        backward_max = sliding_window(reflected)

        return max(forward_max, backward_max)

if __name__ == "__main__":
    sol = Solution()
    print(sol.maximumCoins(coins = [[8,10,1],[1,3,2],[5,6,4]], k = 4))