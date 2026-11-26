# @lc app=leetcode id=3934 slug=smallest-unique-subarray lang=python3
#
# [3934] Smallest Unique Subarray
# Difficulty: Hard
# Tags: Array, Hash Table, Binary Search, Rolling Hash, Suffix Array, Hash Function
# URL: https://leetcode.com/problems/smallest-unique-subarray/
#
# @lc code=start
import random
from collections import Counter

MOD = pow(10, 9) + 7
class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        M = (1 << 61) -1
        B = random.randrange(10**6, M-1)

        h = [0] * (n+1)
        pw = [1] * (n+1)
        for i, x in enumerate(nums):
            h[i+1]= (h[i] * B + x) % M
            pw[i+1] = pw[i] * B % M
        
        def has_unique(L):
            cnt = Counter((h[i+L] - h[i] * pw[L]) % M for i in range(n-L+1))
            return 1 in cnt.values()
        
        lo, hi = 1, n
        while lo < hi:
            mid = (lo + hi) //2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid+1
        return lo


        


# @lc code=end
