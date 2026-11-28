class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        original_to_clone = {}

        def dfs(node):
            current_node = Node(node.val, [])
            original_to_clone[node] = current_node

            for neighbor in node.neighbors:
                if neighbor not in original_to_clone:
                    dfs(neighbor)
                neighbour_copy = original_to_clone[neighbor]
                current_node.neighbors.append(neighbour_copy)
            return

        dfs(node) 
        return original_to_clone[node]

            
            
