# @lc app=leetcode id=3946 slug=maximum-number-of-items-from-sale-i lang=python3
#
# [3946] Maximum Number of Items From Sale I
# Difficulty: Medium
# Tags: Array, Dynamic Programming, Greedy
# URL: https://leetcode.com/problems/maximum-number-of-items-from-sale-i/
#
# @lc code=start
from collections import defaultdict

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        """
        the final distribution of copies does not matter
        select them in order of most bang for the buck 
        spending price_i give 1(bought) + len(divisors)
        if we have bought one of every one spend the rest of the budget on the cheapest one
        """

        mn = min(price for _, price in items)
        #f[b]: max copies from the initial purchase
        f = [0] * (budget + 1) # f[b] 

        for factor, price in items:
            cnt = sum(1 for g, _ in items if g % factor == 0)
            for b in range(budget, price -1, -1):
                f[b] = max(f[b], f[b-price] + cnt)
        
        return max(f[b] + (budget -b) // mn for b in range(budget + 1))
        
            
            



            

                
        
        

        

# @lc code=end
