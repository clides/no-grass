class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.word_index = -1

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        visited = [[0] * cols for _ in range(rows)]
        a = ord('a')

        trie = Trie()
        for i, word in enumerate(words):
            curr = trie
            for c in word:
                index = ord(c) - a
                if curr.children[index] is None:
                    curr.children[index] = Trie()
                curr = curr.children[index]
            curr.word_index = i

        res = []
        def backtrack(r: int, c: int, trie: Trie):
            if r < 0 or r >= rows or c < 0 or c >= cols or visited[r][c]:
                return
            
            ch = board[r][c]
            index = ord(ch) - a
            next_node = trie.children[index]
            if next_node is None:
                return
            if next_node.word_index != -1:
                res.append(words[next_node.word_index])
                next_node.word_index = -1
            
            visited[r][c] = 1
            backtrack(r-1, c, next_node)
            backtrack(r+1, c, next_node)
            backtrack(r, c-1, next_node)
            backtrack(r, c+1, next_node)
            visited[r][c] = 0
        
        for r in range(rows):
            for c in range(cols):
                backtrack(r, c, trie)
        return res