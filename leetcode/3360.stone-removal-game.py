# @lc app=leetcode id=3360 slug=stone-removal-game lang=python3
#
# [3360] Stone Removal Game
# Difficulty: Easy
# Tags: Math, Simulation
# URL: https://leetcode.com/problems/stone-removal-game/
#
# @lc code=start
class Solution:
    def canAliceWin(self, n: int) -> bool:
        turn = 0
        take = 10

        while n >= take:
            n -= take
            take -= 1
            turn += 1
        
        return turn % 2 == 1


        

# @lc code=end
