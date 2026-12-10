# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = -1000

        def dp(node: TreeNode) -> int:
            nonlocal max_sum
            if not node.left and not node.right:
                max_sum = max(max_sum, node.val)
                return node.val
            
            max_left = -1000
            max_right = -1000

            if node.left:
                max_left = dp(node.left)
            
            if node.right:
                max_right = dp(node.right)
            
            max_sum = max(max_sum, node.val, node.val+max_left, node.val+max_right, node.val+max_left+max_right)
            return max(node.val, 0, node.val+max_left, node.val+max_right)

        dp(root)
        return max_sum