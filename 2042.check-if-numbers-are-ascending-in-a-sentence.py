# @lc app=leetcode id=2042 slug=check-if-numbers-are-ascending-in-a-sentence lang=python3
#
# [2042] Check if Numbers Are Ascending in a Sentence
# Difficulty: Easy
# Tags: String
# URL: https://leetcode.com/problems/check-if-numbers-are-ascending-in-a-sentence/
#
# @lc code=start
class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        prev = float("-inf")

        for token in s.split():
            try:
                num = int(token)
                if num < prev:
                    return False
                prev = num

            except ValueError:
                continue 
        return True
        

# @lc code=end
