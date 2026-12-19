class Solution(object):
    def maxProfit(self, prices):

        min_value = prices[0]
        max_value = 0
        for i in range(1,len(prices)):
            if min_value > prices[i]:
                min_value = prices[i]
            else:
                profit = prices[i] - min_value
                max_value = max(max_value, profit)
        return max_value