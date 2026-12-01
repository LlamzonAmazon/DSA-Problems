class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        ans, l = 0, 0
        lowest = ans
        
        for r in range(1, len(prices)):

            if prices[r] < prices[l]:
                l = r
            else:
                ans = max(ans, prices[r] - prices[l])

        return ans
