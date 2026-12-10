class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        right = 0
        buy = prices[0]

        while right < len(prices):
            buy = min(buy, prices[right])
            max_profit = max(max_profit, prices[right] - buy)
            right += 1

        return max_profit