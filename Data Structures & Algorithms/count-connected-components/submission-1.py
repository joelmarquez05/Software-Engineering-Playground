from collections import defaultdict

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        counts = 0
        visited = set()
        graph = defaultdict(list)

        for node1, node2 in edges:
            graph[node1].append(node2)
            graph[node2].append(node1)

        def dfs(node):
            if node in visited:
                return
            
            visited.add(node)

            for neighbour in graph[node]:
                dfs(neighbour)

        for i in range(n):
            if i not in visited:
                counts += 1
                dfs(i)
        return counts
