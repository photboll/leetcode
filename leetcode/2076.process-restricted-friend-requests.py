# @lc app=leetcode id=2076 slug=process-restricted-friend-requests lang=python3
#
# [2076] Process Restricted Friend Requests
# Difficulty: Hard
# Tags: Union-Find, Graph Theory
# URL: https://leetcode.com/problems/process-restricted-friend-requests/
#
# @lc code=start
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n
    
    def find(self, x):
        while self.parent[x] != x:
            #make path to root as short as possible 
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x 
    
    def union(self, a, b):
        #find root nodes
        ra, rb = self.find(a), self.find(b)
        if ra == rb:#they already belong to the same set
            return False
        
        #Always add the smaller set to the larger one
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True
    
    def connected(self, a, b):
        return self.find(a) == self.find(b)



from collections import defaultdict

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        #do we even need to have the friend graphs?? i think no 
        dsu = DSU(n)
        banned = defaultdict(set)
        for u, v in restrictions:
            banned[u].add(v)
            banned[v].add(u)

        
        result = [0] * len(requests)
        for i, (u, v) in enumerate(requests):
            ru, rv = dsu.find(u), dsu.find(v)

            if ru == rv:#they are already friends
                result[i] = True
                continue
            
            if rv in banned[ru]:
                result[i] = False
                continue
            
            dsu.union(u, v)
            new_root = dsu.find(v)
            old_root = ru if new_root == rv else rv

            for b in banned[old_root]:
                banned[new_root].add(b)
                banned[b].discard(old_root)
                banned[b].add(new_root)

            del banned[old_root]
            
            result[i] = True
        return result




# @lc code=end
