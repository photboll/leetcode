# @lc app=leetcode id=1202 slug=smallest-string-with-swaps lang=python3
#
# [1202] Smallest String With Swaps
# Difficulty: Medium
# Tags: Array, Hash Table, String, Depth-First Search, Breadth-First Search, Union-Find, Sorting
# URL: https://leetcode.com/problems/smallest-string-with-swaps/
#
# @lc code=start

from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        """
        build a graph. nodes are indices and edge exists for each pari in pairs
        for each connected compnonent of the graph. 
        sort all entries lexicographically 

        """

        n = len(s)

        parent = list(range(n))
        def find(x: int):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        
        
        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        
        
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        
        res = [""] * n
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, c in zip(indices, chars):
                res[i] = c
        
        return "".join(res)
        
        

# @lc code=end
