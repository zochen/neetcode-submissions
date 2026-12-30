class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mp = 0
        smallestIndex = 0
        for i in range(len(prices)):
            if prices[i] < prices[smallestIndex]:
                smallestIndex = i
            if (prices[i] - prices[smallestIndex]) > 0 and (prices[i] - prices[smallestIndex]) > mp:
                mp = prices[i] - prices[smallestIndex]

        return mp