from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        cloned_node = Node(node.val, [])
        queue = deque([node])
        original_to_clone = {node: cloned_node}

        while queue:
            current_node = queue.popleft()
            current_cloned = original_to_clone[current_node]

            for neighbor in current_node.neighbors:
                if neighbor not in original_to_clone:
                    original_to_clone[neighbor] = Node(neighbor.val, [])
                    queue.append(neighbor)

                current_cloned.neighbors.append(
                    original_to_clone[neighbor]
                )

        return cloned_node