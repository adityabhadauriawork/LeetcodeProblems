from collections import defaultdict
from typing import List

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x]) 
            return parent[x]
        
        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_x] = root_y
        
        for a, b in pairs:
            union(a, b)
            
        groups = defaultdict(list)
        for i, char in enumerate(s):
            groups[find(i)].append(char)
            
        for root in groups:
            groups[root].sort(reverse=True)
            
        res = []
        for i in range(n):
            res.append(groups[find(i)].pop())
            
        return "".join(res)
