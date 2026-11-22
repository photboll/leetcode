# @lc app=leetcode id=3331 slug=find-subtree-sizes-after-changes lang=python3
#
# [3331] Find Subtree Sizes After Changes
# Difficulty: Medium
# Tags: Array, Hash Table, String, Tree, Depth-First Search
# URL: https://leetcode.com/problems/find-subtree-sizes-after-changes/
#
# @lc code=start

from collections import defaultdict
class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        
        def build_child_list():
            children = defaultdict(list)
            for i, par in enumerate(parent):
                children[par].append(i)
            return children
            
        children = build_child_list()
        prev_ancestor = {}
        stack = [(0, True, None)]
        while stack:
            x, entering, old= stack.pop()
            if not entering:
                #restore old ancestor pointer
                if old is None:
                    prev_ancestor.pop(s[x], None)
                else:
                    prev_ancestor[s[x]] = old
                continue

            y = prev_ancestor.get(s[x])
            if y is not None:
                parent[x] = y

            #print(x, y, stack, prev_ancestor)
            prev_ancestor[s[x]] = x

            #schedule clean up for when leaving the subtree
            stack.append((x, False, y))

            for child in children[x]:
                stack.append((child, True, None))
            
        
        children = build_child_list()
        def subtree_sizes(children, n):
            sizes = [1] * n
            stack = [(0, False)]

            while stack:
                x, visited = stack.pop()

                if visited:
                    if x != 0:
                        sizes[parent[x]] += sizes[x]
                else:
                    stack.append((x, True))
                    for child in children[x]:
                        stack.append((child, False))
            return sizes
        
        
        return subtree_sizes(children, len(parent))
                
            






        

# @lc code=end
