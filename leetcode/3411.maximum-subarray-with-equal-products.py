# @lc app=leetcode id=3411 slug=maximum-subarray-with-equal-products lang=python3
#
# [3411] Maximum Subarray With Equal Products
# Difficulty: Easy
# Tags: Array, Math, Sliding Window, Enumeration, Number Theory
# URL: https://leetcode.com/problems/maximum-subarray-with-equal-products/
#
# @lc code=start
from math import gcd 
class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        res = 2
        prod = 1

        l = 0
        for r in range(n):
            while gcd(prod, nums[r]) > 1:
                prod //= nums[l]
                l += 1
            prod *= nums[r]
            res = max(res, r - l + 1)

        return res

        

# @lc code=end
