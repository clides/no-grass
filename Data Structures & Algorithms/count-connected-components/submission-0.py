class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        neighbors = [[] for _ in range(n)]

        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        visited = set()
        
        def traverse(node: int, parent: int):
            if node in visited:
                return

            visited.add(node)
            for neighbor in neighbors[node]:
                if neighbor != parent:
                    traverse(neighbor, node)

        components = 0
        for i in range(n):
            if i not in visited:
                components += 1
                traverse(i, -1)

        return components
 