"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        
        node_to_clone = {}
        def dfs(node: Node):
            if node in node_to_clone:
                return node_to_clone[node]
            
            clone = Node(node.val)
            node_to_clone[node] = clone
            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))
            
            return clone
        
        dfs(node)
        return node_to_clone[node]
        