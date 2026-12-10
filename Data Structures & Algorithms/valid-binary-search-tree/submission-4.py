# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, node: Optional[TreeNode], upper: int | float, lower: int | float) -> bool:
        if not node:
            return True
        
        if node.val >= upper or node.val <= lower:
            return False
        
        return self.helper(node.left, node.val, lower) and self.helper(node.right, upper, node.val)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root, float('inf'), float('-inf'))
