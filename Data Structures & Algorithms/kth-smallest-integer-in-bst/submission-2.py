# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = None

        def inorder(node):
            nonlocal k, res
            if not node:
                return
            inorder(node.left)
            if k == 0:          # already found in the left subtree
                return
            k -= 1
            if k == 0:          # this node is the kth visited
                res = node.val
                return
            inorder(node.right)

        inorder(root)
        return res