# @lc app=leetcode id=3947 slug=maximum-number-of-items-from-sale-ii lang=python3
#
# [3947] Maximum Number of Items From Sale II
# Difficulty: Medium
# Tags: Array, Greedy, Sorting, Heap (Priority Queue)
# URL: https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/
#
# @lc code=start
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        cnt = [0] * (n+1)
        for f, _ in items:
            cnt[f] += 1
        
        
        S = [0] * (n+1)
        for f in range(1, n+1):
            # multiples of f
            S[f] = sum(cnt[f::f])#
        
        m = min(p for _, p in items)
        
        groups = sorted((p, S[f] -1) for f, p in items)

        R = budget
        total = 0

        for p, d in groups:
            if p > 2 *m:
                break

            t = min(d, R // p)
            R -= t*p
            total += 2 *t
        return total + R // m


        

# @lc code=end
