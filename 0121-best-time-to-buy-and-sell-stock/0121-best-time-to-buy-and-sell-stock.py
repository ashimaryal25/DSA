class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_val = prices[0]
        maxProf = 0
        for c in prices:
            if c < min_val:
                min_val = c

            maxProf = max(maxProf, c - min_val)        

        return maxProf
