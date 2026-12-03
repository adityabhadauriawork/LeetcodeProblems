from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 1. Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build dependency graphs for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                # Item dependency
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                # Group dependency (only if items belong to different groups)
                if group[curr] != group[prev]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's Topological Sort
        def topological_sort(graph, indegree, count):
            queue = deque([i for i in range(count) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            return order if len(order) == count else []

        # 3. Sort all items and all groups independently
        item_order = topological_sort(item_graph, item_indegree, n)
        group_order = topological_sort(group_graph, group_indegree, group_id)

        # If a cycle exists in either graph, no valid ordering is possible
        if not item_order or not group_order:
            return []

        # 4. Bucket the sorted items into their respective groups
        ordered_groups = defaultdict(list)
        for item in item_order:
            ordered_groups[group[item]].append(item)

        # 5. Combine items following the valid group order
        result = []
        for grp in group_order:
            result.extend(ordered_groups[grp])

        return result
