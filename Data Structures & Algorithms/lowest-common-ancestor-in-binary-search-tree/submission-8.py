# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < q.val:
            small = p.val
            big = q.val
        else:
            small = q.val
            big = p.val
        
        while True:
            if small < root.val and big < root.val:
                root = root.left
            elif small > root.val and big > root.val:
                root = root.right
            else:
                break
        
        return root