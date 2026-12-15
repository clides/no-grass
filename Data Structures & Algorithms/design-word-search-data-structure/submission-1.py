class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.trie = Trie()
        self.a = ord('a')

    def addWord(self, word: str) -> None:
        trie = self.trie
        for c in word:
            index = ord(c) - self.a
            if trie.children[index] is None:
                trie.children[index] = Trie()
            trie = trie.children[index]
        trie.is_end = True

    def search(self, word: str) -> bool:
        def dfs(trie: Trie, depth: int) -> bool:
            if depth == len(word):
                return trie.is_end

            c = word[depth]
            if c == '.':
                for child in trie.children:
                    if child and dfs(child, depth+1):
                        return True
                return False

            index = ord(c) - self.a
            if trie.children[index] is None:
                return False
            return dfs(trie.children[index], depth+1)
        
        trie = self.trie
        return dfs(trie, 0)
