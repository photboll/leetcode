# @lc app=leetcode id=3041 slug=maximize-consecutive-elements-in-an-array-after-modification lang=python3
#
# [3041] Maximize Consecutive Elements in an Array After Modification
# Difficulty: Hard
# Tags: Array, Dynamic Programming, Sorting
# URL: https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/
#
# @lc code=start
class Solution:
    def maxSelectedElements(self, nums: List[int]) -> int:
        """
        we expand 
        [1, 1, 2, 3, 5]
        go from left to right 
        if the nums[i]

        """

        n = len(nums)
        nums.sort()
        dp = {}
        result = 0
        for num in nums:
            dp[num + 1] = max(dp.get(num+1, 0), dp.get(num, 0) + 1)
            dp[num] =  max(dp.get(num, 0), dp.get(num-1, 0) +1)
            result = max(
                result,
                dp[num],
                dp[num+1]
            )

        return result 

        

# @lc code=end
