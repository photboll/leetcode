# @lc app=leetcode id=1352 slug=product-of-the-last-k-numbers lang=python3
#
# [1352] Product of the Last K Numbers
# Difficulty: Medium
# Tags: Array, Math, Design, Data Stream, Prefix Sum
# URL: https://leetcode.com/problems/product-of-the-last-k-numbers/
#
# @lc code=start
from collections import deque

class ProductOfNumbers:

    def __init__(self):
        self.prefix_prod = [1]

    def add(self, num: int) -> None:
        if num == 0:
            self.prefix_prod = [1]
        else:
            self.prefix_prod.append(self.prefix_prod[-1] * num)

    def getProduct(self, k: int) -> int:
        if k >= len(self.prefix_prod):
            return 0

        return self.prefix_prod[-1] // self.prefix_prod[-k-1]

        


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)

# @lc code=end
