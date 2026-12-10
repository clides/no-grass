# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.ordered_list = []

    def traversal(self, node: Optional[TreeNode]):
        if not node:
            return
        
        self.traversal(node.left)
        self.ordered_list.append(node.val)
        self.traversal(node.right)

    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.traversal(root)
        return self.ordered_list[k-1]