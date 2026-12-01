# @lc app=leetcode id=1201 slug=ugly-number-iii lang=python3
#
# [1201] Ugly Number III
# Difficulty: Medium
# Tags: Math, Binary Search, Combinatorics, Number Theory, Least Common Multiple, Euclidean Algorithm, Greatest Common Divisor, Inclusion-Exclusion Principle
# URL: https://leetcode.com/problems/ugly-number-iii/
#
# @lc code=start

from bisect import bisect_left
from math import lcm 

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)

        def count(x):
            #inclusion exclusion 
            #+all divisble by single
            #-all divisble by two 
            #+all dvisible by three
            return x // a + x//b + x// c - (x//ab + x//ac + x//bc) + x//abc
        

        return bisect_left(range(n * min(a, b, c)), n, key=count)



        

# @lc code=end
