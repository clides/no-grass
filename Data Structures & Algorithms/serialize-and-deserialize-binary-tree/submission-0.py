# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        
        def dfs(node: Optional[TreeNode]):
            if not node:
                res.append('#')
                return
            
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)
        return ",".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        lst = iter(data.split(','))

        def dfs() -> TreeNode:
            c = next(lst)
            if c == '#':
                return None
            
            node = TreeNode(c)
            node.left = dfs()
            node.right = dfs()

            return node
        
        return dfs()
