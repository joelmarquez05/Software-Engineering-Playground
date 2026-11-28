# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        max_node = max(p.val, q.val)
        min_node = min(p.val, q.val)
        
        while root:
            if max_node < root.val:
                root = root.left
            elif min_node > root.val:
                root = root.right
            else:
                return root

        