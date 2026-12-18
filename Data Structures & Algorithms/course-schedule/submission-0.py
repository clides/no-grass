class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            graph[b].append(a)

        state = [0] * numCourses

        def has_cycle(node: int) -> bool:
            if state[node] == 1:
                return True
            if state[node] == 2:
                return False
            
            state[node] = 1
            for nxt in graph[node]:
                if has_cycle(nxt):
                    return True
            state[node] = 2
            return False

        for i in range(numCourses):
            if has_cycle(i):
                return False
        
        return True
