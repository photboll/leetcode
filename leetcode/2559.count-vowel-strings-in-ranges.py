# @lc app=leetcode id=2559 slug=count-vowel-strings-in-ranges lang=python3
#
# [2559] Count Vowel Strings in Ranges
# Difficulty: Medium
# Tags: Array, String, Prefix Sum
# URL: https://leetcode.com/problems/count-vowel-strings-in-ranges/
#
# @lc code=start
VOWELS = "aeiou"
class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        n = len(words)
        prefix = [0]
        sm = 0
        for i in range(n):
            if words[i][-1] in VOWELS and words[i][0] in VOWELS:
                sm += 1
            prefix.append(sm)
        
        #print(words)
        #print(prefix)
        result = []

        for l, r in queries:
            result.append(prefix[r+1] - prefix[l])
        return result
                
        

# @lc code=end
