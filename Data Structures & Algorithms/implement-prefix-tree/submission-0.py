class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.is_end = False

class PrefixTree:
    def __init__(self):
        self.trie = Trie()
        self.a = ord('a')

    def insert(self, word: str) -> None:
        trie = self.trie
        for c in word:
            index = ord(c) - self.a
            if trie.children[index] is None:
                trie.children[index] = Trie()
            trie = trie.children[index]
        trie.is_end = True

    def search(self, word: str) -> bool:
        trie = self.trie
        for c in word:
            index = ord(c) - self.a
            if trie.children[index] is None:
                return False
            trie = trie.children[index]
        
        return trie.is_end

    def startsWith(self, prefix: str) -> bool:
        trie = self.trie
        for c in prefix:
            index = ord(c) - self.a
            if trie.children[index] is None:
                return False
            trie = trie.children[index]
        
        return True
        