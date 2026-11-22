# @lc app=leetcode id=2567 slug=minimum-score-by-changing-two-elements lang=python3
#
# [2567] Minimum Score by Changing Two Elements
# Difficulty: Medium
# Tags: Array, Greedy, Sorting
# URL: https://leetcode.com/problems/minimum-score-by-changing-two-elements/
#
# @lc code=start
class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        """
        two changes available 
        only changing the max 2 or min 2 will have any effect
        three scenario
        change both 2 min
        change both 2 max
        change 1 min and 1 max
        always change it to be equal to the next value in line 
        that will make low always be 0
        
        
        """
        nums.sort()
        score = float("inf")
        #scenario one change 2 min
        score1 =  abs(nums[-1] - nums[2])
        #scenario two change 2 max
        score2 = abs(nums[-3] - nums[0])
        #scenario three change 1 min 1 max
        score3 = abs(nums[-2] - nums[1])

        
        return min(score1, score2, score3)

        
        

# @lc code=end
