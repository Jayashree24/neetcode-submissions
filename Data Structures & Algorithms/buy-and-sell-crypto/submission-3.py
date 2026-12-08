class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy = prices[0]
        maxP = 0
        for i in range(1, len(prices)):
            sell = prices[i] - minBuy
            maxP = max(maxP, sell)
            minBuy = min(minBuy, prices[i])
        return maxP




        