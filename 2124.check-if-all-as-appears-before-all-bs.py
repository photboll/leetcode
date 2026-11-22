# @lc app=leetcode id=2124 slug=check-if-all-as-appears-before-all-bs lang=python3
#
# [2124] Check if All A's Appears Before All B's
# Difficulty: Easy
# Tags: String
# URL: https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
#
# @lc code=start
class Solution:
    def checkString(self, s: str) -> bool:
        
        b_seen = False

        for char in s:
            if char == "b":
                b_seen = True
            elif char == "a" and b_seen:
                return False
        return True

# @lc code=end
